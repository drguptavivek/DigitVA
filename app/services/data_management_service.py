"""Data management service — shared helpers used by both the page routes
and the API routes.

Imported by:
  app/routes/data_management.py       (dashboard page)
  app/routes/api/data_management.py   (JSON API)
"""

import csv
import io
import logging
import math
import json
import pickle
import re
import tempfile
import uuid
from collections import defaultdict
from dataclasses import asdict, dataclass
from dataclasses import fields as dataclass_fields
from datetime import date, datetime, timedelta, timezone
from types import SimpleNamespace
from urllib.parse import quote
import pytz
import sqlalchemy as sa
from flask import current_app
from flask_login import current_user

from app import db
from app.utils.va_render.va_render_07_serialisedates import (
    va_local_date,
    va_user_timezone_name,
)
from app.models import (
    MasOdkConnections,
    MapProjectOdk,
    MasOrgLevel,
    MasOrgUnit,
    VaCoderReview,
    VaDataManagerReview,
    VaDeathRegister,
    VaFinalAssessments,
    VaForms,
    VaInitialAssessments,
    VaProjectMaster,
    VaProjectSites,
    VaReviewerFinalAssessments,
    VaReviewerReview,
    VaSiteMaster,
    VaSmartvaRunOutput,
    VaSmartvaResults,
    VaSubmissionPayloadVersion,
    VaStatuses,
    VaSubmissionAttachments,
    VaSubmissionWorkflowEvent,
    VaSubmissionWorkflow,
    VaSyncRun,
    VaSubmissions,
    VaSubmissionsAuditlog,
    VaUsers,
)
from app.models.map_project_site_odk import MapProjectSiteOdk
from app.models.mas_icd11_mms import MasIcd11Mms
from app.services.case_export_service import safe_cell
from app.services.coding_release_service import deactivate_coding_for_accepted_change
from app.services.duplicate_exclusion import not_confirmed_duplicate_condition
from app.services import case_number_lookup, project_clock, training_scope
from app.services.icd11_licence import ICD11_CITATION
from app.services.icd_coding_value import extract_icd_code
from app.services.final_cod_authority_service import upsert_final_cod_authority
from app.services.odk_retirement_service import (
    submission_is_in_odk,
    submission_is_retired,
)
from app.services.odk_review_service import not_codeable_reason_label, resolve_odk_instance_id
from app.services.organization_service import resolve_org_unit_export_labels
from app.services.payload_bound_coding_artifact_service import (
    promote_active_reviewer_reviews_to_payload,
    promote_active_narrative_assessments_to_payload,
    promote_active_social_autopsy_analyses_to_payload,
)
from app.services.smartva_service import promote_active_smartva_to_payload
from app.services.submission_analytics_mv import (
    ODK_SYNC_ALL,
    ODK_SYNC_MISSING,
    death_date_conditions,
    org_unit_subtree_condition,
)
from app.services.submission_payload_projection_service import (
    apply_payload_to_submission_summary,
)
from app.services.submission_payload_version_service import (
    VOLATILE_PAYLOAD_KEYS,
    get_payload_version,
    normalize_payload_for_fingerprint,
    joined_payload,
    promote_pending_upstream_payload_version,
    payload_copy,
    version_pii_digest,
)
from app.services.authz import (
    Action,
    AuthzError,
    require,
    resolve_grants,
    scope_filter,
    subtree_select,
)
from app.services.workflow.transitions import admin_actor, data_manager_actor
from app.services.workflow.state_store import get_submission_workflow_record
from app.services.workflow.definition import (
    DM_CODED_STATES,
    NOT_CODEABLE_STATES,
    PENDING_STATES,
)
from app.services.workflow.revision_request_sql import (
    SENT_BACK_FOR_REVISION,
    open_revision_request_sids,
    workflow_filter_conditions,
)
from app.services.workflow.upstream_changes import (
    UPSTREAM_CHANGE_STATUS_ACCEPTED,
    UPSTREAM_CHANGE_STATUS_KEPT_CURRENT_ICD,
    get_latest_pending_upstream_change,
    get_open_revision_request,
    resolve_pending_upstream_change,
)
from app.services.runtime_form_sync_service import sync_runtime_forms_from_site_mappings
from app.services.viewer_pii_service import pii_scope
from app.services.visit_note import (
    has_visit_note_condition,
    visit_note_for_viewer,
    visit_notes_for,
)


log = logging.getLogger(__name__)


NON_SUBSTANTIVE_REVIEW_FIELDS = frozenset(
    {
        "AttachmentsExpected",
        "AttachmentsPresent",
        "DeviceID",
        "FormVersion",
        "SubmitterID",
        "updatedAt",
        "audit",
        "instanceID",
    }
)


def _coerce_numeric_review_value(value):
    """Return a finite float for numeric-looking values, else None."""
    if value is None or isinstance(value, bool):
        return None
    if isinstance(value, (int, float)):
        numeric = float(value)
        if math.isnan(numeric) or math.isinf(numeric):
            return None
        return numeric
    if isinstance(value, str):
        text = value.strip()
        if not text:
            return None
        try:
            numeric = float(text)
        except ValueError:
            return None
        if math.isnan(numeric) or math.isinf(numeric):
            return None
        return numeric
    return None


def _format_datetime_for_current_user(
    value,
    format_string: str = "%Y-%m-%d %H:%M",
) -> str:
    """Render a datetime in the current user's timezone."""
    if not value:
        return ""

    dt_value = value
    if isinstance(dt_value, str):
        try:
            dt_value = datetime.fromisoformat(dt_value.replace("Z", "+00:00"))
        except ValueError:
            return dt_value

    if getattr(dt_value, "tzinfo", None) is None:
        dt_value = dt_value.replace(tzinfo=timezone.utc)

    tz_name = getattr(current_user, "timezone", "Asia/Kolkata") or "Asia/Kolkata"
    try:
        user_tz = pytz.timezone(tz_name)
    except pytz.UnknownTimeZoneError:
        user_tz = pytz.timezone("Asia/Kolkata")

    return dt_value.astimezone(user_tz).strftime(format_string)


def _is_formatting_only_numeric_difference(previous_value, current_value) -> bool:
    """Treat tiny numeric representation differences as formatting-only."""
    previous_numeric = _coerce_numeric_review_value(previous_value)
    current_numeric = _coerce_numeric_review_value(current_value)
    if previous_numeric is None or current_numeric is None:
        return False
    return round(previous_numeric, 5) == round(current_numeric, 5)


def _is_display_equivalent_choice_difference(
    field_id: str,
    previous_value,
    current_value,
    choice_map: dict[str, dict[str, str]],
) -> bool:
    """Treat code-vs-label diffs as formatting-only when they render identically."""
    field_choices = choice_map.get(field_id, {})
    if not field_choices:
        return False
    return _format_upstream_change_value(
        field_id,
        previous_value,
        choice_map,
    ) == _format_upstream_change_value(
        field_id,
        current_value,
        choice_map,
    )

UPSTREAM_REVIEW_HIDDEN_FIELDS = frozenset(
    {
        "Edits",
        "OdkReviewComments",
    }
)


def _dm_search_condition(search: str, *, redact_staff_identity: bool = False, staff_visible=None):
    """Return the shared DM dashboard text-search predicate.

    ``redact_staff_identity`` drops every clause that can confirm a staff
    member's name — the collector, coder, or reviewer — by search alone.
    Without this, a viewer who never sees a name rendered could still type
    a candidate name into search and learn, from a nonzero result, that it
    matches. See docs/policy/access-control-model.md, "collaborator".
    *staff_visible* (SQL, optional) limits the staff-name clauses to the rows
    it holds for: the projects where the viewer sees staff identity
    (``PiiScope.condition``, PII per project, digitva-ssg7.3).
    """
    # autoescape: % and _ in the search text match literally (digitva-iv7).
    # A case number, phone alias or old id also finds its interviews
    # (case_number_lookup); the caller's scoped query narrows it.
    masked = VaSubmissions.va_uniqueid_masked.icontains(search, autoescape=True)
    by_number = case_number_lookup.submission_condition(search)
    if by_number is not None:
        masked = sa.or_(masked, by_number)
    if redact_staff_identity:
        return masked

    coder_final_sids = (
        sa.select(VaFinalAssessments.va_sid)
        .join(VaUsers, VaUsers.user_id == VaFinalAssessments.va_finassess_by)
        .where(
            VaFinalAssessments.va_finassess_status == VaStatuses.active,
            VaUsers.name.icontains(search, autoescape=True),
        )
    )
    reviewer_final_sids = (
        sa.select(VaReviewerFinalAssessments.va_sid)
        .join(VaUsers, VaUsers.user_id == VaReviewerFinalAssessments.va_rfinassess_by)
        .where(
            VaReviewerFinalAssessments.va_rfinassess_status == VaStatuses.active,
            VaUsers.name.icontains(search, autoescape=True),
        )
    )
    staff = sa.or_(
        VaSubmissions.va_data_collector.icontains(search, autoescape=True),
        VaSubmissions.va_sid.in_(coder_final_sids),
        VaSubmissions.va_sid.in_(reviewer_final_sids),
    )
    return sa.or_(
        masked,
        staff if staff_visible is None else sa.and_(staff_visible, staff),
    )


def _redact_staff_identity_row(row: dict, *, redact: bool) -> dict:
    """Blank staff-identity base columns on one DM dashboard row in place.

    Staff identity: who collected (``va_data_collector``) and who coded or
    reviewed (``coded_by``) this death. See
    docs/policy/access-control-model.md, "collaborator".
    """
    if redact:
        row["va_data_collector"] = None
        row["coded_by"] = None
    return row


# Staff-identity columns on the submissions CSV export. Each is the user id of
# whoever reviewed, coded or finalized this death — the same "who did what for
# which death" that `collaborator_pii` exists to grant. `va_data_collector` is
# not listed because it is dropped for every role by
# CSV_EXPORT_OMIT_BASE_HEADERS.
CSV_EXPORT_STAFF_IDENTITY_HEADERS = frozenset(
    {
        "dm_review_by",
        "initial_assess_by",
        "coder_review_by",
        "reviewer_review_by",
        "final_assess_by",
        "reviewer_final_assess_by",
    }
)

# Staff-identity columns on the coded-COD snapshot CSV export. Every one of
# these is a `va_users.name` in the materialized view, so unlike the export
# above these are names rather than ids.
COD_SNAPSHOT_STAFF_IDENTITY_HEADERS = frozenset(
    {
        "coder_name",
        "reviewer_name",
        "nqa_name",
        "social_autopsy_name",
        "active_coder_assigned_name",
        "active_reviewer_assigned_name",
    }
)


def _redact_staff_identity_export_row(
    row: dict, *, redact: bool, headers: frozenset[str]
) -> dict:
    """Blank staff-identity CSV columns on one export row in place.

    The columns are emptied rather than dropped: downstream consumers depend
    on the existing column order and offsets, so a redacted export must have
    the same shape as an unredacted one. See
    docs/policy/access-control-model.md, "collaborator".
    """
    if redact:
        for header in headers:
            if header in row:
                row[header] = ""
    return row


@dataclass(frozen=True)
class DmFilters:
    """The data-management dashboard's fifteen filters, as the API reads them.

    Text filters default to ``""`` and are passed on exactly as sent (not
    stripped or validated here; each service decides what an unknown value
    means). A missing or empty date is ``None``. Services keep their keyword
    signatures: callers splat ``kwargs()``.
    """

    search: str = ""
    project: str = ""
    site: str = ""
    date_from: str | None = None
    date_to: str | None = None
    death_from: str | None = None
    death_to: str | None = None
    odk_status: str = ""
    smartva: str = ""
    age_group: str = ""
    gender: str = ""
    odk_sync: str = ""
    workflow: str = ""
    visit_note: str = ""
    org_unit: str = ""

    @classmethod
    def from_args(cls, args) -> "DmFilters":
        """Parse a query-string mapping (``request.args``)."""
        return cls(**{
            field.name: (args.get(field.name) or None)
            if field.default is None
            else args.get(field.name, "")
            for field in dataclass_fields(cls)
        })

    def kwargs(self, *, without: tuple[str, ...] = ()) -> dict[str, str | None]:
        """The filters as service keyword arguments, minus *without*."""
        return {name: value for name, value in asdict(self).items() if name not in without}


# ---------------------------------------------------------------------------
# Scope helpers
#
# Which submissions a data manager or viewer reaches is one predicate,
# ``authz.scope_filter(user, Action.LIST_DATA)`` (data_manager at any scope,
# the In-charge, project_pi on a tree project, and both viewer roles); one
# submission's DM actions are ``authz.require(TRIAGE | SYNC_SUBMISSION)``
# and a whole form's ``SYNC_FORM``. ``DmGrantScope`` is the same grants as
# plain values for the surfaces that cannot embed that predicate: the
# analytics MVs, the raw-SQL KPI panels and the site-grouped stats.
# Design: .tasks/digitva-0wc-design.md sections 2 and 7 (stage 3).
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class DmGrantScope:
    """One user's data-management grants as plain values.

    ``project_ids`` and ``pairs`` are the project and project_site grants
    (the whole-form, DM_DIRECT part); ``unit_grant_ids`` anchor the unit
    subtree, which stays in Postgres (``unit_subtree``). An admin holds
    every project. ``unit_project_ids`` are the unit grants' projects, for
    counts and project metadata only: a unit grant never resolves to its
    whole project's submissions.
    """

    project_ids: frozenset[str] = frozenset()
    pairs: frozenset[tuple[str, str]] = frozenset()
    unit_grant_ids: frozenset[uuid.UUID] = frozenset()
    unit_project_ids: frozenset[str] = frozenset()

    def __bool__(self) -> bool:
        return bool(self.project_ids or self.pairs or self.unit_grant_ids)

    @property
    def has_direct(self) -> bool:
        """A project or project_site grant (or admin): whole-form operations."""
        return bool(self.project_ids or self.pairs)

    def unit_subtree(self):
        """Unexecuted SELECT of the unit subtree's ids, or ``None``."""
        if not self.unit_grant_ids:
            return None
        return subtree_select(self.unit_grant_ids)

    def form_condition(self):
        """``VaForms`` condition for the project and pair grants, or ``None``."""
        clauses = []
        if self.project_ids:
            clauses.append(VaForms.project_id.in_(sorted(self.project_ids)))
        if self.pairs:
            clauses.append(sa.tuple_(VaForms.project_id, VaForms.site_id).in_(sorted(self.pairs)))
        return sa.or_(*clauses) if clauses else None

    def active_pairs(self) -> set[tuple[str, str]]:
        """Pair grants plus every active site of a project grant (one query)."""
        from app.services.submission_analytics_mv import _expand_project_ids_to_active_pairs

        return set(self.pairs) | _expand_project_ids_to_active_pairs(sorted(self.project_ids))


def _list_scope(user):
    """``authz`` LIST_DATA scope on submissions, less the training project when
    the request runs in the exclude scope (docs/policy/training-demo-project.md)."""
    return sa.and_(
        scope_filter(user, Action.LIST_DATA), *training_scope.form_conditions(VaSubmissions.va_form_id)
    )


def _without_training_units(unit_ids: frozenset[uuid.UUID], training_id: str) -> frozenset[uuid.UUID]:
    """*unit_ids* less the units of the training project (one query)."""
    if not unit_ids:
        return unit_ids
    training_units = set(db.session.scalars(
        sa.select(MasOrgUnit.org_unit_id).where(
            MasOrgUnit.org_unit_id.in_(unit_ids), MasOrgUnit.project_id == training_id
        )
    ))
    return frozenset(unit_ids - training_units)


def _without_training(scope: DmGrantScope) -> DmGrantScope:
    """*scope* with the training project's grants dropped while the request is
    in the exclude scope."""
    tid = training_scope.training_project_id()
    if training_scope.current() != training_scope.EXCLUDE or tid is None:
        return scope
    return DmGrantScope(
        project_ids=scope.project_ids - {tid},
        pairs=frozenset(pair for pair in scope.pairs if pair[0] != tid),
        unit_grant_ids=_without_training_units(scope.unit_grant_ids, tid),
        unit_project_ids=scope.unit_project_ids - {tid},
    )


def dm_grant_scope(user, *, viewers: bool = False, acting: bool = False) -> DmGrantScope:
    """The user's data-management grants (``_dm_grant_scope``), without the
    training project in the exclude scope."""
    return _without_training(_dm_grant_scope(user, viewers=viewers, acting=acting))


def _dm_grant_scope(user, *, viewers: bool = False, acting: bool = False) -> DmGrantScope:
    """The data-manager shaped grants of *user* (authz ``Lens.DM``), plus
    collaborator / collaborator_pii with *viewers* (``Lens.VIEWER``).
    *acting* keeps only the grants that hold data-manager powers (authz
    ``Lens.DM_ACT``: no view-only mentor data_manager, digitva-yg9j), for a
    caller that offers or gates an action such as form sync.

    Built from ``authz.resolve_grants`` (memoised per request), so closed
    projects are already gone. Admin holds every project, closed ones
    included, as the authz admin bypass does.
    """
    from app.models import VaAccessRoles, VaAccessScopeTypes, VaProjectMaster

    resolved = resolve_grants(user)
    if resolved.is_admin:
        return DmGrantScope(project_ids=frozenset(
            db.session.scalars(sa.select(VaProjectMaster.project_id)).all()
        ))
    grants = list(resolved.dm_grants() if acting else resolved.dm_view_grants())
    if viewers:
        grants += resolved.of((VaAccessRoles.collaborator, VaAccessRoles.collaborator_pii))
    units = [g for g in grants if g.scope_type == VaAccessScopeTypes.org_unit]
    return DmGrantScope(
        project_ids=frozenset(
            g.project_id for g in grants if g.scope_type == VaAccessScopeTypes.project
        ),
        pairs=frozenset(
            (g.project_id, g.site_id)
            for g in grants if g.scope_type == VaAccessScopeTypes.project_site
        ),
        unit_grant_ids=frozenset(g.org_unit_id for g in units),
        unit_project_ids=frozenset(g.project_id for g in units),
    )


def _dm_visible_forms_condition(user):
    """``VaForms`` condition: a form under a project or pair grant (with or
    without submissions, so a new form can still be synced), or one holding
    at least one submission the user may list (a unit grant reaches only the
    forms its subtree actually holds; the site roster and ODK ids of the
    rest of the project are not theirs)."""
    visible_submission = sa.exists(
        sa.select(1)
        .select_from(VaSubmissions)
        .where(
            VaSubmissions.va_form_id == VaForms.form_id,
            _list_scope(user),
        )
        .correlate(VaForms)
    )
    wide = dm_grant_scope(user, viewers=True).form_condition()
    if wide is None:
        return visible_submission
    # A project grant does not reach a site moved out of the project.
    active_pair = sa.exists(
        sa.select(1).where(
            VaProjectSites.project_id == VaForms.project_id,
            VaProjectSites.site_id == VaForms.site_id,
            VaProjectSites.project_site_status == VaStatuses.active,
        ).correlate(VaForms)
    )
    return sa.or_(sa.and_(wide, active_pair), visible_submission)


def dm_scoped_forms(user) -> list[dict]:
    """Forms visible for the data-management view, with their ODK mapping
    (``_dm_visible_forms_condition``), on active project-sites only."""
    if not dm_grant_scope(user, viewers=True):
        return []
    visible = _dm_visible_forms_condition(user)

    sync_runtime_forms_from_site_mappings()
    return [
        {
            "form_id": row.form_id,
            "project_id": row.project_id,
            "site_id": row.site_id,
            "site_name": row.site_name or row.site_id,
            "odk_project_id": row.odk_project_id,
            "odk_form_id": row.odk_form_id,
            "last_synced_at": row.last_synced_at.isoformat() if row.last_synced_at else None,
        }
        for row in db.session.execute(
            sa.select(
                VaForms.form_id,
                VaForms.project_id,
                VaForms.site_id,
                VaSiteMaster.site_name,
                MapProjectSiteOdk.odk_project_id,
                MapProjectSiteOdk.odk_form_id,
                MapProjectSiteOdk.last_synced_at,
            )
            .select_from(MapProjectSiteOdk)
            .join(
                VaProjectSites,
                sa.and_(
                    VaProjectSites.project_id == MapProjectSiteOdk.project_id,
                    VaProjectSites.site_id == MapProjectSiteOdk.site_id,
                    VaProjectSites.project_site_status == VaStatuses.active,
                ),
            )
            # The ODK ids are part of the join: a project-site may map several
            # Central forms, and each has its own va_forms row. Joining on the
            # pair alone would pair every form with every mapping.
            .join(
                VaForms,
                sa.and_(
                    VaForms.project_id == MapProjectSiteOdk.project_id,
                    VaForms.site_id == MapProjectSiteOdk.site_id,
                    VaForms.odk_form_id == MapProjectSiteOdk.odk_form_id,
                    VaForms.odk_project_id
                    == sa.cast(MapProjectSiteOdk.odk_project_id, sa.Text),
                    VaForms.form_status == VaStatuses.active,
                ),
            )
            .outerjoin(VaSiteMaster, VaSiteMaster.site_id == VaForms.site_id)
            .where(visible)
            .order_by(VaForms.project_id, VaForms.site_id, VaForms.form_id)
        ).mappings().all()
    ]


def filter_scoped_forms(
    scoped_forms: list[dict],
    project_ids: list[str] | None,
    site_ids: list[str] | None,
) -> list[dict]:
    selected_projects = set(project_ids or [])
    selected_sites = set(site_ids or [])
    return [
        form
        for form in scoped_forms
        if (not selected_projects or form["project_id"] in selected_projects)
        and (not selected_sites or form["site_id"] in selected_sites)
    ]


def preview_sync(forms: list[dict]) -> dict:
    """What syncing *forms* (``dm_scoped_forms`` rows the caller may sync)
    would do: per form and in total, local vs ODK submission counts, the
    instances not yet fetched, local rows ODK no longer has, and ODK's
    updated-since-last-sync count (None when unknown).

    One query for every form's local ids; one ODK client, one instance-id
    listing and one delta count per mapped form. A form with no ODK mapping
    is ``unmapped``. A delta-count failure leaves that form's
    ``updated_candidates`` None; any other ODK or database error propagates.
    """
    # Imported here, not at module level: tests patch these names in app.utils.
    from app.utils import va_odk_delta_count, va_odk_fetch_instance_ids
    from app.utils.va_odk.va_odk_01_clientsetup import va_odk_clientsetup

    totals = {
        "forms": len(forms), "local_submissions": 0, "odk_submissions": 0,
        "new_fetch_candidates": 0, "missing_in_odk_flags": 0, "updated_candidates": 0,
    }
    if not forms:
        return {"totals": totals, "forms": []}

    local_sids_by_form = defaultdict(set)
    for form_id, va_sid in db.session.execute(
        sa.select(VaSubmissions.va_form_id, VaSubmissions.va_sid).where(
            VaSubmissions.va_form_id.in_({form["form_id"] for form in forms})
        )
    ):
        local_sids_by_form[form_id].add(va_sid)

    forms_preview = []
    for form in forms:
        local_sids = local_sids_by_form[form["form_id"]]
        if not form["odk_project_id"] or not form["odk_form_id"]:
            forms_preview.append({
                "form_id": form["form_id"], "project_id": form["project_id"],
                "site_id": form["site_id"], "site_name": form["site_name"],
                "last_synced_at": form["last_synced_at"],
                "local_submissions": len(local_sids), "odk_submissions": 0,
                "new_fetch_candidates": 0, "missing_in_odk_flags": 0,
                "updated_candidates": None, "preview_status": "unmapped",
            })
            totals["local_submissions"] += len(local_sids)
            continue

        client = va_odk_clientsetup(project_id=form["project_id"])
        odk_ids = va_odk_fetch_instance_ids(
            SimpleNamespace(
                form_id=form["form_id"], project_id=form["project_id"],
                odk_project_id=form["odk_project_id"], odk_form_id=form["odk_form_id"],
            ),
            client=client,
        )
        form_id_lower = form["form_id"].lower()
        expected = {f"{iid}-{form_id_lower}" for iid in odk_ids}
        missing_locally = max(len(expected - local_sids), 0)
        missing_in_odk = max(len(local_sids - expected), 0)
        updated_candidates = None
        if form["last_synced_at"]:
            try:
                updated_candidates = va_odk_delta_count(
                    odk_project_id=int(form["odk_project_id"]),
                    odk_form_id=form["odk_form_id"],
                    since=datetime.fromisoformat(form["last_synced_at"]),
                    app_project_id=form["project_id"],
                    client=client,
                )
            except Exception:
                updated_candidates = None

        forms_preview.append({
            "form_id": form["form_id"], "project_id": form["project_id"],
            "site_id": form["site_id"], "site_name": form["site_name"],
            "last_synced_at": form["last_synced_at"],
            "local_submissions": len(local_sids), "odk_submissions": len(odk_ids),
            "new_fetch_candidates": missing_locally, "missing_in_odk_flags": missing_in_odk,
            "updated_candidates": updated_candidates, "preview_status": "ok",
        })
        totals["local_submissions"] += len(local_sids)
        totals["odk_submissions"] += len(odk_ids)
        totals["new_fetch_candidates"] += missing_locally
        totals["missing_in_odk_flags"] += missing_in_odk
        if updated_candidates is not None:
            totals["updated_candidates"] += updated_candidates

    return {"totals": totals, "forms": forms_preview}


# ---------------------------------------------------------------------------
# Stats
# ---------------------------------------------------------------------------

def _odk_sync_condition(odk_sync: str):
    """Return the va_submissions condition for the DM "ODK Sync" filter.

    ``missing_in_odk`` shows only submissions retired from ODK, ``all`` shows
    both, and every other value — including the empty default — shows only
    submissions still in ODK (docs/policy/odk-retired-submissions.md).
    """
    if odk_sync == ODK_SYNC_MISSING:
        return submission_is_retired()
    if odk_sync == ODK_SYNC_ALL:
        return sa.true()
    return submission_is_in_odk()


def _local_date_conditions(user, date_from, date_to, column=None) -> list:
    """WHERE terms for date_from/date_to read as the user's local calendar days.

    The local-day bounds become UTC instants so the plain column (and its
    index) is compared, not a function of it. *column* is a naive-UTC
    datetime column, ``va_submission_date`` by default (the Users page grant
    grid passes ``VaUsers.user_created_at``). An unparseable bound is
    ignored, as an empty one is.
    """
    column = VaSubmissions.va_submission_date if column is None else column
    tz = pytz.timezone(va_user_timezone_name(user))

    def utc_midnight(raw, add_days=0):
        try:
            day = date.fromisoformat(str(raw)[:10]) + timedelta(days=add_days)
        except ValueError:
            return None
        return tz.localize(datetime(day.year, day.month, day.day)).astimezone(
            timezone.utc
        ).replace(tzinfo=None)

    conditions = []
    start = utc_midnight(date_from) if date_from else None
    end = utc_midnight(date_to, 1) if date_to else None
    if start is not None:
        conditions.append(column >= start)
    if end is not None:
        conditions.append(column < end)
    return conditions


def _local_wall_time(value, tz_name: str) -> str:
    """Naive-UTC *value* as local wall time (``YYYY-MM-DD HH:MM:SS``)."""
    if not value:
        return ""
    return (
        pytz.utc.localize(value).astimezone(pytz.timezone(tz_name)).strftime("%Y-%m-%d %H:%M:%S")
    )


def _csv_values(raw: str) -> list[str]:
    if not raw:
        return []
    return [value.strip() for value in raw.split(",") if value.strip()]


def _submission_analytics_mv_available() -> bool:
    """Return whether the analytics demographics materialized view currently exists."""
    return bool(
        db.session.execute(
            sa.text("SELECT to_regclass('va_submission_analytics_demographics_mv')")
        ).scalar_one()
    )


def _submission_cod_snapshot_mv_available() -> bool:
    """Return whether the COD snapshot materialized view currently exists."""
    return bool(
        db.session.execute(
            sa.text("SELECT to_regclass('va_submission_cod_snapshot_mv')")
        ).scalar_one()
    )


# ---------------------------------------------------------------------------
# ODK edit URL
# ---------------------------------------------------------------------------

def dm_odk_edit_url(user, va_sid: str) -> str | None:
    row = db.session.execute(
        sa.select(
            VaSubmissions.va_sid,
            VaSubmissions.org_unit_id,
            VaForms.project_id,
            VaForms.site_id,
            MapProjectSiteOdk.odk_project_id,
            MapProjectSiteOdk.odk_form_id,
            MasOdkConnections.base_url,
        )
        .select_from(VaSubmissions)
        .join(VaForms, VaForms.form_id == VaSubmissions.va_form_id)
        # Keyed on the ODK ids too: a project-site may map several Central
        # forms, and the edit link must point at this submission's own form.
        .join(
            MapProjectSiteOdk,
            sa.and_(
                MapProjectSiteOdk.project_id == VaForms.project_id,
                MapProjectSiteOdk.site_id == VaForms.site_id,
                MapProjectSiteOdk.odk_form_id == VaForms.odk_form_id,
                sa.cast(MapProjectSiteOdk.odk_project_id, sa.Text)
                == VaForms.odk_project_id,
            ),
        )
        .join(
            MapProjectOdk,
            MapProjectOdk.project_id == VaForms.project_id,
        )
        .join(
            MasOdkConnections,
            MasOdkConnections.connection_id == MapProjectOdk.connection_id,
        )
        .where(VaSubmissions.va_sid == va_sid)
    ).first()
    if not row:
        return None
    try:
        require(user, Action.TRIAGE, va_sid)
    except AuthzError:
        return None
    if not row.odk_project_id or not row.odk_form_id:
        return None
    instance_id = quote(resolve_odk_instance_id(row.va_sid), safe="")
    if not row.base_url:
        return None
    base_url = str(row.base_url).rstrip("/")
    return (
        f"{base_url}/projects/{int(row.odk_project_id)}/forms/"
        f"{row.odk_form_id}/submissions/{instance_id}"
    )


# ---------------------------------------------------------------------------
# Sync run helpers
# ---------------------------------------------------------------------------

def sync_run_target_label(run: VaSyncRun) -> str | None:
    if not run.progress_log:
        return None
    try:
        entries = json.loads(run.progress_log)
    except Exception:
        return None
    if not entries:
        return None
    bracket_tokens: list[str] = []
    for entry in entries:
        msg = entry.get("msg", "")
        match = re.match(r"^\[([^\]]+)\]", msg)
        if match:
            bracket_tokens.append(match.group(1))

    if not bracket_tokens:
        return None

    # Prefer explicit form IDs first.
    form_id = db.session.scalar(
        sa.select(VaForms.form_id).where(VaForms.form_id.in_(bracket_tokens)).limit(1)
    )
    if form_id:
        return str(form_id)

    # Older/single-submission runs may log the submission SID instead.
    submission_form_id = db.session.scalar(
        sa.select(VaSubmissions.va_form_id)
        .where(VaSubmissions.va_sid.in_(bracket_tokens))
        .limit(1)
    )
    if submission_form_id:
        return str(submission_form_id)

    return bracket_tokens[0]


def sync_run_entries(run: VaSyncRun) -> list[dict]:
    if not run.progress_log:
        return []
    try:
        entries = json.loads(run.progress_log)
        return entries if isinstance(entries, list) else []
    except Exception:
        return []


# ---------------------------------------------------------------------------
# Audit
# ---------------------------------------------------------------------------

# ---------------------------------------------------------------------------
# Paginated submissions table
# ---------------------------------------------------------------------------

def _triage_sids(user, sids: list[str]) -> set[str]:
    """Which of *sids* *user* may triage (``Action.TRIAGE``: a data-manager
    acting grant covering it, or admin); one query for a bounded page of ids.
    Empty input costs no query."""
    if not sids:
        return set()
    return set(db.session.scalars(
        sa.select(VaSubmissions.va_sid).where(VaSubmissions.va_sid.in_(sids), scope_filter(user, Action.TRIAGE))
    ))


def _coder_not_codeable_notes(sids) -> dict[str, tuple[str, str | None]]:
    """``{va_sid: (reason, remark)}`` of the operative coder Not Codeable
    (active, not tester output; the latest when several) of *sids*, one
    bounded page of ids. Empty input costs no query."""
    sids = list(dict.fromkeys(sids))
    if not sids:
        return {}
    rows = db.session.execute(
        sa.select(VaCoderReview.va_sid, VaCoderReview.va_creview_reason, VaCoderReview.va_creview_other)
        .where(
            VaCoderReview.va_sid.in_(sids),
            VaCoderReview.va_creview_status == VaStatuses.active,
            VaCoderReview.is_tester.is_(False),
        )
        .order_by(VaCoderReview.va_sid, VaCoderReview.va_creview_createdat.desc())
        .distinct(VaCoderReview.va_sid)
    ).all()
    return {row.va_sid: (row.va_creview_reason, row.va_creview_other) for row in rows}


#: States whose page rows may hold an open revision request (digitva-wc76f).
_REVISION_OPEN_STATES = NOT_CODEABLE_STATES | {"finalized_upstream_changed"}

_WORKFLOW_LABEL = {
    "not_codeable_by_data_manager": "Flagged by Data Manager",
    "not_codeable_by_coder":        "Not Codeable By Coder",
    "ready_for_coding":             "Ready for Coding",
    "screening_pending":            "Screening Pending",
    "attachment_sync_pending":      "Attachment Sync Pending",
    "coding_in_progress":           "Coding In Progress",
    "coder_finalized":              "Coder Finalized",
    "finalized_upstream_changed":   "Finalized - ODK Data Changed",
    SENT_BACK_FOR_REVISION:         "Sent back for revision",
    "consent_refused":              "Consent Refused",
}

# "va_submission_date" is added per request in dm_submissions_page: its sort key
# is the viewer's local calendar day.
_SORT_FIELDS = {
    "va_uniqueid_masked": VaSubmissions.va_uniqueid_masked,
    "project_id":         VaForms.project_id,
    "site_id":            VaForms.site_id,
    "workflow_state":     VaSubmissionWorkflow.workflow_state,
    "va_dmreview_createdat": VaDataManagerReview.va_dmreview_createdat,
}


def dm_submissions_page(
    user,
    *,
    page: int = 1,
    per_page: int = 25,
    search: str = "",
    project: str = "",
    site: str = "",
    date_from: str | None = None,
    date_to: str | None = None,
    death_from: str | None = None,
    death_to: str | None = None,
    odk_status: str = "",
    smartva: str = "",
    age_group: str = "",
    gender: str = "",
    odk_sync: str = "",
    workflow: str = "",
    visit_note: str = "",
    org_unit: str = "",
    sort_field: str = "va_submission_date",
    sort_dir: str = "desc",
) -> dict:
    """Return one page of submission rows for the data manager table.

    ``odk_sync`` defaults to "in sync": submissions retired from ODK are left
    out unless it is ``"all"`` or ``"missing_in_odk"``. ``visit_note`` ("1")
    keeps only cases whose active payload carries a visit note; ``org_unit``
    keeps the subtree of that organization unit (within the viewer's scope).
    Each consent-refusal row carries ``visit_note`` (date only on a row of a
    project where the viewer has no PII, ``pii_scope``). Staff identity is
    decided per row by project (digitva-ssg7.3).
    """
    from app.utils import va_render_serialisedates
    tz_name = va_user_timezone_name(user)
    coder_final_user = sa.orm.aliased(VaUsers)
    reviewer_final_user = sa.orm.aliased(VaUsers)

    attachment_counts, smartva_sids, smartva_failed_sids, _mv_ref, conditions = _dm_submission_query_parts(
        user,
        search=search,
        project=project,
        site=site,
        date_from=date_from,
        date_to=date_to,
        death_from=death_from,
        death_to=death_to,
        odk_status=odk_status,
        smartva=smartva,
        age_group=age_group,
        gender=gender,
        odk_sync=odk_sync,
        workflow=workflow,
        visit_note=visit_note,
        org_unit=org_unit,
    )
    active_final = (
        sa.select(
            VaFinalAssessments.va_sid.label("va_sid"),
            VaFinalAssessments.va_finassess_by,
            VaFinalAssessments.va_finassess_createdat,
        )
        .where(VaFinalAssessments.va_finassess_status == VaStatuses.active)
        .subquery()
    )
    active_reviewer_final = (
        sa.select(
            VaReviewerFinalAssessments.va_sid.label("va_sid"),
            VaReviewerFinalAssessments.va_rfinassess_by,
            VaReviewerFinalAssessments.va_rfinassess_createdat,
        )
        .where(VaReviewerFinalAssessments.va_rfinassess_status == VaStatuses.active)
        .subquery()
    )
    pii = pii_scope(user)

    analytics_age_band_column = (
        _mv_ref.c.analytics_age_band
        if _mv_ref is not None
        else sa.literal(None).label("analytics_age_band")
    )
    base_q = (
        sa.select(
            VaSubmissions.va_sid,
            VaSubmissions.va_uniqueid_masked,
            VaForms.project_id,
            VaForms.site_id,
            VaForms.form_source,
            va_local_date(VaSubmissions.va_submission_date, tz_name).label("va_submission_date"),
            VaSubmissions.va_data_collector,
            sa.func.coalesce(attachment_counts.c.cnt, 0).label("attachment_count"),
            sa.case((smartva_sids.c.va_sid.is_not(None), True), else_=False).label("has_smartva"),
            sa.case((smartva_failed_sids.c.va_sid.is_not(None), True), else_=False).label("has_smartva_failed"),
            VaSubmissions.va_odk_reviewstate,
            VaSubmissions.va_odk_reviewcomments,
            VaSubmissions.va_sync_issue_code,
            VaSubmissions.va_sync_issue_updated_at,
            VaSubmissionWorkflow.workflow_state,
            VaDataManagerReview.va_dmreview_createdat,
            VaDataManagerReview.va_dmreview_reason,
            VaDataManagerReview.va_dmreview_other,
            analytics_age_band_column,
            VaSubmissions.va_deceased_gender,
            VaSubmissions.va_consent,
            sa.case(
                (
                    active_reviewer_final.c.va_rfinassess_createdat.is_not(None),
                    active_reviewer_final.c.va_rfinassess_createdat,
                ),
                else_=active_final.c.va_finassess_createdat,
            ).label("coded_on"),
            sa.case(
                (
                    active_reviewer_final.c.va_rfinassess_createdat.is_not(None),
                    reviewer_final_user.name,
                ),
                else_=coder_final_user.name,
            ).label("coded_by"),
        )
        .select_from(VaSubmissions)
        .join(VaForms, VaForms.form_id == VaSubmissions.va_form_id)
        .join(VaSubmissionWorkflow, VaSubmissionWorkflow.va_sid == VaSubmissions.va_sid)
        .outerjoin(attachment_counts, attachment_counts.c.va_sid == VaSubmissions.va_sid)
        .outerjoin(smartva_sids, smartva_sids.c.va_sid == VaSubmissions.va_sid)
        .outerjoin(smartva_failed_sids, smartva_failed_sids.c.va_sid == VaSubmissions.va_sid)
        .outerjoin(VaDataManagerReview, sa.and_(
            VaDataManagerReview.va_sid == VaSubmissions.va_sid,
            VaDataManagerReview.va_dmreview_status == VaStatuses.active,
        ))
        .outerjoin(active_final, active_final.c.va_sid == VaSubmissions.va_sid)
        .outerjoin(
            coder_final_user,
            coder_final_user.user_id == active_final.c.va_finassess_by,
        )
        .outerjoin(active_reviewer_final, active_reviewer_final.c.va_sid == VaSubmissions.va_sid)
        .outerjoin(
            reviewer_final_user,
            reviewer_final_user.user_id == active_reviewer_final.c.va_rfinassess_by,
        )
        .where(sa.and_(*conditions))
    )
    if _mv_ref is not None:
        base_q = base_q.outerjoin(_mv_ref, _mv_ref.c.va_sid == VaSubmissions.va_sid)
    count_q = (
        sa.select(sa.func.count())
        .select_from(VaSubmissions)
        .join(VaForms, VaForms.form_id == VaSubmissions.va_form_id)
        .join(VaSubmissionWorkflow, VaSubmissionWorkflow.va_sid == VaSubmissions.va_sid)
        .outerjoin(attachment_counts, attachment_counts.c.va_sid == VaSubmissions.va_sid)
        .outerjoin(smartva_sids, smartva_sids.c.va_sid == VaSubmissions.va_sid)
        .outerjoin(smartva_failed_sids, smartva_failed_sids.c.va_sid == VaSubmissions.va_sid)
        .outerjoin(VaDataManagerReview, sa.and_(
            VaDataManagerReview.va_sid == VaSubmissions.va_sid,
            VaDataManagerReview.va_dmreview_status == VaStatuses.active,
        ))
        .where(sa.and_(*conditions))
    )
    if _mv_ref is not None:
        count_q = count_q.outerjoin(_mv_ref, _mv_ref.c.va_sid == VaSubmissions.va_sid)

    coded_on_sort_col = sa.case(
        (
            active_reviewer_final.c.va_rfinassess_createdat.is_not(None),
            active_reviewer_final.c.va_rfinassess_createdat,
        ),
        else_=active_final.c.va_finassess_createdat,
    )
    coded_by_sort_col = sa.case(
        (
            active_reviewer_final.c.va_rfinassess_createdat.is_not(None),
            reviewer_final_user.name,
        ),
        else_=coder_final_user.name,
    )
    sort_fields = {
        **_SORT_FIELDS,
        "va_submission_date": va_local_date(VaSubmissions.va_submission_date, tz_name),
        "coded_on": coded_on_sort_col,
        "coded_by": coded_by_sort_col,
    }
    # A redacted viewer must not learn which cases share a coder by sorting
    # on the hidden column (digitva-10fd): no PII anywhere falls back to the
    # default sort; else rows of projects without PII sort as uncoded.
    if sort_field == "coded_by":
        if not pii.any:
            sort_field = "va_submission_date"
        elif not pii.everywhere:
            sort_fields["coded_by"] = sa.case((pii.condition(VaForms.project_id), coded_by_sort_col))
    sort_col = sort_fields.get(sort_field, sort_fields["va_submission_date"])
    # Empty values (no submission date, never coded) go last either way.
    order = (sort_col.desc() if sort_dir == "desc" else sort_col.asc()).nulls_last()
    offset = (page - 1) * per_page
    total = db.session.execute(count_q).scalar_one()
    rows = db.session.execute(
        base_q.order_by(order, VaForms.project_id, VaForms.site_id, VaSubmissions.va_sid)
        .limit(per_page)
        .offset(offset)
    ).mappings().all()

    has_more = offset + len(rows) < total

    # One query for the page: which fuc rows are open revision requests
    # (send-back or reopen) rather than ODK changes, and which Not Codeable
    # rows a data manager sent back (digitva-wc76f).
    revision_sids = open_revision_request_sids(
        row["va_sid"] for row in rows if row.get("workflow_state") in _REVISION_OPEN_STATES
    )

    # The Not Codeable reason and remark the data manager reads before
    # sending a case back (digitva-wc76f): only on rows the caller may triage
    # (a data-manager acting grant covering the row, or admin), one query for
    # the page; then one for the coder's notes of those rows.
    triage_sids = _triage_sids(user, [row["va_sid"] for row in rows if row.get("workflow_state") in NOT_CODEABLE_STATES])
    coder_nc = _coder_not_codeable_notes(
        row["va_sid"] for row in rows
        if row.get("workflow_state") == "not_codeable_by_coder" and row["va_sid"] in triage_sids
    )

    # The page's visit notes (consent refusals only): one query for the rows
    # whose project shows PII, one for the rest, so a redacted row's sealed
    # address is never opened.
    refusals = [row for row in rows if str(row.get("va_consent") or "").strip().lower() == "no"]
    visit_notes = {
        **visit_notes_for([r["va_sid"] for r in refusals if pii.sees(r["project_id"])], redact_pii=False),
        **visit_notes_for([r["va_sid"] for r in refusals if not pii.sees(r["project_id"])], redact_pii=True),
    }

    # The page's case numbers (docs/policy/case-numbers.md): one query.
    case_fields = case_number_lookup.submission_case_fields(row["va_sid"] for row in rows)

    data = []
    for row in rows:
        r = va_render_serialisedates(
            dict(row),
            ["va_submission_date", "va_dmreview_createdat"],
        )
        fields = case_fields.get(r["va_sid"]) or {}
        r.update(fields or {"case_number": None, "interview_seq": None, "phone_alias": None})
        r["case_label"] = case_number_lookup.case_label(**fields) if fields else None
        redact_pii = not pii.sees(r["project_id"])
        r["visit_note"] = visit_note_for_viewer(visit_notes.get(r["va_sid"]), redact_pii=redact_pii)
        r["coded_on"] = _format_datetime_for_current_user(row.get("coded_on"))
        r["workflow_label"] = _WORKFLOW_LABEL.get(r.get("workflow_state", ""), r.get("workflow_state", ""))
        r["revision_requested"] = r["va_sid"] in revision_sids
        # The Not Codeable reason and remark, for a caller who may triage the
        # row only; the free-text remark is withheld from a redacted viewer.
        dm_reason, dm_remark = r.pop("va_dmreview_reason", None), r.pop("va_dmreview_other", None)
        if r["va_sid"] in triage_sids:
            by_dm = r.get("workflow_state") == "not_codeable_by_data_manager"
            reason, remark = (dm_reason, dm_remark) if by_dm else coder_nc.get(r["va_sid"], (None, None))
            r["not_codeable_reason"] = reason
            r["not_codeable_reason_label"] = not_codeable_reason_label(reason, "data_manager" if by_dm else "coder")
            r["not_codeable_remark"] = None if redact_pii else remark
        if r["revision_requested"]:
            r["workflow_label"] = _WORKFLOW_LABEL[SENT_BACK_FOR_REVISION]

        r["odk_sync_status"] = "missing_in_odk" if r.get("va_sync_issue_code") == "missing_in_odk" else "in_sync"
        _redact_staff_identity_row(r, redact=redact_pii)
        data.append(r)

    last_page = max(1, math.ceil(total / per_page)) if per_page else 1
    return {
        "data": data,
        "page": page,
        "size": per_page,
        "offset": offset,
        "returned_count": len(data),
        "has_more": has_more,
        "last_page": last_page,
        "total": total,
    }


def _dm_submission_query_parts(
    user,
    *,
    search: str = "",
    project: str = "",
    site: str = "",
    date_from: str | None = None,
    date_to: str | None = None,
    death_from: str | None = None,
    death_to: str | None = None,
    odk_status: str = "",
    smartva: str = "",
    age_group: str = "",
    gender: str = "",
    odk_sync: str = "",
    workflow: str = "",
    visit_note: str = "",
    org_unit: str = "",
):
    """Return shared query pieces for the DM grid and full export.

    ``visit_note`` ("1") and ``org_unit`` (a unit's subtree, within the
    caller's scope) are the same filters the KPI cards apply
    (``build_dm_mv_filter_conditions``).

    ``odk_sync`` defaults to "in sync", so every export built on these pieces
    leaves out submissions retired from ODK unless asked for them.
    """
    attachment_counts = (
        sa.select(VaSubmissionAttachments.va_sid, sa.func.count().label("cnt"))
        .where(VaSubmissionAttachments.exists_on_odk.is_(True))
        .group_by(VaSubmissionAttachments.va_sid)
        .subquery()
    )
    smartva_sids = (
        sa.select(VaSmartvaResults.va_sid)
        .where(VaSmartvaResults.va_smartva_status == VaStatuses.active)
        .distinct()
        .subquery()
    )
    smartva_failed_sids = (
        sa.select(VaSmartvaResults.va_sid)
        .where(
            VaSmartvaResults.va_smartva_status == VaStatuses.active,
            VaSmartvaResults.va_smartva_outcome == VaSmartvaResults.OUTCOME_FAILED,
        )
        .distinct()
        .subquery()
    )
    _mv_ref = None
    if _submission_analytics_mv_available():
        _mv_ref = sa.table(
            "va_submission_analytics_demographics_mv",
            sa.column("va_sid"),
            sa.column("analytics_age_band"),
        )
    # Confirmed-duplicate web cases leave the grid and every export built here.
    conditions = [
        _list_scope(user),
        not_confirmed_duplicate_condition(VaSubmissions.va_sid),
    ]
    project_values = _csv_values(project)
    site_values = _csv_values(site)

    if search:
        conditions.append(
            _dm_search_condition(search, staff_visible=pii_scope(user).condition(VaForms.project_id))
        )
    if project_values:
        conditions.append(VaForms.project_id.in_(project_values))
    if site_values:
        conditions.append(VaForms.site_id.in_(site_values))
    conditions.extend(_local_date_conditions(user, date_from, date_to))
    conditions.extend(death_date_conditions(VaSubmissions.va_sid, death_from, death_to))
    if odk_status == "hasIssues":
        conditions.append(VaSubmissions.va_odk_reviewstate == "hasIssues")
    elif odk_status == "approved":
        conditions.append(VaSubmissions.va_odk_reviewstate == "approved")
    elif odk_status == "no_review_state":
        conditions.append(VaSubmissions.va_odk_reviewstate.is_(None))
    if smartva == "available":
        conditions.append(smartva_sids.c.va_sid.is_not(None))
    elif smartva == "missing":
        conditions.append(smartva_sids.c.va_sid.is_(None))
    elif smartva == "failed":
        conditions.append(smartva_failed_sids.c.va_sid.is_not(None))
    if age_group:
        if _mv_ref is None:
            conditions.append(sa.false())
        else:
            conditions.append(_mv_ref.c.analytics_age_band == age_group)
    if gender:
        conditions.append(
            sa.func.lower(VaSubmissions.va_deceased_gender) == gender.strip().lower()
        )
    conditions.append(_odk_sync_condition(odk_sync))
    if visit_note == "1":
        conditions.append(has_visit_note_condition())
    if org_unit:
        conditions.append(org_unit_subtree_condition(VaSubmissions.org_unit_id, org_unit))
    if workflow:
        if workflow == "pending_coding":
            conditions.append(VaSubmissionWorkflow.workflow_state.in_(PENDING_STATES))
        elif workflow == "coded":
            conditions.append(VaSubmissionWorkflow.workflow_state.in_(DM_CODED_STATES))
        else:
            conditions.extend(workflow_filter_conditions(
                workflow, VaSubmissionWorkflow.workflow_state, VaSubmissions.va_sid
            ))

    return attachment_counts, smartva_sids, smartva_failed_sids, _mv_ref, conditions


def _serialize_csv_cell(value):
    if value is None:
        return ""
    if isinstance(value, (list, dict)):
        return safe_cell(json.dumps(value, ensure_ascii=True, sort_keys=True))
    return safe_cell(str(value))


def _raw_csv_cell(value):
    """Like ``_serialize_csv_cell`` without the formula guard (SmartVA input only)."""
    if value is None:
        return ""
    if isinstance(value, (list, dict)):
        return json.dumps(value, ensure_ascii=True, sort_keys=True)
    return str(value)


def _mapping_columns(headers, cell=lambda value: value) -> list[tuple]:
    """Column specs reading each header from a mapping record, through *cell*."""
    return [(header, lambda record, header=header: cell(record.get(header))) for header in headers]


def _write_csv(out, columns, records) -> None:
    """Write *records* to the text handle *out* as CSV, the one writer of the DM exports.

    *columns* is the export's column spec: ``(header, get)`` pairs in column
    order, where ``get(record)`` returns the cell as the csv module takes it
    (None is an empty cell, anything else is ``str()``-ed). A header listed
    twice — a payload key that is also a base or org-unit header — writes the
    value of its LAST column in both cells: each export used to fill one dict
    per row and write it with ``csv.DictWriter``, and the files must not change.
    *records* is consumed lazily, so a spool replays without being loaded.
    """
    writer = csv.DictWriter(out, fieldnames=[header for header, _ in columns], extrasaction="ignore")
    writer.writeheader()
    for record in records:
        writer.writerow({header: get(record) for header, get in columns})


CSV_EXPORT_OMIT_BASE_HEADERS = frozenset(
    {
        "va_uniqueid_real",
        "va_instance_name",
        "va_data_collector",
    }
)

CSV_EXPORT_OMIT_PAYLOAD_FIELDS = frozenset(
    {
        "unique_id",
        "unique_id2",
        "instanceName",
        "SubmitterName",
        "Id10476_audio",
        "imagenarr",
        "md_im1",
        "md_im2",
        "md_im3",
        "md_im4",
        "md_im5",
        "md_im6",
        "md_im7",
        "md_im8",
        "md_im9",
        "md_im10",
        "md_im11",
        "md_im12",
        "md_im13",
        "md_im14",
        "md_im15",
        "md_im16",
        "md_im17",
        "md_im18",
        "md_im19",
        "md_im20",
        "md_im21",
        "md_im22",
        "md_im23",
        "md_im24",
        "md_im25",
        "md_im26",
        "md_im27",
        "md_im28",
        "md_im29",
        "md_im30",
        "ds_im1",
        "ds_im2",
        "ds_im3",
        "ds_im4",
        "ds_im5",
        # Equity caste / ethnicity: the one equity answer that is personal
        # data (owner 2026-11-12, docs/policy/digitva-who-form-overrides.md).
        "social_group",
    }
)


def _pii_status_for_form(
    form_id, status_by_form: dict, *, withhold_unconfirmed: bool = True
):
    """Resolve one form's PII set status into *status_by_form*, once per form.

    Returns the status, or None for an empty form id (nothing is cached, so
    :func:`_filter_export_payload` treats it as unconfirmed). The unconfirmed
    warning is logged on the first sight of the form only.

    ``withhold_unconfirmed`` only selects the warning this logs; it must match
    the value the caller passes to :func:`_filter_export_payload`, so the log
    says what actually happened to the payload.
    """
    from app.services.field_mapping_service import PiiSetStatus, get_mapping_service
    from app.utils import va_get_form_type_code_for_form

    if not form_id:
        return None
    if form_id in status_by_form:
        return status_by_form[form_id]
    form_type_code = va_get_form_type_code_for_form(form_id)
    status = (
        get_mapping_service().get_pii_set_status(form_type_code)
        if form_type_code
        else PiiSetStatus(confirmed=False, field_ids=frozenset(), owned_flagged_count=0)
    )
    if not status.confirmed:
        # Once per form, not once per row: an export of an unconfirmed
        # form type is thousands of withheld rows.
        log.warning(
            "pii set unconfirmed | %s | %s",
            form_type_code or form_id,
            "export payload withheld"
            if withhold_unconfirmed
            else "smartva input export not withheld",
        )
    status_by_form[form_id] = status
    return status


def _export_spool():
    """A binary scratch file for one export's rows, deleted when closed.

    Lives beside the export store's own scratch files so one setting moves
    both off a small root disk.
    """
    return tempfile.TemporaryFile(
        dir=current_app.config.get("DB_BACKUP_TMP_DIR") or tempfile.gettempdir()
    )


def _stream_export_rows(query):
    """The export query as Core mapping rows from one server-side cursor.

    ``yield_per`` keeps the driver from materialising the result, and a
    mapping row holds no ORM identity, so a 100k-row export never exists in
    memory at once. Nothing may commit or roll back while this is iterated: it
    closes the cursor.
    """
    # A server-side cursor is otherwise planned for fast start
    # (cursor_tuple_fraction defaults to 0.1), which changes the join plan and
    # so the row order of this unordered query. 1.0 plans it like the buffered
    # query. SET LOCAL ends with the transaction and affects cursor planning only.
    db.session.execute(sa.text("SET LOCAL cursor_tuple_fraction = 1.0"))
    return db.session.execute(query.execution_options(yield_per=500)).mappings()


def _read_spool(spool):
    """Yield the pickled rows written to *spool*, in write order."""
    spool.seek(0)
    while True:
        try:
            yield pickle.load(spool)
        except EOFError:
            return


def _filter_export_payload(
    payload: dict,
    *,
    form_id: str,
    pii_status_by_form: dict,
    withhold_unconfirmed: bool = True,
) -> dict:
    """Drop the payload fields an export must not carry.

    Withholds the payload entirely when the form type's PII set is
    unconfirmed — nobody has said which of its fields are personal data, so
    none of them can be exported on the strength of that silence. Column
    shape is unaffected: headers come from the confirmed forms in the same
    export and a withheld row writes those columns empty. See
    docs/policy/access-control-model.md, "The PII set must be confirmed per
    form type".

    ``withhold_unconfirmed=False`` is the one documented exemption: the
    SmartVA input export is an admin/data-manager processing feed, not a
    viewer surface, and withholding there would make SmartVA unusable on any
    new questionnaire. It still strips the flagged fields, exactly as it did
    before the set was confirmable.
    """
    status = pii_status_by_form.get(form_id)
    if (status is None or not status.confirmed) and withhold_unconfirmed:
        return {}

    blocked_fields = CSV_EXPORT_OMIT_PAYLOAD_FIELDS | set(
        status.field_ids if status is not None else ()
    )
    return {
        key: value for key, value in (payload or {}).items() if key not in blocked_fields
    }


#: The case-number columns appended to the submissions export.
CSV_EXPORT_CASE_NUMBER_HEADERS = ("case_number", "interview_seq", "phone_alias")
#: The case of an export row, by its number. An alias: the exports' filters
#: hold subqueries on the register that must not correlate with this join.
_case_death = sa.orm.aliased(VaDeathRegister, name="case_death")


def _dm_submission_export_row(row, export_tz: str, redact_pii: bool) -> dict:
    """One submissions-export row's base cells, staff identity redacted."""
    export_row = {
        **{header: row.get(header) for header in CSV_EXPORT_CASE_NUMBER_HEADERS},
        "va_sid": row.get("va_sid"),
        "project_id": row.get("project_id"),
        "site_id": row.get("site_id"),
        "va_form_id": row.get("va_form_id"),
        "va_uniqueid_masked": row.get("va_uniqueid_masked"),
        "va_submission_date": _local_wall_time(
            row.get("va_submission_date"), export_tz
        ),
        "va_odk_updatedat": row.get("va_odk_updatedat"),
        "va_odk_reviewstate": row.get("va_odk_reviewstate"),
        "va_odk_reviewcomments": _serialize_csv_cell(row.get("va_odk_reviewcomments")),
        "va_sync_issue_code": row.get("va_sync_issue_code"),
        "va_sync_issue_detail": row.get("va_sync_issue_detail"),
        "va_sync_issue_updated_at": row.get("va_sync_issue_updated_at"),
        "va_consent": row.get("va_consent"),
        "va_narration_language": row.get("va_narration_language"),
        "va_deceased_age": row.get("va_deceased_age"),
        "va_deceased_gender": row.get("va_deceased_gender"),
        "va_deceased_age_normalized_days": row.get("va_deceased_age_normalized_days"),
        "va_deceased_age_normalized_years": row.get("va_deceased_age_normalized_years"),
        "va_deceased_age_source": row.get("va_deceased_age_source"),
        "va_country_iso3": row.get("va_country_iso3"),
        "attachment_count": row.get("attachment_count"),
        "has_smartva": row.get("has_smartva"),
        "has_smartva_failed": row.get("has_smartva_failed"),
        "analytics_age_band": row.get("analytics_age_band"),
        "workflow_state": row.get("workflow_state"),
        "workflow_reason": row.get("workflow_reason"),
        "workflow_updated_by_role": row.get("workflow_updated_by_role"),
        "workflow_updated_at": row.get("workflow_updated_at"),
        "dm_review_by": row.get("va_dmreview_by"),
        "dm_review_reason": row.get("va_dmreview_reason"),
        "dm_review_other": row.get("va_dmreview_other"),
        "dm_review_created_at": row.get("va_dmreview_createdat"),
        "dm_review_updated_at": row.get("va_dmreview_updatedat"),
        "initial_assess_by": row.get("va_iniassess_by"),
        "initial_immediate_cod": row.get("va_immediate_cod"),
        "initial_antecedent_cod": row.get("va_antecedent_cod"),
        "initial_other_conditions": row.get("va_other_conditions"),
        "initial_assess_created_at": row.get("va_iniassess_createdat"),
        "initial_assess_updated_at": row.get("va_iniassess_updatedat"),
        "coder_review_by": row.get("va_creview_by"),
        "coder_review_reason": row.get("va_creview_reason"),
        "coder_review_other": row.get("va_creview_other"),
        "coder_review_created_at": row.get("va_creview_createdat"),
        "coder_review_updated_at": row.get("va_creview_updatedat"),
        "reviewer_review_by": row.get("va_rreview_by"),
        "reviewer_review_narrpos": row.get("va_rreview_narrpos"),
        "reviewer_review_narrneg": row.get("va_rreview_narrneg"),
        "reviewer_review_narrchrono": row.get("va_rreview_narrchrono"),
        "reviewer_review_narrdoc": row.get("va_rreview_narrdoc"),
        "reviewer_review_narrcomorb": row.get("va_rreview_narrcomorb"),
        "reviewer_review_result": row.get("va_rreview"),
        "reviewer_review_fail": row.get("va_rreview_fail"),
        "reviewer_review_remark": row.get("va_rreview_remark"),
        "reviewer_review_created_at": row.get("va_rreview_createdat"),
        "reviewer_review_updated_at": row.get("va_rreview_updatedat"),
        "final_assess_by": row.get("va_finassess_by"),
        "final_conclusive_cod": row.get("va_conclusive_cod"),
        "final_assess_remark": row.get("va_finassess_remark"),
        "final_assess_created_at": row.get("va_finassess_createdat"),
        "final_assess_updated_at": row.get("va_finassess_updatedat"),
        "reviewer_final_assess_by": row.get("va_rfinassess_by"),
        "reviewer_final_conclusive_cod": row.get("reviewer_conclusive_cod"),
        "reviewer_final_assess_remark": row.get("va_rfinassess_remark"),
        "reviewer_final_assess_created_at": row.get("va_rfinassess_createdat"),
        "reviewer_final_assess_updated_at": row.get("va_rfinassess_updatedat"),
    }
    _redact_staff_identity_export_row(
        export_row,
        redact=redact_pii,
        headers=CSV_EXPORT_STAFF_IDENTITY_HEADERS,
    )
    return export_row


def write_dm_submissions_export_csv(
    out,
    user,
    *,
    search: str = "",
    project: str = "",
    site: str = "",
    date_from: str | None = None,
    date_to: str | None = None,
    death_from: str | None = None,
    death_to: str | None = None,
    odk_status: str = "",
    smartva: str = "",
    age_group: str = "",
    gender: str = "",
    odk_sync: str = "",
    workflow: str = "",
    visit_note: str = "",
    org_unit: str = "",
    sort_field: str = "va_submission_date",
    sort_dir: str = "desc",
) -> None:
    """Write a CSV export for all filtered DM submissions to the text handle *out*.

    ``va_submission_date`` is written in the user's local time, matching the
    grid and the date filters (the column was UTC).

    Two passes so memory stays flat: the query streams once, each row's
    finished cells and filtered payload are spooled to a scratch file, and the
    spool is replayed once the payload header union and the org-unit labels are
    known. ``out`` needs ``newline=""`` semantics (``io.StringIO`` or a
    ``newline=""`` file) because the csv module writes its own line endings.
    """
    export_tz = va_user_timezone_name(user)
    pii = pii_scope(user)
    attachment_counts, smartva_sids, smartva_failed_sids, _mv_ref, conditions = _dm_submission_query_parts(
        user,
        search=search,
        project=project,
        site=site,
        date_from=date_from,
        date_to=date_to,
        death_from=death_from,
        death_to=death_to,
        odk_status=odk_status,
        smartva=smartva,
        age_group=age_group,
        gender=gender,
        odk_sync=odk_sync,
        workflow=workflow,
        visit_note=visit_note,
        org_unit=org_unit,
    )

    active_ini = (
        sa.select(
            VaInitialAssessments.va_sid.label("va_sid"),
            VaInitialAssessments.va_iniassess_by,
            VaInitialAssessments.va_immediate_cod,
            VaInitialAssessments.va_antecedent_cod,
            VaInitialAssessments.va_other_conditions,
            VaInitialAssessments.va_iniassess_createdat,
            VaInitialAssessments.va_iniassess_updatedat,
        )
        .where(VaInitialAssessments.va_iniassess_status == VaStatuses.active)
        .subquery()
    )
    active_coder_review = (
        sa.select(
            VaCoderReview.va_sid.label("va_sid"),
            VaCoderReview.va_creview_by,
            VaCoderReview.va_creview_reason,
            VaCoderReview.va_creview_other,
            VaCoderReview.va_creview_createdat,
            VaCoderReview.va_creview_updatedat,
        )
        .where(VaCoderReview.va_creview_status == VaStatuses.active)
        .subquery()
    )
    active_dm_review = (
        sa.select(
            VaDataManagerReview.va_sid.label("va_sid"),
            VaDataManagerReview.va_dmreview_by,
            VaDataManagerReview.va_dmreview_reason,
            VaDataManagerReview.va_dmreview_other,
            VaDataManagerReview.va_dmreview_createdat,
            VaDataManagerReview.va_dmreview_updatedat,
        )
        .where(VaDataManagerReview.va_dmreview_status == VaStatuses.active)
        .subquery()
    )
    active_reviewer_review = (
        sa.select(
            VaReviewerReview.va_sid.label("va_sid"),
            VaReviewerReview.va_rreview_by,
            VaReviewerReview.va_rreview_narrpos,
            VaReviewerReview.va_rreview_narrneg,
            VaReviewerReview.va_rreview_narrchrono,
            VaReviewerReview.va_rreview_narrdoc,
            VaReviewerReview.va_rreview_narrcomorb,
            VaReviewerReview.va_rreview,
            VaReviewerReview.va_rreview_fail,
            VaReviewerReview.va_rreview_remark,
            VaReviewerReview.va_rreview_createdat,
            VaReviewerReview.va_rreview_updatedat,
        )
        .where(VaReviewerReview.va_rreview_status == VaStatuses.active)
        .subquery()
    )
    active_final = (
        sa.select(
            VaFinalAssessments.va_sid.label("va_sid"),
            VaFinalAssessments.va_finassess_by,
            VaFinalAssessments.va_conclusive_cod,
            VaFinalAssessments.va_finassess_remark,
            VaFinalAssessments.va_finassess_createdat,
            VaFinalAssessments.va_finassess_updatedat,
        )
        .where(VaFinalAssessments.va_finassess_status == VaStatuses.active)
        .subquery()
    )
    active_reviewer_final = (
        sa.select(
            VaReviewerFinalAssessments.va_sid.label("va_sid"),
            VaReviewerFinalAssessments.va_rfinassess_by,
            VaReviewerFinalAssessments.va_conclusive_cod.label("reviewer_conclusive_cod"),
            VaReviewerFinalAssessments.va_rfinassess_remark,
            VaReviewerFinalAssessments.va_rfinassess_createdat,
            VaReviewerFinalAssessments.va_rfinassess_updatedat,
        )
        .where(VaReviewerFinalAssessments.va_rfinassess_status == VaStatuses.active)
        .subquery()
    )

    analytics_age_band_column = (
        _mv_ref.c.analytics_age_band
        if _mv_ref is not None
        else sa.literal(None).label("analytics_age_band")
    )

    query = (
        sa.select(
            VaSubmissions.va_sid,
            VaSubmissions.va_form_id,
            VaSubmissions.va_uniqueid_masked,
            VaSubmissions.va_uniqueid_real,
            VaForms.project_id,
            VaForms.site_id,
            VaSubmissions.va_submission_date,
            VaSubmissions.va_odk_updatedat,
            VaSubmissions.va_data_collector,
            VaSubmissions.va_instance_name,
            VaSubmissions.va_odk_reviewstate,
            VaSubmissions.va_odk_reviewcomments,
            VaSubmissions.va_sync_issue_code,
            VaSubmissions.va_sync_issue_detail,
            VaSubmissions.va_sync_issue_updated_at,
            VaSubmissions.va_consent,
            VaSubmissions.va_narration_language,
            VaSubmissions.va_deceased_age,
            VaSubmissions.va_deceased_gender,
            VaSubmissions.va_deceased_age_normalized_days,
            VaSubmissions.va_deceased_age_normalized_years,
            VaSubmissions.va_deceased_age_source,
            VaSubmissions.va_country_iso3,
            VaSubmissions.org_unit_id,
            VaSubmissions.case_number,
            VaSubmissions.interview_seq,
            _case_death.phone_alias,
            VaSubmissionPayloadVersion.payload_data,
            sa.func.coalesce(attachment_counts.c.cnt, 0).label("attachment_count"),
            sa.case((smartva_sids.c.va_sid.is_not(None), True), else_=False).label("has_smartva"),
            sa.case((smartva_failed_sids.c.va_sid.is_not(None), True), else_=False).label("has_smartva_failed"),
            analytics_age_band_column,
            VaSubmissionWorkflow.workflow_state,
            VaSubmissionWorkflow.workflow_reason,
            VaSubmissionWorkflow.workflow_updated_by_role,
            VaSubmissionWorkflow.workflow_updated_at,
            active_dm_review.c.va_dmreview_by,
            active_dm_review.c.va_dmreview_reason,
            active_dm_review.c.va_dmreview_other,
            active_dm_review.c.va_dmreview_createdat,
            active_dm_review.c.va_dmreview_updatedat,
            active_ini.c.va_iniassess_by,
            active_ini.c.va_immediate_cod,
            active_ini.c.va_antecedent_cod,
            active_ini.c.va_other_conditions,
            active_ini.c.va_iniassess_createdat,
            active_ini.c.va_iniassess_updatedat,
            active_coder_review.c.va_creview_by,
            active_coder_review.c.va_creview_reason,
            active_coder_review.c.va_creview_other,
            active_coder_review.c.va_creview_createdat,
            active_coder_review.c.va_creview_updatedat,
            active_reviewer_review.c.va_rreview_by,
            active_reviewer_review.c.va_rreview_narrpos,
            active_reviewer_review.c.va_rreview_narrneg,
            active_reviewer_review.c.va_rreview_narrchrono,
            active_reviewer_review.c.va_rreview_narrdoc,
            active_reviewer_review.c.va_rreview_narrcomorb,
            active_reviewer_review.c.va_rreview,
            active_reviewer_review.c.va_rreview_fail,
            active_reviewer_review.c.va_rreview_remark,
            active_reviewer_review.c.va_rreview_createdat,
            active_reviewer_review.c.va_rreview_updatedat,
            active_final.c.va_finassess_by,
            active_final.c.va_conclusive_cod,
            active_final.c.va_finassess_remark,
            active_final.c.va_finassess_createdat,
            active_final.c.va_finassess_updatedat,
            active_reviewer_final.c.va_rfinassess_by,
            active_reviewer_final.c.reviewer_conclusive_cod,
            active_reviewer_final.c.va_rfinassess_remark,
            active_reviewer_final.c.va_rfinassess_createdat,
            active_reviewer_final.c.va_rfinassess_updatedat,
        )
        .select_from(VaSubmissions)
        .join(VaForms, VaForms.form_id == VaSubmissions.va_form_id)
        .join(VaSubmissionWorkflow, VaSubmissionWorkflow.va_sid == VaSubmissions.va_sid)
        .outerjoin(
            VaSubmissionPayloadVersion,
            VaSubmissionPayloadVersion.payload_version_id == VaSubmissions.active_payload_version_id,
        )
        .outerjoin(attachment_counts, attachment_counts.c.va_sid == VaSubmissions.va_sid)
        .outerjoin(smartva_sids, smartva_sids.c.va_sid == VaSubmissions.va_sid)
        .outerjoin(smartva_failed_sids, smartva_failed_sids.c.va_sid == VaSubmissions.va_sid)
        .outerjoin(active_dm_review, active_dm_review.c.va_sid == VaSubmissions.va_sid)
        .outerjoin(active_ini, active_ini.c.va_sid == VaSubmissions.va_sid)
        .outerjoin(active_coder_review, active_coder_review.c.va_sid == VaSubmissions.va_sid)
        .outerjoin(active_reviewer_review, active_reviewer_review.c.va_sid == VaSubmissions.va_sid)
        .outerjoin(active_final, active_final.c.va_sid == VaSubmissions.va_sid)
        .outerjoin(active_reviewer_final, active_reviewer_final.c.va_sid == VaSubmissions.va_sid)
        # The case's phone alias; unique_id is unique, so rows do not multiply.
        .outerjoin(_case_death, _case_death.unique_id == VaSubmissions.case_number)
        .where(sa.and_(*conditions))
    )
    if _mv_ref is not None:
        query = query.outerjoin(_mv_ref, _mv_ref.c.va_sid == VaSubmissions.va_sid)
    pii_payload_status_by_form: dict = {}
    payload_key_union: set = set()
    org_unit_ids: set = set()
    with _export_spool() as spool:
        result = _stream_export_rows(query)
        try:
            for row in result:
                _pii_status_for_form(row.get("va_form_id"), pii_payload_status_by_form)
                payload = _filter_export_payload(
                    row.get("payload_data") or {},
                    form_id=row.get("va_form_id"),
                    pii_status_by_form=pii_payload_status_by_form,
                )
                payload_key_union.update(payload.keys())
                org_unit_ids.add(row.get("org_unit_id"))
                pickle.dump(
                    (
                        _dm_submission_export_row(row, export_tz, not pii.sees(row.get("project_id"))),
                        payload,
                        row.get("org_unit_id"),
                    ),
                    spool,
                    protocol=pickle.HIGHEST_PROTOCOL,
                )
        finally:
            result.close()
        org_unit_labels = resolve_org_unit_export_labels(org_unit_ids)
        payload_headers = sorted(payload_key_union)

        base_headers = [
            "va_sid",
            "project_id",
            "site_id",
            "va_form_id",
            "va_uniqueid_masked",
            "va_uniqueid_real",
            "va_submission_date",
            "va_odk_updatedat",
            "va_data_collector",
            "va_instance_name",
            "va_odk_reviewstate",
            "va_odk_reviewcomments",
            "va_sync_issue_code",
            "va_sync_issue_detail",
            "va_sync_issue_updated_at",
            "va_consent",
            "va_narration_language",
            "va_deceased_age",
            "va_deceased_gender",
            "va_deceased_age_normalized_days",
            "va_deceased_age_normalized_years",
            "va_deceased_age_source",
            "va_country_iso3",
            "attachment_count",
            "has_smartva",
            "analytics_age_band",
            "workflow_state",
            "workflow_reason",
            "workflow_updated_by_role",
            "workflow_updated_at",
            "dm_review_by",
            "dm_review_reason",
            "dm_review_other",
            "dm_review_created_at",
            "dm_review_updated_at",
            "initial_assess_by",
            "initial_immediate_cod",
            "initial_antecedent_cod",
            "initial_other_conditions",
            "initial_assess_created_at",
            "initial_assess_updated_at",
            "coder_review_by",
            "coder_review_reason",
            "coder_review_other",
            "coder_review_created_at",
            "coder_review_updated_at",
            "reviewer_review_by",
            "reviewer_review_narrpos",
            "reviewer_review_narrneg",
            "reviewer_review_narrchrono",
            "reviewer_review_narrdoc",
            "reviewer_review_narrcomorb",
            "reviewer_review_result",
            "reviewer_review_fail",
            "reviewer_review_remark",
            "reviewer_review_created_at",
            "reviewer_review_updated_at",
            "final_assess_by",
            "final_conclusive_cod",
            "final_assess_remark",
            "final_assess_created_at",
            "final_assess_updated_at",
            "reviewer_final_assess_by",
            "reviewer_final_conclusive_cod",
            "reviewer_final_assess_remark",
            "reviewer_final_assess_created_at",
            "reviewer_final_assess_updated_at",
        ]
        base_headers = [
            header for header in base_headers if header not in CSV_EXPORT_OMIT_BASE_HEADERS
        ]

        # Spool records are (base cells, filtered payload, org unit id). Base
        # cells go out as built (staff identity already redacted), payload
        # cells through the formula guard. The org-unit columns are appended
        # after every existing column (base and payload): downstream consumers
        # depend on the existing column order and offsets.
        columns = [
            *((header, lambda record, header=header: record[0].get(header)) for header in base_headers),
            *(
                (key, lambda record, key=key: _serialize_csv_cell(record[1].get(key)))
                for key in payload_headers
            ),
            *(
                (header, lambda record, field=field: (org_unit_labels.get(record[2]) or {}).get(field, ""))
                for header, field in (
                    ("org_unit_code", "unit_code"),
                    ("org_unit_name", "unit_name"),
                    ("org_unit_level_path", "level_path"),
                )
            ),
            # Case numbers (docs/policy/case-numbers.md), after every existing column.
            *((header, lambda record, header=header: record[0].get(header))
              for header in CSV_EXPORT_CASE_NUMBER_HEADERS),
        ]
        _write_csv(out, columns, _read_spool(spool))


def dm_submissions_export_csv(user, **filters) -> str:
    """The submissions export as one string; see ``write_dm_submissions_export_csv``."""
    handle = io.StringIO()
    write_dm_submissions_export_csv(handle, user, **filters)
    return handle.getvalue()


#: Snapshot primary-stem columns (the stem each final buckets by,
#: digitva-443q) -> the URI column exported beside each.
COD_SNAPSHOT_ICD11_URI_COLUMNS = {
    "coder_final_icd11_stem": "coder_final_icd11_stem_uri",
    "reviewer_final_icd11_stem": "reviewer_final_icd11_stem_uri",
    "authoritative_icd11_stem": "authoritative_icd11_stem_uri",
}


def _icd11_stem_uris(values) -> dict[str, str]:
    """Release-pinned linearization URI per ICD-11 stem in ``values``; one query."""
    from app.services.icd11_mms_service import DEFAULT_ICD11_RELEASE, _versioned_icd11_uri

    codes = {extract_icd_code(value, "icd11") for value in values}
    codes.discard(None)
    if not codes:
        return {}
    found = db.session.execute(
        sa.select(MasIcd11Mms.code, MasIcd11Mms.linearization_uri).where(
            MasIcd11Mms.release == DEFAULT_ICD11_RELEASE,
            MasIcd11Mms.code.in_(codes),
            MasIcd11Mms.is_active.is_(True),
        )
    ).all()
    return {code: _versioned_icd11_uri(uri, DEFAULT_ICD11_RELEASE) or "" for code, uri in found}


def dm_coded_cod_snapshot_export_csv(
    user,
    *,
    search: str = "",
    project: str = "",
    site: str = "",
    date_from: str | None = None,
    date_to: str | None = None,
    death_from: str | None = None,
    death_to: str | None = None,
    odk_status: str = "",
    smartva: str = "",
    age_group: str = "",
    gender: str = "",
    odk_sync: str = "",
    workflow: str = "",
    visit_note: str = "",
    org_unit: str = "",
    sort_field: str = "va_submission_date",
    sort_dir: str = "desc",
) -> str:
    """Return the active COD snapshot CSV for all filtered DM submissions.
    Staff identity per row by project (``pii_scope``, digitva-ssg7.3)."""
    from app.services.submission_analytics_mv import (
        COD_SNAPSHOT_MV_NAME,
        NQA_EXPORT_DETAIL_COLUMNS,
        SOCIAL_AUTOPSY_PAYLOAD_FIELDS,
        ensure_submission_cod_snapshot_mv,
    )

    if not _submission_cod_snapshot_mv_available():
        ensure_submission_cod_snapshot_mv()

    attachment_counts, smartva_sids, smartva_failed_sids, _mv_ref, conditions = _dm_submission_query_parts(
        user,
        search=search,
        project=project,
        site=site,
        date_from=date_from,
        date_to=date_to,
        death_from=death_from,
        death_to=death_to,
        odk_status=odk_status,
        smartva=smartva,
        age_group=age_group,
        gender=gender,
        odk_sync=odk_sync,
        workflow=workflow,
        visit_note=visit_note,
        org_unit=org_unit,
    )

    snapshot_columns = [
        "va_sid",
        "unique_id",
        "survey_block",
        "project_id",
        "site_id",
        "form_id",
        "submission_at",
        "submission_date",
        "workflow_state",
        "narration_language",
        "sex",
        "age_raw",
        "age_normalized_days",
        "age_normalized_years",
        "age_source",
        "narrative_text",
        "coded_at_authoritative",
        "coder_name",
        "coder_step1_immediate_cod",
        "coder_step1_antecedent_cod",
        "coder_step1_other_conditions",
        "coder_step1_saved_at",
        "coder_final_cod_text",
        "coder_final_icd",
        "coder_final_remark",
        "coder_final_saved_at",
        "coder_final_who_bucket_section",
        "coder_final_who_bucket",
        "coder_final_who_bucket_provenance",
        "reviewer_name",
        "reviewer_final_cod_text",
        "reviewer_final_icd",
        "reviewer_final_remark",
        "reviewer_final_saved_at",
        "reviewer_final_who_bucket_section",
        "reviewer_final_who_bucket",
        "reviewer_final_who_bucket_provenance",
        "authoritative_source",
        "authoritative_cod_text",
        "authoritative_icd",
        "authoritative_saved_at",
        "authoritative_who_bucket_section",
        "authoritative_who_bucket",
        "authoritative_who_bucket_provenance",
        "smartva_result_for",
        "smartva_age",
        "smartva_gender",
        "smartva_cause1",
        "smartva_cause1_icd",
        "smartva_cause1_who_bucket_section",
        "smartva_cause1_who_bucket",
        "smartva_cause1_who_bucket_provenance",
        "smartva_cause2",
        "smartva_cause2_icd",
        "smartva_cause2_who_bucket_section",
        "smartva_cause2_who_bucket",
        "smartva_cause2_who_bucket_provenance",
        "smartva_cause3",
        "smartva_cause3_icd",
        "smartva_cause3_who_bucket_section",
        "smartva_cause3_who_bucket",
        "smartva_cause3_who_bucket_provenance",
        "nqa_name",
        *NQA_EXPORT_DETAIL_COLUMNS,
        "nqa_score",
        "nqa_rating",
        "nqa_cannot_grade",
        "nqa_saved_at",
        "social_autopsy_name",
        "social_autopsy_remark",
        "social_autopsy_option_pairs",
        "social_autopsy_saved_at",
        *SOCIAL_AUTOPSY_PAYLOAD_FIELDS,
        "active_coder_assigned_name",
        "active_reviewer_assigned_name",
        *COD_SNAPSHOT_ICD11_URI_COLUMNS,
    ]
    snapshot = sa.table(
        COD_SNAPSHOT_MV_NAME,
        *(sa.column(name) for name in snapshot_columns),
    )

    headers = [
        "va_sid",
        "unique_id",
        "survey_block",
        "project_id",
        "site_id",
        "form_id",
        "submission_at",
        "submission_date",
        "workflow_state",
        "narration_language",
        "sex",
        "age_raw",
        "age_normalized_days",
        "age_normalized_years",
        "age_source",
        "narrative_text",
        "coded_at_authoritative",
        "active_coder_assigned_name",
        "active_reviewer_assigned_name",
        "coder_name",
        "coder_step1_immediate_cod",
        "coder_step1_antecedent_cod",
        "coder_step1_other_conditions",
        "coder_step1_saved_at",
        "coder_final_cod_text",
        "coder_final_icd",
        "coder_final_remark",
        "coder_final_saved_at",
        "coder_final_who_bucket_section",
        "coder_final_who_bucket",
        "coder_final_who_bucket_provenance",
        "reviewer_name",
        "reviewer_final_cod_text",
        "reviewer_final_icd",
        "reviewer_final_remark",
        "reviewer_final_saved_at",
        "reviewer_final_who_bucket_section",
        "reviewer_final_who_bucket",
        "reviewer_final_who_bucket_provenance",
        "authoritative_source",
        "authoritative_cod_text",
        "authoritative_icd",
        "authoritative_saved_at",
        "authoritative_who_bucket_section",
        "authoritative_who_bucket",
        "authoritative_who_bucket_provenance",
        "smartva_result_for",
        "smartva_age",
        "smartva_gender",
        "smartva_cause1",
        "smartva_cause1_icd",
        "smartva_cause1_who_bucket_section",
        "smartva_cause1_who_bucket",
        "smartva_cause1_who_bucket_provenance",
        "smartva_cause2",
        "smartva_cause2_icd",
        "smartva_cause2_who_bucket_section",
        "smartva_cause2_who_bucket",
        "smartva_cause2_who_bucket_provenance",
        "smartva_cause3",
        "smartva_cause3_icd",
        "smartva_cause3_who_bucket_section",
        "smartva_cause3_who_bucket",
        "smartva_cause3_who_bucket_provenance",
        "nqa_name",
        *NQA_EXPORT_DETAIL_COLUMNS,
        "nqa_score",
        "nqa_rating",
        "nqa_cannot_grade",
        "nqa_saved_at",
        "social_autopsy_name",
        "social_autopsy_remark",
        "social_autopsy_option_pairs",
        "social_autopsy_saved_at",
        *SOCIAL_AUTOPSY_PAYLOAD_FIELDS,
    ]
    # Same identifier rule as the submissions export (policy: data-manager-workflow
    # "Identifiers each export may carry"): the payload unique_id is not exported.
    headers = [header for header in headers if header not in CSV_EXPORT_OMIT_PAYLOAD_FIELDS]

    # submission_date is the submission's day on its project clock
    # (docs/policy/kpis.md, "Days follow the project clock"), taken here
    # rather than from the snapshot MV, whose column is the UTC day.
    project_day = va_local_date(
        snapshot.c.submission_at,
        sa.func.coalesce(VaProjectMaster.timezone, project_clock.DEFAULT_PROJECT_TIMEZONE),
    ).label("submission_date")
    query = (
        sa.select(
            *(
                project_day if header == "submission_date" else getattr(snapshot.c, header)
                for header in headers
            ),
            *(getattr(snapshot.c, source) for source in COD_SNAPSHOT_ICD11_URI_COLUMNS),
            VaSubmissions.case_number,
            VaSubmissions.interview_seq,
            _case_death.phone_alias,
        )
        .select_from(VaSubmissions)
        .join(VaForms, VaForms.form_id == VaSubmissions.va_form_id)
        .outerjoin(VaProjectMaster, VaProjectMaster.project_id == VaForms.project_id)
        .join(VaSubmissionWorkflow, VaSubmissionWorkflow.va_sid == VaSubmissions.va_sid)
        .join(snapshot, snapshot.c.va_sid == VaSubmissions.va_sid)
        .outerjoin(_case_death, _case_death.unique_id == VaSubmissions.case_number)
        .outerjoin(attachment_counts, attachment_counts.c.va_sid == VaSubmissions.va_sid)
        .outerjoin(smartva_sids, smartva_sids.c.va_sid == VaSubmissions.va_sid)
        .outerjoin(smartva_failed_sids, smartva_failed_sids.c.va_sid == VaSubmissions.va_sid)
        .where(sa.and_(*conditions))
        .order_by(snapshot.c.submission_at.desc(), snapshot.c.va_sid.asc())
    )
    if _mv_ref is not None:
        query = query.outerjoin(_mv_ref, _mv_ref.c.va_sid == VaSubmissions.va_sid)

    rows = db.session.execute(query).mappings().all()
    pii = pii_scope(user)

    # Licence 1.2.2: an exported ICD-11 code travels with its linearization
    # URI, the URI of the primary stem the final buckets by (digitva-443q).
    uri_by_code = _icd11_stem_uris(
        {row.get(source) for row in rows for source in COD_SNAPSHOT_ICD11_URI_COLUMNS}
    )

    def staff_cell(header):
        # Staff names are blanked per row by project (pii_scope), not dropped.
        return lambda row: (
            _serialize_csv_cell(row.get(header)) if pii.sees(row.get("project_id")) else ""
        )

    def uri_cell(source):
        def cell(row):
            code = extract_icd_code(row.get(source), "icd11")
            return uri_by_code.get(code, "") if code else ""
        return cell

    columns = [
        (header, staff_cell(header))
        if header in COD_SNAPSHOT_STAFF_IDENTITY_HEADERS
        else (header, lambda row, header=header: _serialize_csv_cell(row.get(header)))
        for header in headers
    ]
    columns += [(target, uri_cell(source)) for source, target in COD_SNAPSHOT_ICD11_URI_COLUMNS.items()]
    # Case numbers (docs/policy/case-numbers.md), after every existing column.
    columns += [(header, lambda row, header=header: _serialize_csv_cell(row.get(header)))
                for header in CSV_EXPORT_CASE_NUMBER_HEADERS]
    handle = io.StringIO()
    _write_csv(handle, columns, rows)
    # Licence 2.6: WHO citation as a final "#" row (a CSV has no header block).
    csv.writer(handle).writerow([f"# {ICD11_CITATION}"])
    return handle.getvalue()


def write_dm_smartva_input_export_csv(
    out,
    user,
    *,
    search: str = "",
    project: str = "",
    site: str = "",
    date_from: str | None = None,
    date_to: str | None = None,
    death_from: str | None = None,
    death_to: str | None = None,
    odk_status: str = "",
    smartva: str = "",
    age_group: str = "",
    gender: str = "",
    odk_sync: str = "",
    workflow: str = "",
    visit_note: str = "",
    org_unit: str = "",
    sort_field: str = "va_submission_date",
    sort_dir: str = "desc",
    raw: bool = False,
) -> None:
    """Write the SmartVA input CSV shape for all filtered submissions to *out*.

    Streams and spools exactly as :func:`write_dm_submissions_export_csv` does.
    ``raw=True`` skips the spreadsheet formula guard (no leading apostrophe) for
    SmartVA offline processing; the file must not be opened in Excel.
    """
    from app.utils.va_smartva.va_smartva_02_prepdata import _clean_payload_for_smartva, hidden_answer_names

    attachment_counts, smartva_sids, smartva_failed_sids, _mv_ref, conditions = _dm_submission_query_parts(
        user,
        search=search,
        project=project,
        site=site,
        date_from=date_from,
        date_to=date_to,
        death_from=death_from,
        death_to=death_to,
        odk_status=odk_status,
        smartva=smartva,
        age_group=age_group,
        gender=gender,
        odk_sync=odk_sync,
        workflow=workflow,
        visit_note=visit_note,
        org_unit=org_unit,
    )
    query = (
        sa.select(
            VaSubmissions.va_sid,
            VaSubmissions.va_form_id,
            VaForms.project_id,
            VaForms.site_id,
            VaSubmissions.va_uniqueid_masked,
            VaSubmissionWorkflow.workflow_state,
            VaSubmissionPayloadVersion.payload_data,
        )
        .select_from(VaSubmissions)
        .join(VaForms, VaForms.form_id == VaSubmissions.va_form_id)
        .join(VaSubmissionWorkflow, VaSubmissionWorkflow.va_sid == VaSubmissions.va_sid)
        .join(
            VaSubmissionPayloadVersion,
            VaSubmissionPayloadVersion.payload_version_id == VaSubmissions.active_payload_version_id,
        )
        .outerjoin(smartva_sids, smartva_sids.c.va_sid == VaSubmissions.va_sid)
        .outerjoin(smartva_failed_sids, smartva_failed_sids.c.va_sid == VaSubmissions.va_sid)
        .where(sa.and_(*conditions))
    )
    if _mv_ref is not None:
        query = query.outerjoin(_mv_ref, _mv_ref.c.va_sid == VaSubmissions.va_sid)
    preferred_front = [
        "project_id",
        "site_id",
        "va_form_id",
        "va_uniqueid_masked",
        "workflow_state",
    ]
    pii_payload_status_by_form: dict = {}
    payload_headers: list = []
    seen_headers: set = set(preferred_front) | {"sid"}
    with _export_spool() as spool:
        result = _stream_export_rows(query)
        try:
            for row in result:
                _pii_status_for_form(
                    row.get("va_form_id"),
                    pii_payload_status_by_form,
                    withhold_unconfirmed=False,
                )
                filtered_payload = _filter_export_payload(
                    row.get("payload_data") or {},
                    form_id=row.get("va_form_id"),
                    pii_status_by_form=pii_payload_status_by_form,
                    # Processing feed, not a viewer surface: strip the flagged fields
                    # but never withhold the whole payload. See the docstring.
                    withhold_unconfirmed=False,
                )
                # Relevance is judged on the full payload: one can read a field the filter dropped.
                prepared = _clean_payload_for_smartva(
                    filtered_payload, va_sid=row["va_sid"],
                    hidden=hidden_answer_names(row.get("payload_data") or {}, va_sid=row["va_sid"]),
                )
                prepared.update(
                    {
                        "project_id": row.get("project_id"),
                        "site_id": row.get("site_id"),
                        "va_form_id": row.get("va_form_id"),
                        "va_uniqueid_masked": row.get("va_uniqueid_masked"),
                        "workflow_state": row.get("workflow_state"),
                    }
                )
                for key in prepared:
                    if key not in seen_headers:
                        seen_headers.add(key)
                        payload_headers.append(key)
                pickle.dump(prepared, spool, protocol=pickle.HIGHEST_PROTOCOL)
        finally:
            result.close()

        # Sorted like the submissions export: row order must not decide the header (digitva-783d).
        headers = preferred_front + sorted(payload_headers) + ["sid"]
        cell = _raw_csv_cell if raw else _serialize_csv_cell
        _write_csv(out, _mapping_columns(headers, cell), _read_spool(spool))


def dm_smartva_input_export_csv(user, **filters) -> str:
    """The SmartVA input export as one string; see ``write_dm_smartva_input_export_csv``."""
    handle = io.StringIO()
    write_dm_smartva_input_export_csv(handle, user, **filters)
    return handle.getvalue()


def dm_smartva_results_export_csv(
    user,
    *,
    search: str = "",
    project: str = "",
    site: str = "",
    date_from: str | None = None,
    date_to: str | None = None,
    death_from: str | None = None,
    death_to: str | None = None,
    odk_status: str = "",
    smartva: str = "",
    age_group: str = "",
    gender: str = "",
    odk_sync: str = "",
    workflow: str = "",
    visit_note: str = "",
    org_unit: str = "",
    sort_field: str = "va_submission_date",
    sort_dir: str = "desc",
) -> str:
    """Return active SmartVA summary results for all filtered submissions."""
    attachment_counts, smartva_sids, smartva_failed_sids, _mv_ref, conditions = _dm_submission_query_parts(
        user,
        search=search,
        project=project,
        site=site,
        date_from=date_from,
        date_to=date_to,
        death_from=death_from,
        death_to=death_to,
        odk_status=odk_status,
        smartva=smartva,
        age_group=age_group,
        gender=gender,
        odk_sync=odk_sync,
        workflow=workflow,
        visit_note=visit_note,
        org_unit=org_unit,
    )
    query = (
        sa.select(
            VaSubmissions.va_sid,
            VaForms.project_id,
            VaForms.site_id,
            VaSubmissions.va_form_id,
            VaSubmissions.va_uniqueid_masked,
            VaSubmissionWorkflow.workflow_state,
            VaSmartvaResults.va_smartva_resultfor,
            VaSmartvaResults.va_smartva_age,
            VaSmartvaResults.va_smartva_gender,
            VaSmartvaResults.va_smartva_cause1,
            VaSmartvaResults.va_smartva_likelihood1,
            VaSmartvaResults.va_smartva_keysymptom1,
            VaSmartvaResults.va_smartva_cause1icd,
            VaSmartvaResults.va_smartva_cause2,
            VaSmartvaResults.va_smartva_likelihood2,
            VaSmartvaResults.va_smartva_keysymptom2,
            VaSmartvaResults.va_smartva_cause2icd,
            VaSmartvaResults.va_smartva_cause3,
            VaSmartvaResults.va_smartva_likelihood3,
            VaSmartvaResults.va_smartva_keysymptom3,
            VaSmartvaResults.va_smartva_cause3icd,
            VaSmartvaResults.va_smartva_allsymptoms,
            VaSmartvaResults.va_smartva_outcome,
            VaSmartvaResults.va_smartva_failure_stage,
            VaSmartvaResults.va_smartva_failure_detail,
            VaSmartvaResults.va_smartva_addedat,
            VaSmartvaResults.va_smartva_updatedat,
            VaSubmissions.case_number,
            VaSubmissions.interview_seq,
            _case_death.phone_alias,
        )
        .select_from(VaSubmissions)
        .join(VaForms, VaForms.form_id == VaSubmissions.va_form_id)
        .join(VaSubmissionWorkflow, VaSubmissionWorkflow.va_sid == VaSubmissions.va_sid)
        .join(
            VaSmartvaResults,
            sa.and_(
                VaSmartvaResults.va_sid == VaSubmissions.va_sid,
                VaSmartvaResults.va_smartva_status == VaStatuses.active,
            ),
        )
        .outerjoin(smartva_sids, smartva_sids.c.va_sid == VaSubmissions.va_sid)
        .outerjoin(smartva_failed_sids, smartva_failed_sids.c.va_sid == VaSubmissions.va_sid)
        .outerjoin(_case_death, _case_death.unique_id == VaSubmissions.case_number)
        .where(sa.and_(*conditions))
    )
    if _mv_ref is not None:
        query = query.outerjoin(_mv_ref, _mv_ref.c.va_sid == VaSubmissions.va_sid)
    rows = db.session.execute(query).mappings().all()

    headers = [
        "va_sid",
        "project_id",
        "site_id",
        "va_form_id",
        "va_uniqueid_masked",
        "workflow_state",
        "va_smartva_resultfor",
        "va_smartva_age",
        "va_smartva_gender",
        "va_smartva_cause1",
        "va_smartva_likelihood1",
        "va_smartva_keysymptom1",
        "va_smartva_cause1icd",
        "va_smartva_cause2",
        "va_smartva_likelihood2",
        "va_smartva_keysymptom2",
        "va_smartva_cause2icd",
        "va_smartva_cause3",
        "va_smartva_likelihood3",
        "va_smartva_keysymptom3",
        "va_smartva_cause3icd",
        "va_smartva_allsymptoms",
        "va_smartva_outcome",
        "va_smartva_failure_stage",
        "va_smartva_failure_detail",
        "va_smartva_addedat",
        "va_smartva_updatedat",
        *CSV_EXPORT_CASE_NUMBER_HEADERS,
    ]
    handle = io.StringIO()
    _write_csv(handle, _mapping_columns(headers, _serialize_csv_cell), rows)
    return handle.getvalue()


def dm_smartva_likelihoods_export_csv(
    user,
    *,
    search: str = "",
    project: str = "",
    site: str = "",
    date_from: str | None = None,
    date_to: str | None = None,
    death_from: str | None = None,
    death_to: str | None = None,
    odk_status: str = "",
    smartva: str = "",
    age_group: str = "",
    gender: str = "",
    odk_sync: str = "",
    workflow: str = "",
    visit_note: str = "",
    org_unit: str = "",
    sort_field: str = "va_submission_date",
    sort_dir: str = "desc",
) -> str:
    """Return raw SmartVA likelihood rows for all filtered submissions."""
    attachment_counts, smartva_sids, smartva_failed_sids, _mv_ref, conditions = _dm_submission_query_parts(
        user,
        search=search,
        project=project,
        site=site,
        date_from=date_from,
        date_to=date_to,
        death_from=death_from,
        death_to=death_to,
        odk_status=odk_status,
        smartva=smartva,
        age_group=age_group,
        gender=gender,
        odk_sync=odk_sync,
        workflow=workflow,
        visit_note=visit_note,
        org_unit=org_unit,
    )
    query = (
        sa.select(
            VaSubmissions.va_sid,
            VaForms.project_id,
            VaForms.site_id,
            VaSubmissions.va_form_id,
            VaSubmissions.va_uniqueid_masked,
            VaSubmissionWorkflow.workflow_state,
            VaSmartvaRunOutput.output_source_name,
            VaSmartvaRunOutput.output_resultfor,
            VaSmartvaRunOutput.output_row_index,
            VaSmartvaRunOutput.output_payload,
            VaSubmissions.case_number,
            VaSubmissions.interview_seq,
            _case_death.phone_alias,
        )
        .select_from(VaSubmissions)
        .join(VaForms, VaForms.form_id == VaSubmissions.va_form_id)
        .join(VaSubmissionWorkflow, VaSubmissionWorkflow.va_sid == VaSubmissions.va_sid)
        .join(
            VaSmartvaResults,
            sa.and_(
                VaSmartvaResults.va_sid == VaSubmissions.va_sid,
                VaSmartvaResults.va_smartva_status == VaStatuses.active,
            ),
        )
        .join(
            VaSmartvaRunOutput,
            sa.and_(
                VaSmartvaRunOutput.va_smartva_run_id == VaSmartvaResults.smartva_run_id,
                VaSmartvaRunOutput.output_sid == VaSubmissions.va_sid,
                VaSmartvaRunOutput.output_kind == "likelihood_row",
            ),
        )
        .outerjoin(smartva_sids, smartva_sids.c.va_sid == VaSubmissions.va_sid)
        .outerjoin(smartva_failed_sids, smartva_failed_sids.c.va_sid == VaSubmissions.va_sid)
        .outerjoin(_case_death, _case_death.unique_id == VaSubmissions.case_number)
        .where(sa.and_(*conditions))
    )
    if _mv_ref is not None:
        query = query.outerjoin(_mv_ref, _mv_ref.c.va_sid == VaSubmissions.va_sid)
    rows = db.session.execute(query).mappings().all()

    payload_headers = sorted({
        key
        for row in rows
        for key in (row.get("output_payload") or {}).keys()
        if key != "sid"
    })
    # Base cells go out raw; payload cells through the formula guard.
    columns = _mapping_columns([
        "va_sid",
        "project_id",
        "site_id",
        "va_form_id",
        "va_uniqueid_masked",
        "workflow_state",
        "output_source_name",
        "output_resultfor",
        "output_row_index",
    ]) + [
        (key, lambda row, key=key: _serialize_csv_cell((row.get("output_payload") or {}).get(key)))
        for key in payload_headers
    ] + _mapping_columns(list(CSV_EXPORT_CASE_NUMBER_HEADERS))
    handle = io.StringIO()
    _write_csv(handle, columns, rows)
    return handle.getvalue()


def dm_kpi(user, project_ids, project_site_pairs) -> dict:
    """Return KPI counts for the data manager dashboard."""
    from app.services.submission_analytics_mv import get_dm_kpi_from_mv
    return get_dm_kpi_from_mv(
        project_ids=project_ids,
        project_site_pairs=project_site_pairs,
    )


def dm_coder_daily_statistics(
    user,
    *,
    search: str = "",
    project: str = "",
    site: str = "",
    date_from: str | None = None,
    date_to: str | None = None,
    death_from: str | None = None,
    death_to: str | None = None,
    odk_status: str = "",
    smartva: str = "",
    age_group: str = "",
    gender: str = "",
    odk_sync: str = "",
    workflow: str = "",
    visit_note: str = "",
    org_unit: str = "",
    days: int = 7,
) -> dict:
    """Return coder-by-day first-pass finalization counts for filtered DM scope.

    Each finalization falls on its project's day (docs/policy/kpis.md, "Days
    follow the project clock"), and the window is each project's last *days*
    days; the columns end on the latest project today in the DM's scope. The
    viewer's timezone plays no part. ``timezone`` names the one zone of the
    scope's projects, or "project time zones" when they differ.

    Every row of this panel IS staff identity — a named coder and their
    per-day throughput — so a viewer who must not see staff identity gets no
    rows rather than pseudonymized ones. Blanking the name would leave
    ``coder_id`` as a stable per-person key across days and across exports,
    which is the same disclosure by another route. See
    docs/policy/access-control-model.md, "collaborator". PII is per project
    (digitva-ssg7.3): only submissions of projects where the viewer sees staff
    identity are counted; with none, no rows.
    """
    pii = pii_scope(user)
    days = max(1, min(int(days or 7), 14))
    grants = dm_grant_scope(user)
    scope_projects = (
        set(grants.project_ids) | {p for p, _ in grants.pairs} | set(grants.unit_project_ids)
    )
    zones = sorted(set(db.session.scalars(
        sa.select(VaProjectMaster.timezone).where(VaProjectMaster.project_id.in_(scope_projects))
    ))) or [project_clock.DEFAULT_PROJECT_TIMEZONE]
    zone_label = zones[0] if len(zones) == 1 else "project time zones"
    now = project_clock._now()
    today_local = max(project_clock.project_day(tz, now).today for tz in zones)
    date_window = [today_local - timedelta(days=offset) for offset in range(days)]
    date_window.reverse()
    window_start = date_window[0]

    if not pii.any:
        return {
            "dates": [
                {
                    "iso": day.isoformat(),
                    "label": day.strftime("%d %b"),
                    "is_today": day == today_local,
                }
                for day in date_window
            ],
            "rows": [],
            "timezone": zone_label,
            "window_days": days,
            "staff_identity_redacted": True,
        }

    attachment_counts, smartva_sids, smartva_failed_sids, mv_ref, conditions = (
        _dm_submission_query_parts(
            user,
            search=search,
            project=project,
            site=site,
            date_from=date_from,
            date_to=date_to,
            death_from=death_from,
            death_to=death_to,
            odk_status=odk_status,
            smartva=smartva,
            age_group=age_group,
            gender=gender,
            odk_sync=odk_sync,
            workflow=workflow,
            visit_note=visit_note,
            org_unit=org_unit,
        )
    )

    filtered_submissions_sq = (
        sa.select(VaSubmissions.va_sid.label("va_sid"), VaForms.project_id.label("project_id"))
        .select_from(VaSubmissions)
        .join(VaForms, VaForms.form_id == VaSubmissions.va_form_id)
        .outerjoin(
            VaSubmissionWorkflow,
            VaSubmissionWorkflow.va_sid == VaSubmissions.va_sid,
        )
        .outerjoin(
            attachment_counts,
            attachment_counts.c.va_sid == VaSubmissions.va_sid,
        )
        .outerjoin(
            smartva_sids,
            smartva_sids.c.va_sid == VaSubmissions.va_sid,
        )
        .outerjoin(
            smartva_failed_sids,
            smartva_failed_sids.c.va_sid == VaSubmissions.va_sid,
        )
    )
    if mv_ref is not None:
        filtered_submissions_sq = filtered_submissions_sq.outerjoin(
            mv_ref,
            mv_ref.c.va_sid == VaSubmissions.va_sid,
        )
    filtered_submissions_sq = filtered_submissions_sq.where(
        sa.and_(*conditions, pii.condition(VaForms.project_id))
    ).subquery()

    # The event's day and "today" on its project's clock. The raw floor keeps
    # the event_created_at index usable; the date test is exact per project.
    zone = sa.func.coalesce(VaProjectMaster.timezone, project_clock.DEFAULT_PROJECT_TIMEZONE)
    local_event_day = sa.cast(
        sa.func.timezone(zone, VaSubmissionWorkflowEvent.event_created_at), sa.Date
    )
    project_today = sa.cast(
        sa.func.timezone(zone, sa.cast(sa.literal(now), sa.DateTime(timezone=True))), sa.Date
    )

    event_base = (
        sa.select(
            VaSubmissionWorkflowEvent.actor_user_id.label("coder_id"),
            VaUsers.name.label("coder_name"),
            local_event_day.label("event_day"),
            sa.func.count().label("count"),
        )
        .select_from(VaSubmissionWorkflowEvent)
        .join(
            filtered_submissions_sq,
            filtered_submissions_sq.c.va_sid == VaSubmissionWorkflowEvent.va_sid,
        )
        .outerjoin(
            VaProjectMaster, VaProjectMaster.project_id == filtered_submissions_sq.c.project_id
        )
        .join(VaUsers, VaUsers.user_id == VaSubmissionWorkflowEvent.actor_user_id)
        .where(
            VaSubmissionWorkflowEvent.transition_id == "coder_finalized",
            VaSubmissionWorkflowEvent.actor_user_id.is_not(None),
        )
    )

    window_rows = db.session.execute(
        event_base.where(
            VaSubmissionWorkflowEvent.event_created_at >= now - timedelta(days=days + 1),
            local_event_day > project_today - days,
            # A project a day behind would reach one day before the columns.
            local_event_day >= window_start,
        ).group_by(
            VaSubmissionWorkflowEvent.actor_user_id,
            VaUsers.name,
            local_event_day,
        )
    ).mappings().all()

    cumulative_rows = db.session.execute(
        sa.select(
            VaSubmissionWorkflowEvent.actor_user_id.label("coder_id"),
            VaUsers.name.label("coder_name"),
            sa.func.count().label("count"),
        )
        .select_from(VaSubmissionWorkflowEvent)
        .join(
            filtered_submissions_sq,
            filtered_submissions_sq.c.va_sid == VaSubmissionWorkflowEvent.va_sid,
        )
        .join(VaUsers, VaUsers.user_id == VaSubmissionWorkflowEvent.actor_user_id)
        .where(
            VaSubmissionWorkflowEvent.transition_id == "coder_finalized",
            VaSubmissionWorkflowEvent.actor_user_id.is_not(None),
        )
        .group_by(VaSubmissionWorkflowEvent.actor_user_id, VaUsers.name)
    ).mappings().all()

    rows_by_coder: dict[str, dict] = {}

    def _get_row(coder_id, coder_name):
        key = str(coder_id)
        row = rows_by_coder.get(key)
        if row is None:
            row = {
                "coder_id": key,
                "coder_name": coder_name or "Unknown",
                "daily": {day.isoformat(): 0 for day in date_window},
                "window_total": 0,
                "cumulative_total": 0,
            }
            rows_by_coder[key] = row
        return row

    for record in cumulative_rows:
        row = _get_row(record["coder_id"], record["coder_name"])
        row["cumulative_total"] = int(record["count"] or 0)

    for record in window_rows:
        row = _get_row(record["coder_id"], record["coder_name"])
        day_key = record["event_day"].isoformat()
        count = int(record["count"] or 0)
        row["daily"][day_key] = count
        row["window_total"] += count

    rows = sorted(
        rows_by_coder.values(),
        key=lambda item: (
            -int(item["window_total"]),
            -int(item["daily"].get(today_local.isoformat(), 0)),
            -int(item["cumulative_total"]),
            item["coder_name"].lower(),
        ),
    )

    return {
        "dates": [
            {
                "iso": day.isoformat(),
                "label": day.strftime("%d %b"),
                "is_today": day == today_local,
            }
            for day in date_window
        ],
        "rows": rows,
        "timezone": zone_label,
        "window_days": days,
        "staff_identity_redacted": False,
    }


def dm_filter_options(user) -> dict:
    """Return distinct filter values available to the data manager.

    Projects and sites come from the forms the user may see
    (``_dm_visible_forms_condition``): a project or pair grant's forms, and
    for a unit grant only the forms holding a submission routed into its
    subtree, so the rest of the project's site roster is not disclosed.
    Genders come from the submissions the user may list.
    """
    visible = _dm_visible_forms_condition(user)
    org_units, truncated = dm_org_unit_options(user)
    projects = db.session.scalars(
        sa.select(VaForms.project_id).where(visible).distinct().order_by(VaForms.project_id)
    ).all()
    sites = db.session.execute(
        sa.select(VaForms.project_id, VaForms.site_id)
        .where(visible)
        .distinct()
        .order_by(VaForms.project_id, VaForms.site_id)
    ).mappings().all()
    # Lower-cased so "Male" and "male" rows are one choice; the gender filter compares lower() too.
    gender_key = sa.func.lower(VaSubmissions.va_deceased_gender)
    genders = db.session.scalars(
        sa.select(gender_key)
        .where(
            _list_scope(user),
            VaSubmissions.va_deceased_gender.is_not(None),
        )
        .distinct()
        .order_by(gender_key)
    ).all()
    return {
        "projects": list(projects),
        "sites": [{"project_id": r["project_id"], "site_id": r["site_id"]} for r in sites],
        "genders": list(genders),
        "org_units": org_units,
        "org_units_truncated": truncated,
    }


_ORG_UNIT_OPTIONS_LIMIT = 2000


def dm_org_unit_options(user) -> tuple[list[dict], bool]:
    """Org units the ``org_unit`` filter may offer *user*, in tree order.

    A unit is offered when it holds, or has below it, a submission the user
    may list, and the user's grants reach the unit itself: its project is
    granted whole (project grant, or a pair grant in it) or it lies in their
    unit-grant subtree. So an ancestor above a unit grant, or a branch with
    no visible case, is never named. One query; the DISTINCT paths of the
    listable submissions are matched to units through the GiST index on
    ``mas_org_unit.path``. Capped at ``_ORG_UNIT_OPTIONS_LIMIT`` rows; returns
    ``(options, truncated)``, ``truncated`` true when the cap cut the list.
    """
    scope = dm_grant_scope(user, viewers=True)
    reach = []
    granted_projects = set(scope.project_ids) | {project for project, _ in scope.pairs}
    if granted_projects:
        reach.append(MasOrgUnit.project_id.in_(sorted(granted_projects)))
    subtree = scope.unit_subtree()
    if subtree is not None:
        reach.append(MasOrgUnit.org_unit_id.in_(subtree))
    if not reach:
        return [], False

    used = sa.orm.aliased(MasOrgUnit)
    used_paths = (
        sa.select(used.path)
        .select_from(VaSubmissions)
        .join(VaForms, VaSubmissions.va_form_id == VaForms.form_id)
        .join(used, used.org_unit_id == VaSubmissions.org_unit_id)
        .where(_list_scope(user), not_confirmed_duplicate_condition(VaSubmissions.va_sid))
        .distinct()
        .subquery()
    )
    rows = db.session.execute(
        sa.select(
            MasOrgUnit.org_unit_id, MasOrgUnit.project_id, MasOrgUnit.unit_code, MasOrgUnit.unit_name
        )
        .where(
            MasOrgUnit.is_active.is_(True),
            sa.or_(*reach),
            sa.exists().where(used_paths.c.path.op("<@")(MasOrgUnit.path)),
        )
        .order_by(MasOrgUnit.project_id, MasOrgUnit.path)
        .limit(_ORG_UNIT_OPTIONS_LIMIT + 1)
    ).all()
    truncated = len(rows) > _ORG_UNIT_OPTIONS_LIMIT
    return [
        {
            "org_unit_id": str(r.org_unit_id),
            "project_id": r.project_id,
            "label": f"{r.project_id} · {r.unit_name} ({r.unit_code})",
        }
        for r in rows[:_ORG_UNIT_OPTIONS_LIMIT]
    ], truncated


# ---------------------------------------------------------------------------
# Audit
# ---------------------------------------------------------------------------

def audit_dm_submission_action(
    va_sid: str,
    action: str,
    *,
    operation: str = "r",
) -> None:
    db.session.add(
        VaSubmissionsAuditlog(
            va_sid=va_sid,
            va_audit_byrole="admin" if current_user.is_admin() else "data_manager",
            va_audit_by=current_user.user_id,
            va_audit_operation=operation,
            va_audit_action=action,
            va_audit_entityid=uuid.uuid4(),
        )
    )
    db.session.commit()


# ---------------------------------------------------------------------------
# Revoked submission resolution
# ---------------------------------------------------------------------------

class SubmissionNotFound(ValueError):
    """The submission does not exist.

    A ValueError so every caller that catches ValueError still does; the
    data-management API answers it 404 where it used to compare the message.
    """


class NotPermitted(PermissionError):
    """The submission is outside the user's data-management scope (403)."""


def _dm_submission_scope_check(user, va_sid: str):
    """Return (submission, form_row) for a submission *user* may triage.

    ``authz.require(TRIAGE)`` (admin bypasses); raises SubmissionNotFound
    (a ValueError) when the submission does not exist and NotPermitted (a
    PermissionError) when it is out of scope, the contract the routes
    translate to 404 and 403.
    """
    try:
        require(user, Action.TRIAGE, va_sid)
    except AuthzError as exc:
        if exc.status_code == 404:
            raise SubmissionNotFound("Submission not found.") from exc
        raise NotPermitted("You do not have access to this submission.") from exc
    submission = db.session.get(VaSubmissions, va_sid)
    form_row = db.session.execute(
        sa.select(VaForms.project_id, VaForms.site_id).where(
            VaForms.form_id == submission.va_form_id
        )
    ).first()
    return submission, form_row


def _normalize_upstream_compare_dt(value):
    if value is None:
        return None
    if getattr(value, "tzinfo", None) is not None:
        return value.astimezone(value.tzinfo).replace(tzinfo=None)
    return value


def _require_fresh_reviewable_upstream_payload(
    submission: VaSubmissions,
    pending_change,
    pending_payload_version,
) -> None:
    """Ensure DM review actions operate on the latest pending payload snapshot."""
    pending_source = _normalize_upstream_compare_dt(
        pending_payload_version.source_updated_at
    )
    detected_updated = _normalize_upstream_compare_dt(
        pending_change.detected_odk_updatedat
    )
    submission_updated = _normalize_upstream_compare_dt(submission.va_odk_updatedat)

    if pending_source is None:
        raise ValueError(
            "Pending upstream payload has no source update timestamp. "
            "Refresh the submission from ODK and review again."
        )

    if detected_updated is not None and pending_source != detected_updated:
        raise ValueError(
            "Pending upstream payload is stale relative to the detected ODK update. "
            "Refresh the submission from ODK and review again."
        )

    if submission_updated is not None and submission_updated > pending_source:
        raise ValueError(
            "Pending upstream payload is stale relative to the current stored ODK update. "
            "Refresh the submission from ODK and review again."
        )


def _upstream_resolution_actor(user):
    """Return the canonical workflow actor for upstream-change resolution."""
    return admin_actor(user.user_id) if user.is_admin() else data_manager_actor(user.user_id)


def _data_manager_workflow_actor(user):
    """Return canonical workflow actor for DM/admin workflow actions."""
    return admin_actor(user.user_id) if user.is_admin() else data_manager_actor(user.user_id)


def _flatten_form_field_labels(form_type_code: str) -> dict[str, dict[str, str | None]]:
    """Return field metadata keyed by field id for a form type."""
    from app.services.field_mapping_service import get_mapping_service

    field_metadata: dict[str, dict[str, str | None]] = {}
    mapping_service = get_mapping_service()

    for category_code, subcategories in mapping_service.get_fieldsitepi(form_type_code).items():
        for subcategory_code, fields in subcategories.items():
            for field_id, short_label in fields.items():
                field_metadata[field_id] = {
                    "field_label": short_label or field_id,
                    "category_code": category_code,
                    "subcategory_code": subcategory_code,
                }
    return field_metadata


def _format_upstream_change_value(
    field_id: str,
    value,
    choice_map: dict[str, dict[str, str]],
) -> str:
    """Return a user-facing display string for a changed field value."""
    if value is None:
        return "—"

    field_choices = choice_map.get(field_id, {})

    if isinstance(value, list):
        if not value:
            return "[]"
        return ", ".join(
            _format_upstream_change_value(field_id, item, choice_map) for item in value
        )

    if isinstance(value, dict):
        return json.dumps(value, sort_keys=True, ensure_ascii=True)

    text_value = str(value)
    if text_value == "":
        return '""'

    return field_choices.get(text_value, text_value)


def _build_changed_field_row(
    field_id: str,
    previous_value,
    current_value,
    field_metadata: dict[str, dict[str, str | None]],
    choice_map: dict[str, dict[str, str]],
) -> dict:
    metadata = field_metadata.get(field_id, {})
    return {
        "field_id": field_id,
        "field_label": metadata.get("field_label") or field_id,
        "category_code": metadata.get("category_code"),
        "subcategory_code": metadata.get("subcategory_code"),
        "previous_value": previous_value,
        "current_value": current_value,
        "previous_value_display": _format_upstream_change_value(
            field_id,
            previous_value,
            choice_map,
        ),
        "current_value_display": _format_upstream_change_value(
            field_id,
            current_value,
            choice_map,
        ),
    }


def _sort_changed_fields(changed_fields: list[dict]) -> list[dict]:
    changed_fields.sort(
        key=lambda row: (
            row.get("category_code") or "zzz",
            row.get("subcategory_code") or "zzz",
            row.get("field_label") or row["field_id"],
            row["field_id"],
        )
    )
    return changed_fields


def _build_upstream_changed_fields(
    form_type_code: str,
    previous_payload: dict | None,
    incoming_payload: dict | None,
) -> tuple[list[dict], list[dict], list[dict]]:
    """Build structured substantive, formatting-only, and non-substantive diffs."""
    from app.services.field_mapping_service import get_mapping_service

    previous_payload = previous_payload or {}
    incoming_payload = incoming_payload or {}
    normalized_previous = normalize_payload_for_fingerprint(previous_payload or {})
    normalized_incoming = normalize_payload_for_fingerprint(incoming_payload or {})
    field_metadata = _flatten_form_field_labels(form_type_code)
    choice_map = get_mapping_service().get_choices(form_type_code)

    changed_fields: list[dict] = []
    formatting_only_changed_fields: list[dict] = []
    non_substantive_changed_fields: list[dict] = []
    raw_field_ids = sorted(set(previous_payload) | set(incoming_payload))
    previous_key = previous_payload.get("KEY")
    incoming_key = incoming_payload.get("KEY")

    for field_id in raw_field_ids:
        if field_id in UPSTREAM_REVIEW_HIDDEN_FIELDS:
            continue
        previous_raw = previous_payload.get(field_id)
        current_raw = incoming_payload.get(field_id)
        if previous_raw == current_raw:
            continue

        if (
            field_id == "instanceID"
            and previous_key
            and incoming_key
            and previous_key == incoming_key
            and current_raw == incoming_key
            and previous_raw != previous_key
        ):
            continue

        if field_id in NON_SUBSTANTIVE_REVIEW_FIELDS:
            non_substantive_changed_fields.append(
                _build_changed_field_row(
                    field_id,
                    previous_raw,
                    current_raw,
                    field_metadata,
                    choice_map,
                )
            )
            continue

        previous_value = normalized_previous.get(field_id)
        current_value = normalized_incoming.get(field_id)
        if previous_value != current_value:
            if (
                _is_formatting_only_numeric_difference(previous_value, current_value)
                or _is_display_equivalent_choice_difference(
                    field_id,
                    previous_raw,
                    current_raw,
                    choice_map,
                )
            ):
                formatting_only_changed_fields.append(
                    _build_changed_field_row(
                        field_id,
                        previous_raw,
                        current_raw,
                        field_metadata,
                        choice_map,
                    )
                )
                continue
            changed_fields.append(
                _build_changed_field_row(
                    field_id,
                    previous_value,
                    current_value,
                    field_metadata,
                    choice_map,
                )
            )
            continue

        formatting_only_changed_fields.append(
            _build_changed_field_row(
                field_id,
                previous_raw,
                current_raw,
                field_metadata,
                choice_map,
            )
        )

    return (
        _sort_changed_fields(changed_fields),
        _sort_changed_fields(formatting_only_changed_fields),
        _sort_changed_fields(non_substantive_changed_fields),
    )


def dm_upstream_change_details(user, va_sid: str) -> dict:
    """Return structured upstream-change details for a DM/admin-visible submission."""
    from app.utils import va_get_form_type_code_for_form

    submission, _form_row = _dm_submission_scope_check(user, va_sid)
    pending_change = get_latest_pending_upstream_change(va_sid)
    if pending_change is None:
        raise ValueError("Submission has no pending upstream change record.")

    form_type_code = va_get_form_type_code_for_form(submission.va_form_id)
    # Both copies through payload_copy: with the split live a row opened
    # before the flip still holds a plaintext previous copy beside a stripped
    # incoming one, which would list each sealed value as "changed to empty".
    # Stripped, a sealed change shows only as the digest row below.
    (
        changed_fields,
        formatting_only_changed_fields,
        non_substantive_changed_fields,
    ) = _build_upstream_changed_fields(
        form_type_code,
        payload_copy(va_sid, pending_change.previous_va_data),
        payload_copy(va_sid, pending_change.incoming_va_data),
    )
    pii_changed = _upstream_pii_changed(pending_change)
    if pii_changed:
        changed_fields.insert(0, dict(SEALED_PII_CHANGE_ROW))

    return {
        "va_sid": submission.va_sid,
        "form_type_code": form_type_code,
        "workflow_state_before": pending_change.workflow_state_before,
        "detected_odk_updatedat": (
            pending_change.detected_odk_updatedat.isoformat()
            if pending_change.detected_odk_updatedat
            else None
        ),
        "created_at": pending_change.created_at.isoformat(),
        "changed_field_count": len(changed_fields),
        "has_substantive_changes": bool(changed_fields),
        "changed_fields": changed_fields,
        "formatting_only_change_count": len(formatting_only_changed_fields),
        "formatting_only_changed_fields": formatting_only_changed_fields,
        "non_substantive_change_count": len(non_substantive_changed_fields),
        "non_substantive_changed_fields": non_substantive_changed_fields,
        "pii_changed": pii_changed,
    }


# The one row a sealed change shows (PII slice 1b): the copies hold no sealed
# field, and one keyed digest per version names no field, so the review says
# "personal data changed" and never which field or which value.
SEALED_PII_CHANGE_ROW = {
    "field_id": "sealed_personal_data",
    "field_label": "Personal data (sealed; values not shown)",
    "category_code": None,
    "subcategory_code": None,
    "previous_value": None,
    "current_value": None,
    "previous_value_display": "",
    "current_value_display": "changed",
}


def _upstream_pii_changed(pending_change) -> bool:
    """Whether the sealed fields differ between the change's previous and
    incoming versions, by their keyed digests only (no decrypt). False with
    ``PAYLOAD_PII_SPLIT_ENABLED`` off: the copies still carry the fields, and
    the field diff shows them as before."""
    from app.services.payload_pii_accessor import split_enabled

    if not split_enabled():
        return False
    previous = get_payload_version(pending_change.previous_payload_version_id)
    incoming = get_payload_version(pending_change.incoming_payload_version_id)
    if previous is None or incoming is None:
        return False
    return version_pii_digest(previous) != version_pii_digest(incoming)


def dm_screening_pass(user, va_sid: str) -> None:
    """Move a screening-pending submission into SmartVA processing."""
    from app.services.workflow.definition import WORKFLOW_SCREENING_PENDING
    from app.services.workflow.state_store import get_submission_workflow_state
    from app.services.workflow.transitions import mark_screening_passed

    _dm_submission_scope_check(user, va_sid)
    current_state = get_submission_workflow_state(va_sid)
    if current_state != WORKFLOW_SCREENING_PENDING:
        raise ValueError(
            f"Submission is in state '{current_state}', not screening_pending."
        )
    actor = _data_manager_workflow_actor(user)
    mark_screening_passed(
        va_sid,
        reason="data_manager_screening_passed",
        actor=actor,
    )


def dm_screening_reject(user, va_sid: str) -> None:
    """Reject a screening-pending submission before SmartVA/coding."""
    from app.services.workflow.definition import WORKFLOW_SCREENING_PENDING
    from app.services.workflow.state_store import get_submission_workflow_state
    from app.services.workflow.transitions import mark_screening_rejected

    _dm_submission_scope_check(user, va_sid)
    current_state = get_submission_workflow_state(va_sid)
    if current_state != WORKFLOW_SCREENING_PENDING:
        raise ValueError(
            f"Submission is in state '{current_state}', not screening_pending."
        )
    actor = _data_manager_workflow_actor(user)
    mark_screening_rejected(
        va_sid,
        reason="data_manager_screening_rejected",
        actor=actor,
    )


def dm_accept_upstream_change(user, va_sid: str) -> None:
    """Accept an upstream ODK data change for a revoked submission.

    Destroys finalized coding artifacts and returns the submission to
    smartva_pending so the new payload undergoes SmartVA before coding.

    Raises ValueError / PermissionError on invalid input or access denial.
    Does NOT commit — caller is responsible.
    """
    from app.services.workflow.definition import WORKFLOW_FINALIZED_UPSTREAM_CHANGED
    from app.services.workflow.transitions import accept_upstream_change

    _dm_submission_scope_check(user, va_sid)

    workflow_record = get_submission_workflow_record(va_sid, for_update=True)
    current_state = workflow_record.workflow_state if workflow_record else None
    if current_state != WORKFLOW_FINALIZED_UPSTREAM_CHANGED:
        raise ValueError(
            f"Submission is in state '{current_state}', not finalized_upstream_changed."
        )

    pending_change = get_latest_pending_upstream_change(va_sid)
    if pending_change is None or pending_change.incoming_payload_version_id is None:
        raise ValueError("Submission has no pending upstream payload version.")

    submission = db.session.scalar(
        sa.select(VaSubmissions).where(VaSubmissions.va_sid == va_sid).with_for_update()
    )
    if submission is None:
        raise ValueError("Submission not found.")

    pending_payload_version = get_payload_version(
        pending_change.incoming_payload_version_id
    )
    if pending_payload_version is None:
        raise ValueError("Pending upstream payload version not found.")
    _require_fresh_reviewable_upstream_payload(
        submission,
        pending_change,
        pending_payload_version,
    )

    actor = _upstream_resolution_actor(user)
    actor_role = actor.audit_role

    # Deactivate all coding artifacts so the submission re-enters the coding queue
    deactivate_coding_for_accepted_change(va_sid, actor=actor, audit_by=user.user_id)

    promote_pending_upstream_payload_version(submission, pending_payload_version)
    # The joined payload: the category list and summary are derived from the
    # whole answer set, sealed fields included.
    apply_payload_to_submission_summary(
        submission,
        joined_payload(pending_payload_version),
        source_updated_at=pending_payload_version.source_updated_at,
    )

    accept_upstream_change(
        va_sid,
        reason="data_manager_accepted_upstream_change",
        actor=actor,
    )
    upsert_final_cod_authority(
        va_sid,
        None,
        reason="data_manager_accepted_upstream_change",
        source_role=actor_role,
        updated_by=user.user_id,
    )
    resolve_pending_upstream_change(
        va_sid,
        resolution_status=UPSTREAM_CHANGE_STATUS_ACCEPTED,
        resolved_by=user.user_id,
        resolved_by_role=actor_role,
    )


def dm_cancel_revision_request(
    user, va_sid: str, *, no_request_message: str = "Submission has no open revision request."
) -> str:
    """Cancel an open send-back or reopen: the case returns to the state it left.

    Only a case in ``finalized_upstream_changed`` or a not-codeable state
    whose latest workflow event is a revision request qualifies (a Not
    Codeable keeps its state); an ODK upstream change is not cancellable
    (it is accepted or kept). Its coding stays untouched. Returns the state
    the case returned to.

    Raises ValueError / PermissionError on invalid input or access denial.
    Does NOT commit — caller is responsible.
    """
    from app.services.workflow.definition import (
        NOT_CODEABLE_STATES,
        WORKFLOW_CODER_FINALIZED,
        WORKFLOW_FINALIZED_UPSTREAM_CHANGED,
    )
    from app.services.workflow.transitions import (
        cancel_not_codeable_send_back,
        keep_current_icd_on_upstream_change,
    )

    _dm_submission_scope_check(user, va_sid)

    workflow_record = get_submission_workflow_record(va_sid, for_update=True)
    current_state = workflow_record.workflow_state if workflow_record else None
    if current_state in NOT_CODEABLE_STATES:
        # A Not Codeable send-back (digitva-wc76f) never left its state: a
        # second self-transition closes it and the case stays with the DM.
        if get_open_revision_request(va_sid) is None:
            raise ValueError(no_request_message)
        actor = _upstream_resolution_actor(user)
        cancel_not_codeable_send_back(va_sid, actor=actor, state=current_state)
        db.session.add(
            VaSubmissionsAuditlog(
                va_sid=va_sid,
                va_audit_byrole=actor.audit_role,
                va_audit_by=user.user_id,
                va_audit_operation="u",
                va_audit_action="revision_request_cancelled_by_data_manager",
            )
        )
        return current_state
    if current_state != WORKFLOW_FINALIZED_UPSTREAM_CHANGED:
        raise ValueError(
            f"Submission is in state '{current_state}', not finalized_upstream_changed."
        )
    send_back = get_open_revision_request(va_sid)
    if send_back is None:
        raise ValueError(no_request_message)

    actor = _upstream_resolution_actor(user)
    target_state = send_back.previous_state or WORKFLOW_CODER_FINALIZED
    keep_current_icd_on_upstream_change(
        va_sid,
        target_state=target_state,
        reason="data_manager_cancelled_revision_request",
        actor=actor,
    )
    db.session.add(
        VaSubmissionsAuditlog(
            va_sid=va_sid,
            va_audit_byrole=actor.audit_role,
            va_audit_by=user.user_id,
            va_audit_operation="u",
            va_audit_action="revision_request_cancelled_by_data_manager",
        )
    )
    return target_state


def dm_keep_current_icd_on_upstream_change(user, va_sid: str) -> str | None:
    """Promote new ODK data while preserving the current finalized ICD decision.

    The incoming upstream payload becomes the active submission payload, but
    finalized ICD/COD artifacts remain active and the workflow returns to the
    prior finalized state instead of reopening coding.

    A case with no pending upstream change that holds an open send-back or
    reopen is cancelled instead (``dm_cancel_revision_request``) and the state
    it returned to is returned, so the caller can answer accordingly; None
    when the upstream ODK change was kept.

    Raises ValueError / PermissionError on invalid input or access denial.
    Does NOT commit — caller is responsible.
    """
    from app.services.workflow.definition import (
        WORKFLOW_CODER_FINALIZED,
        WORKFLOW_FINALIZED_UPSTREAM_CHANGED,
    )
    from app.services.workflow.state_store import infer_workflow_state_from_legacy_records
    from app.services.workflow.transitions import keep_current_icd_on_upstream_change

    _dm_submission_scope_check(user, va_sid)

    workflow_record = get_submission_workflow_record(va_sid, for_update=True)
    current_state = workflow_record.workflow_state if workflow_record else None
    if current_state != WORKFLOW_FINALIZED_UPSTREAM_CHANGED:
        raise ValueError(
            f"Submission is in state '{current_state}', not finalized_upstream_changed."
        )

    pending_change = get_latest_pending_upstream_change(va_sid)
    if pending_change is None:
        # No upstream payload: the only other reason for this state is a
        # send-back or reopen. Rejecting it cancels it.
        return dm_cancel_revision_request(
            user, va_sid, no_request_message="Submission has no pending upstream change record."
        )

    restore_state = pending_change.workflow_state_before or WORKFLOW_CODER_FINALIZED
    if restore_state == WORKFLOW_FINALIZED_UPSTREAM_CHANGED:
        inferred_state = infer_workflow_state_from_legacy_records(va_sid)
        restore_state = (
            inferred_state
            if inferred_state != WORKFLOW_FINALIZED_UPSTREAM_CHANGED
            else WORKFLOW_CODER_FINALIZED
        )
    pending_payload_version = get_payload_version(
        pending_change.incoming_payload_version_id
    )
    if pending_payload_version is None:
        raise ValueError("Pending upstream payload version not found.")

    submission = db.session.scalar(
        sa.select(VaSubmissions).where(VaSubmissions.va_sid == va_sid).with_for_update()
    )
    if submission is None:
        raise ValueError("Submission not found.")
    previous_payload_version_id = submission.active_payload_version_id
    _require_fresh_reviewable_upstream_payload(
        submission,
        pending_change,
        pending_payload_version,
    )

    actor = _upstream_resolution_actor(user)
    actor_role = actor.audit_role

    promote_pending_upstream_payload_version(submission, pending_payload_version)
    # The joined payload: the category list and summary are derived from the
    # whole answer set, sealed fields included.
    apply_payload_to_submission_summary(
        submission,
        joined_payload(pending_payload_version),
        source_updated_at=pending_payload_version.source_updated_at,
    )
    promote_active_smartva_to_payload(
        va_sid,
        from_payload_version_id=previous_payload_version_id,
        to_payload_version_id=pending_payload_version.payload_version_id,
    )
    promote_active_reviewer_reviews_to_payload(
        va_sid,
        to_payload_version_id=pending_payload_version.payload_version_id,
    )
    promote_active_narrative_assessments_to_payload(
        va_sid,
        to_payload_version_id=pending_payload_version.payload_version_id,
    )
    promote_active_social_autopsy_analyses_to_payload(
        va_sid,
        to_payload_version_id=pending_payload_version.payload_version_id,
    )

    keep_current_icd_on_upstream_change(
        va_sid,
        target_state=restore_state,
        reason="data_manager_kept_current_icd_after_upstream_change",
        actor=actor,
    )
    resolve_pending_upstream_change(
        va_sid,
        resolution_status=UPSTREAM_CHANGE_STATUS_KEPT_CURRENT_ICD,
        resolved_by=user.user_id,
        resolved_by_role=actor_role,
    )


def dm_reject_upstream_change(user, va_sid: str) -> str | None:
    """Backward-compatible alias for keeping the current ICD decision.

    Route names and some callers still use "reject" language, but the current
    behavior is to adopt the latest ODK payload while preserving finalized ICD
    artifacts and finalized workflow state. Returns the state a cancelled
    send-back/reopen returned to, None for an ODK change.
    """
    return dm_keep_current_icd_on_upstream_change(user, va_sid)


# ---------------------------------------------------------------------------
# Organization routing: the unrouted queue and the hand pin
#
# Policy: docs/policy/organization-model.md; the routes and their authz are
# in app/routes/api/data_management.py.
# ---------------------------------------------------------------------------

UNROUTED_QUEUE_MAX_ROWS = 200


def dm_unrouted_submissions(user, *, include: str, project_id: str) -> dict:
    """The newest ``UNROUTED_QUEUE_MAX_ROWS`` submissions of tree projects in
    *user*'s scope that are not attributed to their own unit.

    *include* is ``"unrouted"`` (no unit: authz ``LIST_UNROUTED``) or
    ``"fallback"`` (also those on their ODK mapping's fallback unit that the
    user may pin: ``ROUTE_PIN``); the caller validates it. An empty
    *project_id* means every project. ``data_collector`` is None for a row
    whose project the user may not see PII of. Returns the API reply body.
    """
    from app.services.org_unit_routing_service import RESOLUTION_MAPPING_FALLBACK

    # Only projects that actually have a tree can have a routing problem.
    project_has_tree = sa.exists(
        sa.select(1).where(
            MasOrgLevel.project_id == VaForms.project_id,
            MasOrgLevel.is_active.is_(True),
        )
    )
    unit = sa.orm.aliased(MasOrgUnit)
    routing_condition = scope_filter(user, Action.LIST_UNROUTED)
    if include == "fallback":
        routing_condition = sa.or_(
            routing_condition,
            sa.and_(
                VaSubmissions.org_unit_resolution == RESOLUTION_MAPPING_FALLBACK,
                scope_filter(user, Action.ROUTE_PIN),
            ),
        )

    stmt = (
        sa.select(
            VaSubmissions.va_sid,
            VaSubmissions.va_submission_date,
            VaSubmissions.va_data_collector,
            VaSubmissions.org_unit_resolution,
            VaForms.project_id,
            VaForms.site_id,
            unit.unit_code,
            unit.unit_name,
        )
        .join(VaForms, VaForms.form_id == VaSubmissions.va_form_id)
        .outerjoin(unit, unit.org_unit_id == VaSubmissions.org_unit_id)
        .where(project_has_tree, routing_condition)
        .order_by(VaSubmissions.va_submission_date.desc())
        .limit(UNROUTED_QUEUE_MAX_ROWS + 1)
    )
    if project_id:
        stmt = stmt.where(VaForms.project_id == project_id)

    rows = db.session.execute(stmt).all()
    truncated = len(rows) > UNROUTED_QUEUE_MAX_ROWS
    # Per row by project (digitva-ssg7.3).
    pii = pii_scope(user)
    return {
        "submissions": [
            {
                "va_sid": row.va_sid,
                "submission_date": row.va_submission_date.isoformat()
                if row.va_submission_date
                else None,
                "data_collector": row.va_data_collector if pii.sees(row.project_id) else None,
                "project_id": row.project_id,
                "site_id": row.site_id,
                "resolution": row.org_unit_resolution,
                "unit_code": row.unit_code,
                "unit_name": row.unit_name,
            }
            for row in rows[:UNROUTED_QUEUE_MAX_ROWS]
        ],
        "truncated": truncated,
        "limit": UNROUTED_QUEUE_MAX_ROWS,
    }


def dm_set_submission_org_unit(user, va_sid: str, raw_unit_id):
    """Pin *va_sid* to the unit *raw_unit_id*, or clear its pin when that is
    None or empty, so the next sync routes it from its payload again.

    The caller has already authorized the submission and the target unit.
    Returns ``(submission, audit_action, message, unit_code)``; raises
    ``OrganizationError`` for a unit that cannot take the pin. Does not
    audit or commit.
    """
    from app.services.org_unit_routing_service import clear_pin, pin_submission_org_unit

    submission = db.session.get(VaSubmissions, va_sid)
    if raw_unit_id in (None, ""):
        clear_pin(submission)
        return (
            submission,
            "data_manager_cleared_submission_org_unit_pin",
            "Unit pin cleared. The next sync will route this submission again.",
            None,
        )
    form_row = db.session.execute(
        sa.select(VaForms.project_id).where(VaForms.form_id == submission.va_form_id)
    ).first()
    unit = pin_submission_org_unit(
        submission,
        raw_unit_id,
        actor_user_id=user.user_id,
        project_id=form_row.project_id,
    )
    return (
        submission,
        "data_manager_pinned_submission_org_unit",
        f"Submission pinned to {unit.unit_code}.",
        unit.unit_code,
    )
