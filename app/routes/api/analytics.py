"""Analytics API — /api/v1/analytics/

Resources:
  GET  kpi                    — headline KPI counts
  GET  submissions/by-date    — daily submission volumes
  GET  submissions/by-week    — weekly submission volumes
  GET  submissions/by-month   — monthly submission volumes
  GET  demographics           — age-band and sex distribution
  GET  workflow               — workflow-state breakdown
  GET  cod                    — cause-of-death (ICD) summary
  POST mv/refresh             — on-demand MV refresh (rate-limited 1/min)

All endpoints scoped to the current user's data-manager grants.
"""

from __future__ import annotations

import logging

import sqlalchemy as sa
from flask import Blueprint, current_app, jsonify, request
from flask_login import current_user

from app import db, limiter, cache
from app.decorators import role_required
from app.routes.api.request_helpers import clamped_int_arg
from app.routes.api.request_helpers import error as api_error
from app.services import dm_dashboard_cache
from app.services.authz import resolve_grants
from app.services.data_management_service import dm_grant_scope
from app.services.submission_analytics_mv import (
    CORE_MV_NAME,
    DEMOGRAPHICS_MV_NAME,
    COD_MV_NAME,
    build_dm_mv_filter_conditions,
    get_dm_kpi_from_mv,
    refresh_submission_analytics_mv,
)

bp = Blueprint("analytics", __name__)
log = logging.getLogger(__name__)

# ---------------------------------------------------------------------------
# Shared MV table references
# ---------------------------------------------------------------------------

_core = sa.table(
    CORE_MV_NAME,
    sa.column("va_sid"),
    sa.column("project_id"),
    sa.column("site_id"),
    sa.column("org_unit_id"),
    sa.column("submission_date"),
    sa.column("submission_week_start"),
    sa.column("submission_month_start"),
    sa.column("workflow_state"),
    sa.column("odk_review_state"),
    sa.column("has_sync_issue"),
    sa.column("odk_sync_issue_code"),
    sa.column("odk_missing"),
    sa.column("cod_pending_upstream_review"),
)

_demo = sa.table(
    DEMOGRAPHICS_MV_NAME,
    sa.column("va_sid"),
    sa.column("sex"),
    sa.column("analytics_age_band"),
    sa.column("has_smartva"),
    sa.column("has_human_initial_cod"),
    sa.column("has_human_final_cod"),
)

_cod = sa.table(
    COD_MV_NAME,
    sa.column("va_sid"),
    sa.column("initial_immediate_icd"),
    sa.column("final_icd"),
    sa.column("final_cod_text"),
)

# Legacy alias kept for filter helpers that expect _mv
_mv = _core

# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

_CACHE_TTL = 300  # 5 minutes


def _dm_scope_filter(*, include_retired: bool = False):
    """WHERE clause restricted to the current data-manager user's grants.

    The data-manager grants as authz resolves them (``dm_grant_scope``:
    data_manager at any scope, the In-charge, project_pi on a tree project).
    Project-level grants are expanded to their currently active
    (project_id, site_id) pairs so that sites removed from a project are
    not included; unit grants admit the submissions routed into their
    subtree, as a subquery. Submissions retired from ODK are excluded unless
    ``include_retired`` is set (docs/policy/odk-retired-submissions.md).
    """
    from app.services.submission_analytics_mv import _mv_scope_filter

    scope = dm_grant_scope(current_user)
    return _mv_scope_filter(
        _core,
        sorted(scope.project_ids),
        scope.pairs,
        scope_unit_ids=scope.unit_subtree(),
        include_retired=include_retired,
    )


def _cache_key(suffix: str) -> str | None:
    """Per user, grant fingerprint (with the authz global version) and
    dashboard generation, so an access change or a data-manager action shows
    on the next request. None when the access projection cannot be versioned."""
    from app.routes.api.data_management import _scope_cache_key

    scope = _scope_cache_key()
    if scope is None:
        return None
    qs = request.query_string.decode()
    return (
        f"analytics:{current_user.user_id}:{scope}:{dm_dashboard_cache.generation()}"
        f":{suffix}:{qs}"
    )


def _cached(key: str, compute_fn, timeout: int = _CACHE_TTL):
    full_key = _cache_key(key)
    if full_key is None:
        return compute_fn()
    try:
        data = cache.get(full_key)
    except Exception:
        data = None
    if data is not None and not isinstance(data, BaseException):
        return data
    data = compute_fn()
    try:
        cache.set(full_key, data, timeout=timeout)
    except Exception as exc:
        log.warning("Analytics cache set failed (%s): %s", full_key, exc, exc_info=True)
    return data


def _bust_user_analytics_cache():
    prefix = current_app.config.get("CACHE_KEY_PREFIX", "")
    redis_client = cache.cache._write_client
    uid = current_user.user_id
    for cache_prefix in ("analytics:", "dm_analytics:"):
        pattern = f"{prefix}{cache_prefix}{uid}:*"
        try:
            keys = redis_client.keys(pattern)
            if keys:
                redis_client.delete(*keys)
        except Exception as exc:
            log.warning("Could not bust %s cache for user %s: %s", cache_prefix, uid, exc, exc_info=True)


# ---------------------------------------------------------------------------
# Routes
# ---------------------------------------------------------------------------

@bp.get("/kpi")
@role_required("data_manager")
def kpi():

    scope = dm_grant_scope(current_user)
    data = _cached("kpi", lambda: get_dm_kpi_from_mv(
        project_ids=sorted(scope.project_ids),
        project_site_pairs=scope.pairs,
        unit_ids=scope.unit_subtree(),
    ))
    return jsonify(data)


@bp.get("/submissions/by-date")
@role_required("data_manager")
def submissions_by_date():

    limit = clamped_int_arg("limit", 90, 365)
    if limit is None:
        return api_error("limit must be a positive whole number.", "invalid_request", 400)

    def compute():
        scope = _dm_scope_filter()
        rows = db.session.execute(
            sa.select(
                _core.c.submission_date.label("date"),
                sa.func.count().label("count"),
            )
            .where(scope)
            .where(_core.c.submission_date.isnot(None))
            .group_by(_core.c.submission_date)
            .order_by(_core.c.submission_date.desc())
            .limit(limit)
        ).mappings().all()
        return [{"date": str(r["date"]), "count": r["count"]} for r in rows]

    return jsonify({"data": _cached(f"submissions_by_date:{limit}", compute)})


@bp.get("/submissions/by-week")
@role_required("data_manager")
def submissions_by_week():

    limit = min(int(request.args.get("limit", 26)), 104)

    def compute():
        scope = _dm_scope_filter()
        rows = db.session.execute(
            sa.select(
                _core.c.submission_week_start.label("week_start"),
                sa.func.count().label("count"),
            )
            .where(scope)
            .where(_core.c.submission_week_start.isnot(None))
            .group_by(_core.c.submission_week_start)
            .order_by(_core.c.submission_week_start.desc())
            .limit(limit)
        ).mappings().all()
        return [{"week_start": str(r["week_start"]), "count": r["count"]} for r in rows]

    return jsonify({"data": _cached(f"submissions_by_week:{limit}", compute)})


@bp.get("/submissions/by-month")
@role_required("data_manager")
def submissions_by_month():

    limit = min(int(request.args.get("limit", 12)), 60)

    def compute():
        scope = _dm_scope_filter()
        rows = db.session.execute(
            sa.select(
                _core.c.submission_month_start.label("month_start"),
                sa.func.count().label("count"),
            )
            .where(scope)
            .where(_core.c.submission_month_start.isnot(None))
            .group_by(_core.c.submission_month_start)
            .order_by(_core.c.submission_month_start.desc())
            .limit(limit)
        ).mappings().all()
        return [{"month_start": str(r["month_start"]), "count": r["count"]} for r in rows]

    return jsonify({"data": _cached(f"submissions_by_month:{limit}", compute)})


@bp.get("/demographics")
@role_required("data_manager", "admin")
@limiter.limit("120 per minute")
def demographics():

    def compute():
        scope = dm_grant_scope(current_user)
        core_conditions = build_dm_mv_filter_conditions(
            _core,
            _demo,
            project_ids=sorted(scope.project_ids),
            project_site_pairs=scope.pairs,
            scope_unit_ids=scope.unit_subtree(),
            project=request.args.get("project", ""),
            site=request.args.get("site", ""),
            date_from=request.args.get("date_from") or None,
            date_to=request.args.get("date_to") or None,
            odk_status=request.args.get("odk_status", ""),
            smartva=request.args.get("smartva", ""),
            age_group=request.args.get("age_group", ""),
            gender=request.args.get("gender", ""),
            odk_sync=request.args.get("odk_sync", ""),
            workflow=request.args.get("workflow", ""),
        )

        joined = _core.join(_demo, _core.c.va_sid == _demo.c.va_sid)
        scope = sa.and_(*core_conditions)

        age_rows = db.session.execute(
            sa.select(
                _demo.c.analytics_age_band.label("band"),
                sa.func.count().label("count"),
            )
            .select_from(joined)
            .where(scope)
            .group_by(_demo.c.analytics_age_band)
            .order_by(sa.func.count().desc())
        ).mappings().all()
        sex_rows = db.session.execute(
            sa.select(
                _demo.c.sex.label("sex"),
                sa.func.count().label("count"),
            )
            .select_from(joined)
            .where(scope)
            .group_by(_demo.c.sex)
            .order_by(sa.func.count().desc())
        ).mappings().all()
        return {
            "age_bands": [{"band": r["band"], "count": r["count"]} for r in age_rows],
            "sex": [{"sex": r["sex"], "count": r["count"]} for r in sex_rows],
        }

    return jsonify(_cached("demographics", compute))


@bp.get("/workflow")
@role_required("data_manager")
def workflow():

    def compute():
        scope = _dm_scope_filter()
        rows = db.session.execute(
            sa.select(
                _core.c.workflow_state.label("state"),
                sa.func.count().label("count"),
            )
            .where(scope)
            .group_by(_core.c.workflow_state)
            .order_by(sa.func.count().desc())
        ).mappings().all()
        return [{"state": r["state"], "count": r["count"]} for r in rows]

    return jsonify({"data": _cached("workflow", compute)})


@bp.get("/cod")
@role_required("data_manager")
def cod():

    cod_type = request.args.get("type", "final")
    limit = min(int(request.args.get("limit", 20)), 100)

    def compute():
        scope = _dm_scope_filter()
        joined = _core.join(_cod, _core.c.va_sid == _cod.c.va_sid)

        if cod_type == "initial":
            # Initial COD also needs the has_human_initial_cod flag from demographics
            joined = joined.join(
                _demo, _core.c.va_sid == _demo.c.va_sid
            )
            icd_col = _cod.c.initial_immediate_icd
            text_col = sa.literal(None)
            has_col = _demo.c.has_human_initial_cod
        else:
            joined = joined.join(
                _demo, _core.c.va_sid == _demo.c.va_sid
            )
            icd_col = _cod.c.final_icd
            text_col = _cod.c.final_cod_text
            has_col = _demo.c.has_human_final_cod

        rows = db.session.execute(
            sa.select(
                icd_col.label("icd"),
                sa.func.max(text_col).label("cod_text"),
                sa.func.count().label("count"),
            )
            .select_from(joined)
            .where(scope)
            .where(has_col.is_(True))
            .where(icd_col.isnot(None))
            .group_by(icd_col)
            .order_by(sa.func.count().desc())
            .limit(limit)
        ).mappings().all()
        return [{"icd": r["icd"], "cod_text": r["cod_text"], "count": r["count"]} for r in rows]

    return jsonify({"type": cod_type, "data": _cached(f"cod:{cod_type}:{limit}", compute)})


@bp.post("/mv/refresh")
@role_required("data_manager", "admin")
@limiter.limit("5 per minute")
def mv_refresh():
    """Refresh the submission analytics materialized views on demand."""
    # A view-only mentor data manager refreshes nothing shared (digitva-yg9j).
    if not ((grants := resolve_grants(current_user)).is_admin or grants.dm_grants()):
        return api_error("Data manager access is required.", status_code=403)
    try:
        refresh_submission_analytics_mv(concurrently=True)
        _bust_user_analytics_cache()
        return jsonify({"message": "Analytics data refreshed successfully."}), 200
    except Exception as exc:
        log.exception("On-demand analytics MV refresh failed: %s", exc)
        return api_error("Analytics refresh failed. Check server logs.", status_code=500)
