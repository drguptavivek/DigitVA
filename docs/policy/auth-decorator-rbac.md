---
title: Auth Decorator and RBAC Gating Policy
doc_type: policy
status: active
owner: engineering
last_updated: 2026-12-12
---

# Auth Decorator and RBAC Gating Policy

## Core Rule

All Flask routes must be gated by `@role_required(*roles)`. This decorator
subsumes `@login_required` and replaces all previous ad-hoc auth helper
patterns across every blueprint.

---

## 1. Access Control Layers

DigitVA uses a 4-layer access control model. This policy governs **Layer 2
(RBAC)**. The other layers are out of scope but documented here for clarity.

| Layer | Mechanism | Scope | Example |
|---|---|---|---|
| **1. Authentication** | flask-login `current_user` (handled by `@role_required`) | Is this a valid logged-in user? | Anonymous → redirect to login |
| **2. RBAC role gate** | `@role_required(*roles)` | Does this user hold one of the required roles? | Coder cannot access admin routes |
| **3. ABAC scope gate** | `app.services.authz`: `require` / `can`, `scope_filter`, `can_grant` | Does this user's grant scope cover this specific resource? | DM for UNSW01 cannot see ICMR01 data |
| **4. Workflow state** | `@va_validate_permissions()` + service-layer checks | Is this submission in the right state for this action? | Cannot review a submission that hasn't been coded |

### What each layer does NOT do

- Layer 2 (RBAC) does **not** check which projects/sites/forms a user can access — that's Layer 3 (ABAC).
- Layer 3 (ABAC) does **not** check allocation state or workflow transitions — that's Layer 4 (Workflow).
- Layer 4 (Workflow) does **not** gate by role — it assumes Layer 2 already passed.

---

## 2. RBAC Role Definitions

Roles are defined in `VaAccessRoles` enum (`app/models/va_selectives.py`).
Being in that enum makes a role **grantable**; it does not make it **routable**.
A role is routable only when `_ROLE_METHODS` carries an explicit predicate for
it (see below), and `docs/policy/access-control-model.md` is the reference for
what each role may reach.

| Role | Enum value | Scope types | Access meaning |
|---|---|---|---|
| `admin` | `admin` | `global` | Full system access, bypasses all ABAC checks |
| `project_pi` | `project_pi` | `project` | Manages a project (users, settings) |
| `site_pi` | `site_pi` | `project_site`, `org_unit` | Views data for their assigned sites; at a unit, the In-charge |
| `coder` | `coder` | `project`, `project_site`, `org_unit` | Codes VA forms within assigned scope |
| `reviewer` | `reviewer` | `project`, `project_site`, `org_unit` | Reviews coded forms within assigned scope |
| `data_manager` | `data_manager` | `project`, `project_site`, `org_unit` | Manages data pipeline within assigned scope |
| `collaborator` | `collaborator` | `project`, `project_site`, `org_unit` | Read-only viewer, personal data redacted |
| `collaborator_pii` | `collaborator_pii` | `project`, `project_site`, `org_unit` | Same reach as `collaborator`; personal data not redacted |
| `coding_tester` | `coding_tester` | `project`, `project_site`, `org_unit` | Exercises coding routes without affecting real workflow counts; waives coding gates (site and unit), never scope |
| `interviewer` | `interviewer` | `project`, `project_site`, `org_unit` | Web intake — records submissions within assigned scope |
| `interview_supervisor` | `interview_supervisor` | `org_unit` | Supervises web intake cases in its unit subtree; never assigns |

The **In-charge** of a district project (District, Block or PHC in-charge;
see `access-control-model.md`, "In-charge") is `site_pi` held at `org_unit`
(shown as "In-charge"), with every `data_manager` power in its subtree.
`authz.effective_roles` opens the `data_manager` and `interview_supervisor`
gates for it.

### Admin bypass

Admin users bypass the scope checks for every action except coding,
reviewing and intake supervision (`authz.actions.ADMIN_BYPASS`). This is
intentional and preserved.

---

## 3. `@role_required()` Decorator Specification

### Location
`app/decorators/role_required.py`

### Signature
```python
def role_required(*roles):
    """Gate route by role. OR semantics — user must have at least one."""
```

Supported role strings are exactly the keys of `_ROLE_METHODS`: `"admin"`,
`"coder"`, `"coding_tester"`, `"reviewer"`, `"data_manager"`, `"site_pi"`,
`"project_pi"`, `"interviewer"`, `"interview_supervisor"`, `"collaborator"`,
`"collaborator_pii"`, `"mentor_institute_admin"`, which is not a grant
role but a flag on an institute membership, `"view_only_data_manager"`, and
`"translator"`, which is not a grant role either: it holds when the user has
any row in `auth_translator_locales`, and opens only the translation routes,
which then check the language (`can_translate`,
[Translator Access](translator-access.md)).

### Role-name validation (at decoration time)

`role_required()` checks its arguments against `_ROLE_METHODS` when the
decorator is applied — that is, at import — and raises `ValueError` naming the
unknown role(s) and listing the valid set. A bare `role_required()` with no
arguments is rejected the same way.

**Why this is not a runtime check.** The role check is an `any()` over the
listed roles. Unknown names used to be filtered out before that `any()`, so a
route decorated only with names absent from `_ROLE_METHODS` evaluated `any()`
over an empty generator: **403 for every user, including admins**, with the
bogus names printed in the log line as if they were real. It failed closed,
which is the right direction, but silently — a typo was indistinguishable from
a deliberately locked-down route. Validating at import converts that into a
startup failure. This was hit twice independently on 2026-09-19.

**`_ROLE_METHODS` must never be derived from `VaAccessRoles`.** A role may be
grantable without being routable, and the gap is deliberate: a role becomes
reachable over HTTP only when someone writes a predicate for it and thinks about
what that opens. Auto-populating the dict from the enum — as a comprehension, a
`dict()` call, or any other generated form — would turn every present and future
enum member into a live gate, silently widening access behind what looks like a
fix for the unknown-role error. The correct response to that error is always to
add the predicate deliberately, or to correct the name.

PII visibility is **not** decided here. `collaborator` and `collaborator_pii`
have identical reach, so a route gating on one gates on the other; whether
personal data is redacted is decided downstream by
`viewer_pii_service.should_redact_pii`. Do not infer redaction from route access.

Tests: `tests/test_role_required_validation.py` covers the raise, the positive
controls (a valid role still admits its holder and still refuses a non-holder),
that the raise happens at decoration rather than first request, that every role
name at an existing `role_required(...)` call site is accepted, and — as an
`ast` check on the source — that `_ROLE_METHODS` remains a dict literal with
written-out string keys.

### The guard marker and the route-coverage test

`role_required` stamps the wrapper it returns with `ROLE_MARKER_ATTR`
(`__digitva_roles__`), holding the tuple of roles it gates on. The attribute has
no runtime effect; it exists so a test can prove a route is guarded.

`tests/test_route_auth_coverage.py` walks `app.url_map` at runtime — not an
`ast` sweep, because only the runtime map sees dynamically registered
blueprints — resolves each endpoint to its view function, walks the
`__wrapped__` chain, and fails on any endpoint whose chain carries neither the
marker nor Flask-Login's `login_required`. This closes the class of bug the
role-name validation cannot touch: a mistyped role fails at import, a **missing**
decorator fails open.

**`__wrapped__` is not an auth signal.** Every `functools.wraps` decorator sets
it; on this app 322 of 334 rules carry it, including routes with no auth
decorator at all. For the same reason `login_required` cannot be detected by
`__module__` or `__qualname__` — `wraps` overwrites both with the decorated
view's — so it is matched on its wrapper's `__code__`, which `wraps` never
rewrites.

One explicit allowlist lives in that module, each entry carrying its reason:
`PUBLIC_BY_DESIGN`. There is no pending list -- as of 2026-09-19 a route has
exactly two outcomes, guarded or public by design, and "undecided" is not one of
them. Separate tests fail if an allowlisted endpoint disappears from `url_map`
or later becomes guarded, so the list cannot drift.

**The settled public set** (2026-09-19): `static`; `health.health_check`; every
endpoint of the `va_auth` blueprint -- `va_login`, `va_logout`,
`site_maintenance_status`, `forgot_password`, `reset_password`,
`resend_verification`, `verify_email` -- because an anonymous user must reach
every account-access flow to obtain a session at all; `va_main.va_index`, the
home page; `va_main.who_va_document`,
which streams published WHO reference material from a fixed on-disk registry;
and the four `help` routes (`index`, `page`, `docs_index`, `doc_page`). The help
surface is the sign-in and account instructions a logged-out user needs, and
(owner, 2026-11-06) all of the help: every `HELP_PAGES` entry is `roles=None`,
and the navbar shows Help to logged-out visitors. Two exceptions stay signed in:
`organization-demo` (`login_required`; it lists sign-in links for the synthetic
demo accounts) and `/help/icd-codes/search-demo` (`login_required`, so a
signed-out visitor gets the login redirect like any signed-in page; owner
2026-11-25, `digitva-r8nh.39`), which then keeps the roles of the search API
it drives (`_SEARCH_DEMO_ROLES`): a signed-in user without one gets 403. `help.page` keeps its in-body
`_user_has_role` check, so a page given roles later is still guarded.

**The landing page is public.** `va_main.va_index` (`/`, `/index`,
`/vaindex`) is the home page an anonymous visitor lands on; the system has a
dedicated login page, so `/` is not it and must not redirect there. It renders
no user data. Guarding it with `login_required` was tried and reverted the same
day: bouncing every visitor from the home page to the login form is not how the
site is meant to greet them. `tests/routes/test_public_route_access.py` asserts
an anonymous GET of each of the three paths is 200.

`API_PATH_PREFIXES` is the module constant behind the JSON-vs-HTML decision, and
the same test file asserts that every registered rule that looks like an API
route matches one of its prefixes. A new API blueprint at an unlisted prefix
would answer an expired session with an HTML redirect, so `base.js` never shows
the session-expired modal and the tab simply stops refreshing.

### Behavior

The decorator performs these checks in order:

1. **Authentication check**: `current_user.is_authenticated` — if false, respond with 401
2. **Active-status check**: `current_user.user_status == VaStatuses.active` — if false, `logout_user()` + respond with 401
3. **Role check**: At least one role matches via `_ROLE_METHODS[role](current_user)` — if none match, respond with 403. Every grant role's predicate is `role in authz.effective_roles(user)` (digitva-5hmc): one per-request grant resolution answers every gate, and the check marks the request as decided by authz (`app/services/authz/consulted.py`). A project or pair grant of a form-resolved role (coder, coding_tester, reviewer, interviewer) opens its gate only once it reaches an active form, as the old form-resolved predicates did (`Grant.opens_gate`). Only `mentor_institute_admin`, a membership flag, keeps a `VaUsers` predicate.

### HTTP status codes (MUST match frontend expectations)

| Condition | Status code | API routes (`/api/` or `/admin/api/`) | Web routes |
|---|---|---|---|
| Not authenticated | **401** | `{"error": "Authentication required."}` | Redirect to `va_auth.va_login` |
| User deactivated | **401** | `{"error": "Authentication required."}` | `logout_user()` + redirect to login |
| Wrong role | **403** | `{"error": "{role} access is required."}` | Flash message + `abort(403)` |

**Why this matters:** `app/static/js/base.js` intercepts fetch/HTMX responses
with status **401** to show a "Session Expired" modal and block further API
calls (including polling). Status **403** does not trigger the modal. Using the
wrong status code causes either silent failures (polling continues after
deactivation) or false session-expired modals (wrong-role errors trigger
logout).

### Composability

- `@role_required()` internally handles `@login_required` behavior — do not stack both.
- May be combined with `@va_validate_permissions()` for routes needing both RBAC and workflow validation.
- May be combined with `@limiter.limit()` for rate-limited routes.

---

## 4. ABAC Scope Model (existing, unchanged)

### Grant storage

`VaUserAccessGrants` stores one row per user-role-scope combination:

| Column | Values |
|---|---|
| `user_id` | FK to `VaUsers` |
| `role` | `VaAccessRoles` enum |
| `scope_type` | `global` / `project` / `project_site` / `org_unit` |
| `project_id` | Set only when `scope_type` is `project` |
| `project_site_id` | Set only when `scope_type` is `project_site` |
| `org_unit_id` | Set only when `scope_type` is `org_unit`; the grant's project is the unit's project |
| `cadre_id` | Optional; allowed only when `scope_type` is `org_unit` (descriptive, validated on write) |
| `grant_status` | `active` / `inactive` |

The `scope_shape`, `role_scope` and `cadre_scope` CHECK constraints on
`va_user_access_grants` enforce these shapes.

### ABAC checks (`app/services/authz/`)

Every scope decision runs through one package; the old per-role helpers on
`VaUsers` and in `org_grant_service` are gone.

| Function | ABAC check | Layer |
|---|---|---|
| `require(user, action, target)` / `can(...)` | May the user perform the action (`VIEW`, `CODE`, `RECODE`, `REVIEW`, `TRIAGE`, `SYNC_SUBMISSION`, `ROUTE_PIN`, `SYNC_FORM`, `LIST_UNROUTED`, `SITE_PI_REPORT`, `SUPERVISE_INTAKE`) on this submission, form, project, unit or case? `require` raises `AuthzError` (404 missing, else 403) | Object-level |
| `scope_filter(user, action)` | The same rule as a SQL predicate on `VaSubmissions`, for lists, counts and exports (`LIST_DATA` for the data-manager and viewer grid) | List-level |
| `can_grant(actor, GrantTarget)` / `grant_list_filter(actor)` | May the actor write this grant; which grants they may list | Grant writes |
| `effective_roles(user)` | Which `_ROLE_METHODS` gates the user opens (In-charge and project_pi on a tree count as `data_manager` and `interview_supervisor`) | Role gate |
| `reachable_unit_ids(user, project_id, roles)` | Units of a project the user may browse (unit picker, area dashboard) | Tree browsing |
| `redacts_pii(user)` | Whether personal data is redacted for this viewer | Rendering |

`role_required` gates read `effective_roles` (digitva-5hmc). `VaUsers.is_*`
stay as role predicates for templates and landing pages; `is_data_manager`,
`is_site_pi` and `is_interview_supervisor` read `authz.role_flags`, the same
answer without marking the request as decided (templates call them on every
page). The `get_*_va_forms` getters (and `is_coder(form)` and
friends) answer form-level questions only, such as which forms to offer; a
decision about one submission is `require`/`can`. The legacy `permission` JSONB column is kept but never read (digitva-d3y5: production holds only coder and sitepi keys, which were already ignored).

These checks run inside route handlers and services as defense-in-depth.
They are NOT replaced by `@role_required()`.

---

## 5. Session Expiry and Forced Logout

### Session lifetime

- 30 minutes (`PERMANENT_SESSION_LIFETIME` in `config.py`). The stored expiry slides at most once per 60 s (`SESSION_REFRESH_WINDOW_SECONDS` in `app/utils/bearer_session.py`; a session whose data changed is written at once), so the idle timeout is 30 minutes measured to the minute (29-30).
### Idle sign-out (owner decision 2026-10-24; `digitva-kc89`)

- A cookie session signs out after 30 minutes without **user** activity. The
  session carries `last_activity_at` (UTC epoch seconds), set at sign-in and
  moved forward by cookie-authenticated requests that are not background. It
  moves at most every 30 seconds, so sign-out comes 29 to 30 minutes after
  the last activity (the web client pings at most every 30 s while the user
  is active, so typing in a form keeps the session alive).
- **Background request** = header `X-DigitVA-Background: 1`, sent only by
  automatic client calls (the Expo web notification poll, the 15-minute
  authoritative refresh, the reload on tab focus). It does not extend the
  session, and it is refused like any other request once the session is idle. Static files and `/health` are background.
- A cookie request whose `last_activity_at` is older than
  `PERMANENT_SESSION_LIFETIME` is refused: `logout_user()`, the session is
  cleared, and the answer is `401 {"code": "session_idle"}` on API/JSON/HTMX
  requests or a redirect to the sign-in page on pages. A session without the
  stamp (signed in before this rule shipped) is stamped on its first request,
  not signed out.
- The server rule holds with the client closed: a sleeping laptop or another
  tab cannot keep a session alive, because only non-background requests count.
- Bearer-token requests (phone app, `/api/v1/` with `Authorization: Bearer`)
  never read the cookie session and are untouched by this rule.
- The Expo web client warns at 28 minutes ("You will be signed out in 2
  minutes because of inactivity", with "Stay signed in", which counts as
  activity) and signs out at 30; see `docs/policy/expo-client.md`.
- **Absolute cap** (owner decision 2026-10-24; `digitva-vq05`): a cookie
  session also ends `SESSION_ABSOLUTE_LIFETIME` (12 hours, `config.py`) after
  sign-in, however active. `signed_in_at` (UTC epoch seconds) is set only by
  `_complete_login`; re-authentication refreshes `auth_verified_at` but never
  this stamp. Past the cap the request is refused like an idle one (`logout_user()`,
  session cleared) with `401 {"code": "session_expired"}` on API/JSON/HTMX or a
  redirect to sign-in with `reason=expired` ("Your session ended after 12
  hours. Please sign in again.") on pages. A session without the stamp is
  stamped on its next request (no mass sign-out on deploy). Bearer requests
  are untouched.
- **No "Remember me".** The sign-in form has no such checkbox, nothing calls
  `login_user(remember=True)`, and a remember cookie from before this rule is
  never honoured: the request is anonymous and the cookie is cleared.

- Backend: SQLAlchemy (`va_sessions` table)
- Flask-login: Stores `_user_id` in session; `load_user()` does a fresh DB lookup per request

### Frontend interceptor (`app/static/js/base.js`)

- **Fetch interceptor**: Wraps `window.fetch` — detects 401 responses on API calls → shows "Session Expired" modal → blocks all subsequent API requests
- **HTMX interceptor** (`htmx:beforeSwap`): Detects 401 on HTMX responses → shows modal → prevents swap
- **Interval cleanup**: Stops sync dashboard polling intervals (`_syncDashboardIntervals`) on session expiry
- **Login URL**: `_loginUrl = '/vaauth/valogin'` — must stay in sync with the actual login route

### How `@role_required()` integrates with forced logout

When `@role_required()` detects a deactivated user (`user_status != active`):
1. Calls `logout_user()` to clear the flask-login session server-side
2. Returns 401 — triggers the base.js modal on the next polling/AJAX request
3. For web routes, redirects to the login page

This ensures admin-deactivated users are locked out immediately on their next
request, without waiting for the 30-minute cookie expiry.

Since 2026-09-28 the Flask-Login user loader (`load_user` in
`app/models/va_users.py`) returns no user for a non-active account, so a
deactivated user's session and remember cookie are anonymous on every route,
not only on `@role_required()` routes. The decorator's active-status check
stays as a second guard.

## Login and password-reset rules

- **Only active users sign in.** `VaUsers.is_active` is true only for
  `user_status == active` (so `pending` users are refused too). The login
  form refuses a non-active account with the same message as a wrong
  password, before the email-verified check, so it reveals nothing about the
  account.
- **Post-login `next` stays on this site.** `_safe_next_url` in
  `app/routes/va_auth.py` follows `next` only when it is a path starting with
  a single `/`, or an absolute http/https URL on the request's own host. It
  refuses backslashes, whitespace, control characters and anything starting
  with `//`; everything else lands on the user's home page, which is chosen
  by the login landing rule in `docs/policy/expo-client.md` ("Role home and
  login landing").
- **Password reset links work once.** A `password_reset` token carries a
  fingerprint of the user's stored password hash
  (`app/services/token_service.py`). Setting a password changes the hash, so
  the link stops working after its first use, and any earlier link dies when
  the password changes by other means. Links still expire after one hour.

---

## 6. Blueprint Migration (completed 2026-04-05)

### Web blueprints

| Blueprint | Routes | Old pattern | New pattern |
|---|---|---|---|
| `coding` | 7 | `@login_required` + inline `is_coder()` | `@role_required("coder", "admin")` |
| `reviewing` | 4 | `@login_required` + inline `is_reviewer()` | `@role_required("reviewer")` |
| `sitepi` | 2 | `@login_required` + inline check (one returned HTTP 200 on deny) | `@role_required("site_pi")` + 200→403 fix |
| `data_management` | ~28 | `@login_required` + inline `is_data_manager()` | `@role_required("data_manager")` |
| `va_form` | 3 | `@login_required` + `@va_validate_permissions()` | Kept as-is; inline `is_data_manager()` defense-in-depth retained with comment |

### API blueprints

| Blueprint | Routes | Old pattern | New pattern |
|---|---|---|---|
| `api.coding` | ~7 | `@login_required` + inline role check | `@role_required(...)` |
| `api.reviewing` | ~3 | `@login_required` + inline `is_reviewer()` | `@role_required("reviewer")` |
| `api.data_management` | ~17 | `@login_required` + `_require_data_manager()` helper | `@role_required("data_manager")` |
| `api.analytics` | ~7 | `@login_required` + `_require_data_manager()` helper | `@role_required("data_manager")` |
| `api.nqa` | 1 | `@login_required` + `_require_coding_access()` | `@role_required("coder", "admin")` + shared util |
| `api.so` | 1 | `@login_required` + `_require_coding_access()` | `@role_required("coder", "admin")` + shared util |

### Admin blueprint

| Route type | Old pattern | New pattern |
|---|---|---|
| Admin API (`/admin/api/`) | `@require_api_role()` + `_request_user()` | `@role_required(...)` + `current_user` |
| Admin UI panels | `_require_admin_ui_access()` + `_request_user()` | `@role_required(...)` + `current_user` |
| Field mapping panel (was unguarded) | No decorator | `@role_required("admin")` |

---

## 7. Code Eliminated

| What | Where | Replaced by |
|---|---|---|
| `_request_user()` | `app/routes/admin.py` | flask-login `current_user` |
| `require_api_role()` | `app/routes/admin.py` | `@role_required()` |
| `_require_admin_ui_access()` | `app/routes/admin.py` | `@role_required()` |
| `_require_admin_api_access()` | `app/routes/admin.py` | `@role_required()` |
| `_require_data_manager()` | `app/routes/api/data_management.py` | `@role_required("data_manager")` |
| `_require_data_manager_or_admin()` | `app/routes/api/data_management.py` | `@role_required("data_manager", "admin")` |
| `_require_data_manager()` | `app/routes/api/analytics.py` | `@role_required("data_manager")` |
| `_require_coding_access()` (two copies) | `api/nqa.py`, `api/so.py` | `app/utils/va_permission/va_permission_11_require_coding_access.py` |
| `user` param on `_current_user_can_manage_project` | `app/routes/admin.py` | Simplified to `(project_id)` using `current_user` |

---

## 8. Audit Findings Addressed

| Finding | Blueprint | Fix |
|---|---|---|
| `_require_coding_access()` duplicated | nqa.py, so.py | Consolidated to shared util |
| `_require_data_manager()` duplicated | data_management API, analytics API | Replaced with decorator |
| `/sitepi/data` returned HTTP 200 on deny | sitepi | `va_permission_abortwithflash` + 403 |
| `/coding/pick` lacked route-level role check | coding | Added `@role_required("coder")` |
| `/reviewing/start` lacked route-level role check | reviewing | Added `@role_required("reviewer")` |
| `admin_panel_project_forms()` had no decorator | admin | Added `@role_required("admin")` |
| Field mapping panel routes had no decorator | admin | Added `@role_required("admin")` |
| `_project_access_filter()` called `_request_user()` | admin | Replaced with `current_user` |
| `_request_user()` bypassed flask-login | admin | Removed entirely |
| `base.js` login URL pointed to wrong route | base.js | Fixed `/auth/login` → `/vaauth/valogin` |
| vadmtriage defense-in-depth check was undocumented | va_form | Added inline comment |

---

## References

- `app/decorators/role_required.py` — decorator implementation
- `app/decorators/va_validate_permissions.py` — existing workflow validator (unchanged)
- `app/utils/va_permission/va_permission_11_require_coding_access.py` — shared coding access util
- `app/static/js/base.js` — frontend 401/403 interceptor
- `app/models/va_users.py` — role methods and ABAC checks
- `app/models/va_user_access_grants.py` — grant model
- `app/models/va_selectives.py` — `VaAccessRoles` and `VaAccessScopeTypes` enums
- `docs/policy/access-control-model.md` — broader access control policy
- `config.py` — `PERMANENT_SESSION_LIFETIME`
