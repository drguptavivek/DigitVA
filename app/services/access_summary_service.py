"""The signed-in user's whole access in one body (digitva-339w).

Served by ``GET /api/v1/me/access`` for either credential. Built from
``resolve_grants`` (closed projects and inactive grants, pairs and units are
already absent from it) plus a fixed number of queries per project: names,
sites, granted-unit names, and one tree load per tree project. SmartVA target
forms and unit presets are also read in bounded batches. Pure reads.

The body is the complete statement of the user's access (digitva-ntct.3):
every value is the output of the predicate the server enforces, no second
copy. ``grants[]`` lists every resolved grant with ``active``; every other
list (``roles``, ``sites[].roles``, ``units[].roles``, ``actions``) counts
active grants only.

Explicit grants only: demo-training virtual grants are never listed in
``grants`` or ``roles``; ``demo_coding`` says where they open coding practice.
Admin is reflected as ``is_admin`` and gets no implicit project.

Policy: docs/policy/api-v1.md; shape: docs/current-state/api-v1.md.
"""

from __future__ import annotations

import dataclasses
import uuid

import sqlalchemy as sa

from app import db
from app.models import (
    MasOrgUnit,
    VaAccessRoles,
    VaAccessScopeTypes,
    VaProjectMaster,
    VaProjectSites,
    VaSiteMaster,
    VaStatuses,
)
from app.services import training_demo_service
from app.services.authz import action_reach, resolve_grants, role_flags
from app.services.authz.actions import ADMIN_BYPASS, DEMO_VIRTUAL_ROLES
from app.services.authz.consulted import mark_consulted
from app.services.authz.translators import translator_locales
from app.services.case_content_service import social_autopsy_enabled
from app.services.cod_entry_mode import project_mode
from app.services.viewer_pii_service import pii_scope, sees_pii_in_any_project

_PS = VaAccessScopeTypes.project_site
_U = VaAccessScopeTypes.org_unit
_DM = VaAccessRoles.data_manager
_IS = VaAccessRoles.interview_supervisor
_CODING_ROLES = frozenset(
    {VaAccessRoles.coder, VaAccessRoles.coding_tester, VaAccessRoles.reviewer})


def build_access_summary(user, *, native: bool | None = None) -> dict:
    """The access summary of *user*; see docs/current-state/api-v1.md."""
    # Imported here: these import this package or route modules at load.
    from app.services import mentor_institute_service
    from app.services.device_auth_service import has_device_access
    from app.services.web_intake_service import (
        interviewer_context,
        register_death_context,
        self_coding_project_ids,
    )

    mark_consulted()
    resolved = resolve_grants(user, native=native)
    # Once per call: the intake routes' check, shared with has_device_access.
    context = interviewer_context(user, _grants=resolved)
    # Where the register-death routes accept the caller (an interviewer's
    # entries, or a death_reporter's as well): actions.register_death.
    register_context = register_death_context(user, context, _grants=resolved)
    interviewing: dict[str, list[dict]] = {}
    for entry in context:
        interviewing.setdefault(entry["project_id"], []).append(entry)
    registering: dict[str, list[dict]] = {}
    for entry in register_context:
        registering.setdefault(entry["project_id"], []).append(entry)
    self_coding = self_coding_project_ids(user, _grants=resolved)
    explicit = [g for g in resolved.grants if not g.virtual]
    by_project: dict[str, list] = {}
    for grant in explicit:
        by_project.setdefault(grant.project_id, []).append(grant)

    project_rows = {}
    sites: dict[str, list] = {}
    unit_names = {}
    if by_project:
        project_ids = sorted(by_project)
        project_rows = {
            row.project_id: row
            for row in db.session.execute(
                sa.select(
                    VaProjectMaster.project_id,
                    VaProjectMaster.project_name,
                    VaProjectMaster.masked_cod_required,
                    VaProjectMaster.cod_entry_mode,
                    VaProjectMaster.icd_classification,
                    VaProjectMaster.timezone,
                    VaProjectMaster.narrative_qa_enabled,
                    VaProjectMaster.social_autopsy_collect_enabled,
                    VaProjectMaster.social_autopsy_enabled,
                ).where(VaProjectMaster.project_id.in_(project_ids))
            ).all()
        }
        for row in db.session.execute(
            sa.select(VaProjectSites.project_id, VaProjectSites.site_id, VaSiteMaster.site_name)
            .join(VaSiteMaster, VaSiteMaster.site_id == VaProjectSites.site_id)
            .where(
                VaProjectSites.project_id.in_(project_ids),
                VaProjectSites.project_site_status == VaStatuses.active,
            )
            .order_by(VaProjectSites.project_id, VaProjectSites.site_id)
        ):
            sites.setdefault(row.project_id, []).append(row)
        unit_ids = {g.org_unit_id for g in explicit if g.scope_type == _U}
        if unit_ids:
            unit_names = dict(db.session.execute(
                sa.select(MasOrgUnit.org_unit_id, MasOrgUnit.unit_name)
                .where(MasOrgUnit.org_unit_id.in_(unit_ids))
            ).all())

    # The training project is not real work: it is left out of ``projects`` and
    # ``roles`` (the normal menus), and given as ``training.project`` for the
    # Training screens (docs/policy/training-demo-project.md).
    training_pid = training_demo_service.TRAINING_PROJECT_ID if training_demo_service.training_configured() else None
    built = {
        project_id: _project(project_id, grants, resolved, project_rows.get(project_id),
                             sites.get(project_id, []), unit_names, interviewing.get(project_id, []),
                             project_id in self_coding, registering.get(project_id, []))
        for project_id, grants in sorted(by_project.items())
    }
    # Additive (owner 2026-11-27): personal-data access in this project (``pii_scope``), the gate the queue cards'
    # place keys and the queues' "Site and unit" filter follow.
    pii = pii_scope(user, _grants=resolved)
    for project_id, project in built.items():
        project["pii_visible"] = pii.sees(project_id)
    from app.services.smartva_access_projection_service import build_smartva_targets

    target_keys = []
    target_keys_by_project = {}
    for project_id, project in built.items():
        keys = []
        for action in project["actions"]["interview"]:
            if not project["has_tree"]:
                keys.append((project_id, action["site_id"], None))
                continue
            roots = [unit["path"] for unit in action["org_units"]]
            for unit in project.get("units", []):
                if not unit["selectable"] or "interviewer" not in unit["roles"]:
                    continue
                if roots and not any(unit["path"] == root or unit["path"].startswith(f"{root}.") for root in roots):
                    continue
                keys.append((project_id, action["site_id"], unit["org_unit_id"]))
        target_keys_by_project[project_id] = keys
        target_keys.extend(keys)
    smartva_targets = build_smartva_targets(target_keys)
    for project_id, project in built.items():
        project["smartva_targets"] = [smartva_targets[key] for key in target_keys_by_project[project_id]
                                      if key in smartva_targets]
    _add_collection_gates(user, built, project_rows)
    projects = [entry for project_id, entry in built.items() if project_id != training_pid]
    real_grants = dataclasses.replace(
        resolved, grants=tuple(g for g in resolved.grants if g.project_id != training_pid))
    # Demo practice: explicit coding grants on a demo_training_enabled project
    # (owner 2026-11-23, docs/policy/demo-coding-retention.md "Access").
    demo_projects = sorted({
        g.project_id for g in resolved.of(DEMO_VIRTUAL_ROLES)
        if g.opens_gate and (p := resolved.projects.get(g.project_id)) and p.demo_training
    })
    return {
        "user": {
            "user_id": str(user.user_id),
            "name": user.name,
            "landing_page": user.landing_page,
            "coding_languages": list(user.vacode_language or []),
        },
        "is_admin": resolved.is_admin,
        # Language codes only, no personal data (docs/policy/translator-access.md).
        "translator_locales": sorted(translator_locales(user)),
        "account": {
            "privileged": bool(
                {"admin", "data_manager"} & role_flags(user, _grants=resolved)
            ),
            # Account-level hint only (some project); each case decides per
            # project (should_redact_pii, digitva-ssg7.3).
            "pii_visible": sees_pii_in_any_project(user, _grants=resolved),
            "device_access": has_device_access(
                user, context, register_context, _grants=resolved
            ),
            "mentor": {
                "member": user.user_id in mentor_institute_service.member_user_ids([user.user_id]),
                "admin_of": [
                    {"institute_code": i.institute_code, "institute_name": i.institute_name}
                    for i in mentor_institute_service.administered_institutes(user.user_id)
                ],
            },
        },
        "roles": sorted(role_flags(user, _grants=real_grants, virtual=False)),
        "admin_actions": sorted(a.value for a in ADMIN_BYPASS) if resolved.is_admin else [],
        "projects": projects,
        "demo_coding": {"available": bool(demo_projects), "project_ids": demo_projects},
        "training": _training(user, built.get(training_pid)),
    }


def _collection_targets(project: dict) -> tuple[list, list]:
    """``(site_ids, [(site_id, org_unit_id)])`` a new start can name in *project*.

    The sites of ``actions.interview`` and ``actions.register_death``; in a
    tree project, per such site, every selectable unit of ``units`` an
    interviewer or death_reporter reaches, within that site's action units
    when the actions name any (the units the app's Register and interview
    pickers offer).
    """
    entries = project["actions"]["interview"] + project["actions"]["register_death"]
    site_ids = sorted({e["site_id"] for e in entries})
    if not project["has_tree"]:
        return site_ids, []
    collecting = [
        u for u in project.get("units", [])
        if u["selectable"] and {"interviewer", "death_reporter"} & set(u["roles"])
    ]
    pairs = []
    for site_id in site_ids:
        site_entries = [e for e in entries if e["site_id"] == site_id]
        roots = None if any(not e["org_units"] for e in site_entries) else {
            u["path"] for e in site_entries for u in e["org_units"]}
        # ponytail: sites x units entries; fine for one or a few sites per tree project.
        pairs.extend(
            (site_id, u["org_unit_id"]) for u in collecting
            if roots is None or any(u["path"] == r or u["path"].startswith(f"{r}.") for r in roots)
        )
    return site_ids, pairs


def _add_collection_gates(user, built: dict, project_rows: dict) -> None:
    """Add the project clock and the resolved data-collection gate to each
    project of *built* (docs/current-state/device-collection-api.md,
    "Collection gate"). Additive: the actions stay as they are whatever the
    gate says, since the app purges a project that loses them."""
    from app.services import collection_gate, project_clock

    now = project_clock._now()
    targets = {}
    for project_id, project in built.items():
        site_ids, pairs = _collection_targets(project)
        targets[project_id] = (site_ids, pairs)
    gates = collection_gate.resolve(user, [
        key
        for project_id, (site_ids, pairs) in targets.items()
        for key in [(project_id, s, None) for s in site_ids] + [(project_id, s, u) for s, u in pairs]
    ], now)
    for project_id, project in built.items():
        row = project_rows.get(project_id)
        tz = (row.timezone if row is not None else None) or project_clock.DEFAULT_PROJECT_TIMEZONE
        site_ids, pairs = targets[project_id]
        project["timezone"] = tz
        project["project_today"] = project_clock.project_day(tz, now).today.isoformat()
        project["server_time"] = now.isoformat().replace("+00:00", "Z")
        project["collection_gate"] = {
            "sites": [{"site_id": s, **gates[(project_id, s, None)]} for s in site_ids],
            "units": [
                {"site_id": s, "org_unit_id": u, **gates[(project_id, s, uuid.UUID(u))]}
                for s, u in pairs
            ],
        }


def _training(user, project: dict | None) -> dict | None:
    """The Expo Training menu's data, or None when training is off: the
    training project id, the sub-menus the user's active participations open,
    whether Start is still pending, and ``project`` (the user's grants in the
    training project, shaped like a ``projects`` entry, or null) for the
    Training screens' interview and registration contexts."""
    if not training_demo_service.training_configured():
        return None
    summary = training_demo_service.me_summary(user.user_id)
    return {
        "project_id": summary["project_id"],
        "areas": summary["areas"],
        "pending": summary["pending"],
        "session_types": summary["session_types"],
        "project": project if summary["areas"] else None,
    }


def _roles(grant, resolved) -> set:
    """The roles one grant holds: its own, plus data_manager and
    interview_supervisor where ``role_flags`` derives them (``oversees``)."""
    roles = {grant.role}
    if resolved.oversees(grant):
        roles |= {_DM, _IS}
    return roles


def _project(project_id, grants, resolved, project, site_rows, unit_names, interview,
             code_now, register) -> dict:
    has_tree = resolved.has_tree(project_id)
    grants = sorted(grants, key=lambda g: (
        g.role.value, g.scope_type.value, g.site_id or "", str(g.org_unit_id or "")))
    # Every list below counts active grants only (``grants`` itself shows all).
    active = [g for g in grants if g.opens_gate]
    # A project or unit grant reaches every active site; a site grant its own.
    roles_all_sites = set().union(*(_roles(g, resolved) for g in active if g.scope_type != _PS))
    site_grants: dict[str, set] = {}
    for g in active:
        if g.scope_type == _PS:
            site_grants.setdefault(g.site_id, set()).update(_roles(g, resolved))
    # Interviewer only where the intake routes list the site (interviewer_context),
    # death_reporter only where the register routes do (register_death_context).
    interviewing = {entry["site_id"] for entry in interview}
    registering = {entry["site_id"] for entry in register}
    site_list = []
    for row in site_rows:
        held = roles_all_sites | site_grants.get(row.site_id, set())
        roles = held - {VaAccessRoles.interviewer, VaAccessRoles.death_reporter}
        if row.site_id in interviewing:
            roles.add(VaAccessRoles.interviewer)
        if row.site_id in registering and VaAccessRoles.death_reporter in held:
            roles.add(VaAccessRoles.death_reporter)
        if roles:
            site_list.append({
                "site_id": row.site_id,
                "site_name": row.site_name,
                "roles": sorted(r.value for r in roles),
            })
    settings = resolved.projects[project_id]
    mode = project_mode(project)
    classification = project.icd_classification if project is not None else None
    offline_coding = {
        "enabled": bool(
            settings.self_coding and mode == "unmasked_doris" and classification == "icd11"
            and any(g.role == VaAccessRoles.coder and g.opens_gate and _codes(g, resolved) for g in grants)
        ),
        "project_mode": mode,
        "icd_classification": classification,
        # Additive (digitva-p8uj): what the import requires with an offline
        # final, as the online final gate (coder_cod_service) asks it.
        "narrative_qa_enabled": bool(project is not None and project.narrative_qa_enabled),
        # The effective coder value (Collect and Coder), so older APKs follow
        # the split switches unchanged (digitva-rglh).
        "social_autopsy_enabled": project is not None and social_autopsy_enabled(project),
    }
    actions = action_reach(resolved, project_id)
    actions["interview"] = [
        {k: entry[k] for k in ("site_id", "site_name", "web_intake_mode", "org_units")}
        for entry in interview
    ]
    # The sites (and units) the register-death routes accept, an interviewer's
    # or a death_reporter's; the app shows Register death from this, with or
    # without interview rights.
    actions["register_death"] = [
        {k: entry[k] for k in ("site_id", "site_name", "web_intake_mode", "org_units")}
        for entry in register
    ]
    # The app's Deaths menu holds supervision, so a supervisor keeps it in
    # every project with intake on, direct-only included (owner 2026-10-22,
    # digitva-hvtg); only interviewers of direct-only projects lose it.
    held_any = roles_all_sites.union(*site_grants.values())
    supervises_deaths = bool({_DM, _IS} & held_any) and settings.web_intake_mode != "off"
    body = {
        "project_id": project_id,
        "project_name": project.project_name if project is not None else None,
        "has_tree": has_tree,
        "supervises_deaths": supervises_deaths,
        "settings": {
            "web_intake_mode": settings.web_intake_mode,
            "coding_scope": None if settings.scope_depth is None else {
                "level_code": settings.scope_level_code, "above_mode": settings.above_mode},
        },
        "self_coding": {"enabled": settings.self_coding, "code_now": code_now,
                        "offline_coding": offline_coding},
        "grants": [_grant(g, unit_names, resolved) for g in grants],
        "actions": actions,
        "sites": site_list,
    }
    if has_tree:
        # A unit interviewer (or death_reporter) grant always opens its gate, but
        # with no site the intake routes accept (web intake off) it reaches no
        # unit either.
        tree_grants = [
            g for g in active
            if (interview or g.role != VaAccessRoles.interviewer)
            and (register or g.role != VaAccessRoles.death_reporter)
        ]
        body.update(_tree(project_id, tree_grants, resolved))
    return body


def _codes(grant, resolved) -> bool:
    """The server's coding scope rule for one grant: coding_tester is exempt
    from the scope level (predicates.py, CODE_CODER), coder and reviewer are not."""
    return grant.role == VaAccessRoles.coding_tester or resolved.codes(grant)


def _grant(grant, unit_names, resolved) -> dict:
    body = {
        "role": grant.role.value,
        "scope": grant.scope_type.value,
        "active": grant.opens_gate,
        "source": grant.source,
    }
    if grant.role in _CODING_ROLES:
        body["codes"] = _codes(grant, resolved)
    if grant.scope_type == _PS:
        body["site_id"] = grant.site_id
    elif grant.scope_type == _U:
        body["org_unit_id"] = str(grant.org_unit_id)
        body["unit_name"] = unit_names.get(grant.org_unit_id)
    return body


def _tree(project_id, grants, resolved) -> dict:
    """Levels and units with the roles that reach each (*grants*: the active ones).

    ``roles`` is tree reach (picker/browse, the same answer as
    ``/organization/<p>/units?role=...``), not action capability: actions are
    decided per request. Per role the reach is the whole tree for a project
    or project_site grant (a site grant reaches that site's cases in any
    unit); a project_pi holds every one of their roles on the whole tree (as
    ``reachable_unit_ids`` has it); else the subtrees of that role's unit
    grants. data_manager and interview_supervisor are derived from an
    In-charge's unit grant (its subtree) and a project_pi (everywhere), as
    ``role_flags`` has it. ``can_code`` mirrors the coding scope rule: some coder or
    coding_tester grant covering the unit codes there. Ancestors of reached
    units come as context: ``roles: []``, ``selectable: false``.
    """
    from app.services.org_tree_payload_service import units_payload

    tree = units_payload(project_id, None, include_tree_version=False)
    if any(g.role == VaAccessRoles.project_pi for g in grants):
        # Web intake has no project_pi bypass (web_intake_service.reachable_unit_ids):
        # a unit interviewer or death_reporter grant stays its subtree.
        whole = set().union(*(
            _roles(g, resolved) for g in grants
            if not (g.scope_type == _U and g.role in (VaAccessRoles.interviewer, VaAccessRoles.death_reporter))))
    else:
        whole = set().union(*(_roles(g, resolved) for g in grants if g.scope_type != _U))
    coders = [
        g for g in grants
        if g.role in (VaAccessRoles.coder, VaAccessRoles.coding_tester) and _codes(g, resolved)
    ]
    subtrees: dict = {}
    for g in grants:
        if g.scope_type == _U:
            for role in _roles(g, resolved) - whole:
                subtrees.setdefault(role, []).append(g)

    units = []
    reached_paths = set()
    for unit in tree["units"]:
        roles = set(whole)
        roles.update(
            role for role, unit_grants in subtrees.items()
            if any(g.covers_unit(project_id, unit["path"]) for g in unit_grants)
        )
        can_code = any(g.is_wide or g.covers_unit(project_id, unit["path"]) for g in coders)
        unit = dict(unit, roles=sorted(r.value for r in roles), selectable=bool(roles),
                    can_code=can_code)
        if roles:
            reached_paths.add(unit["path"])
        units.append(unit)
    # ltree paths are dotted unit codes, so a prefix of a reached path is an ancestor's.
    context_paths = {
        ".".join(path.split(".")[:i])
        for path in reached_paths
        for i in range(1, len(path.split(".")))
    }
    units = [u for u in units if u["selectable"] or u["path"] in context_paths]
    return {
        "levels": [
            {"level_code": lv["level_code"], "level_name": lv["level_name"], "depth": lv["depth"]}
            for lv in tree["levels"]
        ],
        "units": units,
    }
