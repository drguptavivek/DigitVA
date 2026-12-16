COMPOSE      = docker compose
# Split production (database on its own host): the credentials file exists only
# there, so its presence selects the external-database overlay.
PROD_DB_ENV ?= /data/digitva-db.env
ifneq ($(wildcard $(PROD_DB_ENV)),)
COMPOSE_PROD = docker compose --env-file .env --env-file $(PROD_DB_ENV) -f docker-compose.yml -f docker-compose.external-db.yml
else
COMPOSE_PROD = docker compose -f docker-compose.yml
endif
# Production keeps the PII KEM private key OUTSIDE the checkout (owner
# decision 13): the checkout is bind-mounted into every app container. .env
# or the shell may name another absolute path outside the checkout.
PROD_PII_KEM_PRIVATE_KEY_PATH ?= /data/digitva-secrets/pii_kem_private_key
PROD_PII_KEY_PATH = $(or $(PII_KEM_PRIVATE_KEY_PATH),$(shell sed -n 's/^PII_KEM_PRIVATE_KEY_PATH=//p' .env 2>/dev/null | tail -n1),$(PROD_PII_KEM_PRIVATE_KEY_PATH))
COMPOSE_PROD := PII_KEM_PRIVATE_KEY_PATH=$(PROD_PII_KEY_PATH) $(COMPOSE_PROD)
# The server Ed25519 key that signs station configs (and later receipts):
# outside the checkout in production too, same rules as the PII key.
PROD_BUNDLE_SERVER_SIGNING_KEY_PATH ?= /data/digitva-secrets/bundle_server_signing_key
PROD_BUNDLE_KEY_PATH = $(or $(BUNDLE_SERVER_SIGNING_KEY_PATH),$(shell sed -n 's/^BUNDLE_SERVER_SIGNING_KEY_PATH=//p' .env 2>/dev/null | tail -n1),$(PROD_BUNDLE_SERVER_SIGNING_KEY_PATH))
COMPOSE_PROD := BUNDLE_SERVER_SIGNING_KEY_PATH=$(PROD_BUNDLE_KEY_PATH) $(COMPOSE_PROD)
APP_SERVICE  = minerva_app_service
# Servers run CI-built images (docs/policy/server-builds.md): the images
# overlay swaps build: for image: ...:$DIGITVA_IMAGE_TAG (set in .env).
COMPOSE_PROD_IMAGES = $(COMPOSE_PROD) -f docker-compose.images.yml
COMPOSE_HMR = docker compose -f docker-compose.yml -f docker-compose.override.yml -f docker-compose.hmr.yml

.PHONY: dev dev-build dev-rebuild dev-down dev-restart \
        dev-hmr dev-hmr-stop \
        prod prod-build prod-rebuild prod-down prod-pull prod-rollback host-logging \
        logs logs-app ps shell \
        migrate db-head test test-parallel test-projects \
        restart-celery backup-db ensure-secrets ensure-secrets-prod help collect-plus-local

.DEFAULT_GOAL := help

# ---------------------------------------------------------------------------
# Help
# ---------------------------------------------------------------------------

help:
	@echo "Dev"
	@echo "  make dev             Start dev stack (with override)"
	@echo "  make dev-build       Build (cached) then start dev"
	@echo "  make dev-rebuild     Force full rebuild then start dev"
	@echo "  make dev-down        Stop dev stack"
	@echo "  make dev-restart     Restart app service only"
	@echo "  make dev-hmr         Start local Expo web HMR in Docker (same-origin 8051)"
	@echo "  make dev-hmr-stop    Stop HMR containers and restore ordinary Flask 8051"
	@echo ""
	@echo "Prod"
	@echo "  make prod            Start prod stack from the pinned CI image (no build)"
	@echo "  make prod-pull       Pull the CI image named by DIGITVA_IMAGE_TAG (.env), start prod; never builds"
	@echo "  make prod-rollback TAG=<sha>  Check out <sha>, pin it, pull and start (scripts/deploy-server.sh)"
	@echo "  make prod-build      DEV/EMERGENCY ONLY: build on this host, then start prod"
	@echo "  make prod-rebuild    DEV/EMERGENCY ONLY: forced full build on this host"
	@echo "  make prod-down       Stop prod stack"
	@echo ""
	@echo "Collect Plus"
	@echo "  make collect-plus-local [SRC=git REF=<branch|sha>] [NATIVE=1]  Local verification build of the Collect Plus arm64 APK in Docker (12 GB RAM), or with NATIVE=1 on this Mac with its own tools (faster); NOT for distribution, releases come only from CI"
	@echo ""
	@echo "Logs"
	@echo "  make logs            Tail all container logs"
	@echo "  make logs-app        Tail app logs only"
	@echo ""
	@echo "Operations"
	@echo "  make ps              Show running containers"
	@echo "  make shell           Shell into app container"
	@echo "  make migrate         Run flask db upgrade"
	@echo "  make db-head         Show current and head migration revision"
	@echo "  make test            Run pytest"
	@echo "  make test-parallel   Full suite on 4 xdist workers (TEST_DATABASE_URL=... to pick the DB)"
	@echo "  make check-web       Build the Expo web export into a temp dir (fails if the web bundle breaks)"
	@echo "  make restart-celery  Restart celery worker and beat"
	@echo ""
	@echo "  make ensure-secrets  Add missing CAPTCHA/TOTP/PII keys to .env; DEVELOPMENT key in private/ (dev targets)"
	@echo "  make ensure-secrets-prod  The same for production; private key outside the checkout (prod targets)"
	@echo ""
	@echo "Test data (dev/staging only)"
	@echo "  make test-projects   Seed test projects and accounts, print who sees what"
	@echo ""
	@echo "Database"
	@echo "  make backup-db       Dump DB and .env to ~/dailybackups/"

# ---------------------------------------------------------------------------
# Secrets: append missing login-factor keys to .env; never overwrite existing
# ones. AUTH_FACTOR_ENCRYPTION_KEY encrypts TOTP secrets: back it up with
# .env, since a new key makes every enrolled TOTP unreadable. The PII_* keys
# encrypt personal data: back up .env and the private key file apart from
# the database; losing the private key loses the values.
#
# ensure-secrets (dev targets): the private key is the DEVELOPMENT one, in
# the checkout's git-ignored private/ (every container bind-mounts the
# checkout; beat masks private/). ensure-secrets-prod (prod targets): the key
# lives at PROD_PII_KEY_PATH, an absolute path outside the checkout, owned by
# the deploy user, mode 0600; it refuses a path under the checkout and a key
# file still in private/.
# ---------------------------------------------------------------------------

ensure-secrets: PII_KEY_MODE := dev
ensure-secrets: PII_KEY_FILE := private/pii_kem_private_key
ensure-secrets: BUNDLE_KEY_FILE := $(or $(BUNDLE_SERVER_SIGNING_KEY_PATH),$(shell sed -n 's/^BUNDLE_SERVER_SIGNING_KEY_PATH=//p' .env 2>/dev/null | tail -n1),private/bundle_server_signing_key)
ensure-secrets-prod: PII_KEY_MODE := prod
ensure-secrets-prod: PII_KEY_FILE := $(PROD_PII_KEY_PATH)
ensure-secrets-prod: BUNDLE_KEY_FILE := $(PROD_BUNDLE_KEY_PATH)

ensure-secrets ensure-secrets-prod:
	@test -f .env || { echo "ensure-secrets: .env not found; copy .env.example first" >&2; exit 1; }
	@[ -z "$$(tail -c1 .env)" ] || echo >> .env
	@# Station-config signing key: a base64url 32-byte Ed25519 seed, made once, never overwritten.
	@if [ "$(PII_KEY_MODE)" = prod ]; then \
		case "$(BUNDLE_KEY_FILE)" in */../*|*/./*|*//*) echo "ensure-secrets-prod: BUNDLE_SERVER_SIGNING_KEY_PATH must be a normalised path" >&2; exit 1;; /*) ;; *) echo "ensure-secrets-prod: BUNDLE_SERVER_SIGNING_KEY_PATH must be an absolute path outside the checkout" >&2; exit 1;; esac; \
		case "$(BUNDLE_KEY_FILE)" in "$(CURDIR)"/*) echo "ensure-secrets-prod: $(BUNDLE_KEY_FILE) is inside the checkout; keep the key outside it" >&2; exit 1;; esac; \
	fi; \
	test -f "$(BUNDLE_KEY_FILE)" || { \
		key_dir="$$(dirname "$(BUNDLE_KEY_FILE)")"; mkdir -p "$$key_dir" && \
		{ [ "$(PII_KEY_MODE)" != prod ] || chmod 700 "$$key_dir"; } && (umask 077; openssl rand 32 | openssl base64 -A | tr '+/' '-_' | tr -d '=' > "$(BUNDLE_KEY_FILE)") && \
		echo "ensure-secrets: generated the station-config signing key $(BUNDLE_KEY_FILE) -- back it up; stations pin its public key"; }
	@grep -q '^CAPTCHA_HMAC_KEY=.' .env || { \
		echo "CAPTCHA_HMAC_KEY=$$(openssl rand -hex 32)" >> .env; \
		echo "ensure-secrets: generated CAPTCHA_HMAC_KEY in .env"; }
	@grep -q '^AUTH_FACTOR_ENCRYPTION_KEY=.' .env || { \
		echo "AUTH_FACTOR_ENCRYPTION_KEY=$$(openssl rand -base64 32 | tr '+/' '-_')" >> .env; \
		echo "ensure-secrets: generated AUTH_FACTOR_ENCRYPTION_KEY in .env -- back up .env"; }
	@if [ "$(PII_KEY_MODE)" = prod ]; then \
		case "$(PII_KEY_FILE)" in */../*|*/./*|*//*) echo "ensure-secrets-prod: PII_KEM_PRIVATE_KEY_PATH must be a normalised path (no . or .. parts)" >&2; exit 1;; /*) ;; *) echo "ensure-secrets-prod: PII_KEM_PRIVATE_KEY_PATH must be an absolute path outside the checkout" >&2; exit 1;; esac; \
		case "$(PII_KEY_FILE)" in "$(CURDIR)"/*) echo "ensure-secrets-prod: $(PII_KEY_FILE) is inside the checkout, which every container mounts; keep the key outside it" >&2; exit 1;; esac; \
		test ! -e private/pii_kem_private_key || { echo "ensure-secrets-prod: private/pii_kem_private_key is still in the checkout; move it to $(PII_KEY_FILE) (mode 0600) and delete the copy" >&2; exit 1; }; \
	else \
		key_path="$${PII_KEM_PRIVATE_KEY_PATH:-$$(sed -n 's/^PII_KEM_PRIVATE_KEY_PATH=//p' .env | tail -n1)}"; \
		echo "ensure-secrets: DEVELOPMENT key file $${key_path:-$(PII_KEY_FILE)} (production uses make ensure-secrets-prod, key outside the checkout)"; \
	fi
	@key_file="$(PII_KEY_FILE)"; \
	if [ "$(PII_KEY_MODE)" = dev ]; then key_file="$${PII_KEM_PRIVATE_KEY_PATH:-$$(sed -n 's/^PII_KEM_PRIVATE_KEY_PATH=//p' .env | tail -n1)}"; key_file="$${key_file:-$(PII_KEY_FILE)}"; fi; \
	if grep -q '^PII_KEM_PUBLIC_KEY=.' .env; then \
		test -f "$$key_file" || { echo "ensure-secrets: PII_KEM_PUBLIC_KEY is set in .env but the private key file $$key_file is missing; restore it (a key pair is never regenerated)" >&2; exit 1; }; \
		grep -q '^PII_BLIND_INDEX_KEY=.' .env || { \
			echo "PII_BLIND_INDEX_KEY=$$(openssl rand -hex 32)" >> .env; \
			echo "ensure-secrets: generated PII_BLIND_INDEX_KEY in .env -- back up .env"; }; \
	elif [ "$(PII_KEY_MODE)" = prod ]; then \
		test ! -e "$$key_file" || { echo "ensure-secrets-prod: $$key_file exists but .env has no PII_KEM_PUBLIC_KEY; restore .env or remove the file" >&2; exit 1; }; \
		key_dir="$$(dirname "$$key_file")"; mkdir -p "$$key_dir" && chmod 700 "$$key_dir" && \
		PII_KEM_PRIVATE_KEY_PATH=./Makefile BUNDLE_SERVER_SIGNING_KEY_PATH=./Makefile $(COMPOSE) run --rm --no-deps --user "$$(id -u):$$(id -g)" \
			-v "$$key_dir:/pii-secret" --entrypoint python minerva_app_service \
			scripts/generate_pii_keys.py --private-file "/pii-secret/$$(basename "$$key_file")" --env-file .env; \
	else \
		test ! -e private/pii_kem_private_key || { echo "ensure-secrets: private/pii_kem_private_key exists but .env has no PII_KEM_PUBLIC_KEY; restore .env or remove the file" >&2; exit 1; }; \
		mkdir -p private && PII_KEM_PRIVATE_KEY_PATH=./Makefile BUNDLE_SERVER_SIGNING_KEY_PATH=./Makefile $(COMPOSE) run --rm --no-deps --entrypoint python minerva_app_service \
			scripts/generate_pii_keys.py --private-file private/pii_kem_private_key --env-file .env; \
	fi

# ---------------------------------------------------------------------------
# Dev (uses docker-compose.yml + docker-compose.override.yml)
# ---------------------------------------------------------------------------

dev: ensure-secrets
	$(COMPOSE) up -d

dev-build: ensure-secrets
	$(COMPOSE) build && $(COMPOSE) up -d

dev-rebuild: ensure-secrets
	$(COMPOSE) build --no-cache && $(COMPOSE) up -d

dev-down:
	$(COMPOSE) down

dev-restart:
	$(COMPOSE) restart $(APP_SERVICE)

# Local-only Expo web HMR. Validate the complete file set before creating or
# recreating containers; this never builds an Expo export or an APK.
dev-hmr: ensure-secrets
	$(COMPOSE_HMR) config --quiet
	$(COMPOSE_HMR) --profile icd11 up -d
	# Recreate only the proxy so changes to its bind-mounted nginx file take effect.
	$(COMPOSE_HMR) up -d --no-deps --force-recreate digitva_hmr_ingress

# Stop only the HMR services, then let the ordinary dev Compose definition
# recreate Flask with its direct localhost:8051 binding. Volumes are retained.
dev-hmr-stop:
	$(COMPOSE_HMR) stop digitva_hmr_ingress digitva_web_hmr
	$(COMPOSE) up -d $(APP_SERVICE)

# ---------------------------------------------------------------------------
# Prod (docker-compose.yml, no dev override; + external-db overlay on split hosts)
# ---------------------------------------------------------------------------

prod: ensure-secrets-prod
	$(COMPOSE_PROD_IMAGES) up -d --no-build

# Servers deploy with scripts/deploy-server.sh -> prod-pull. No build, no
# build cache. Rollback re-runs the same script on an older sha.
# After `up -d` (old containers were removed while the log shipping ran, so
# their last lines were read), host-logging restarts the shipping and reads
# every container this `up -d` created from byte 0, so none starts at an
# offset a removed container left (docs/current-state/split-production-deploy.md,
# "Container logs"). A failed `up -d` still fails the target. `date -d` is GNU
# date: prod-pull runs only on the Ubuntu servers, not on macOS.
prod-pull: ensure-secrets-prod
	$(COMPOSE_PROD_IMAGES) pull
	since=$$(date -u -d '-5 sec' +%Y-%m-%dT%H:%M:%S) && \
	$(COMPOSE_PROD_IMAGES) up -d --no-build && \
	{ $(HOST_LOGGING) --reread-since "$$since" || echo "$(HOST_LOGGING_WARNING)" >&2; }

# Host side of the container logs (docs/policy/server-log-retention.md): an
# rsyslog that tails the containers' json-file logs. Never fails the deploy;
# a failure stops only the shipping.
HOST_LOGGING = sudo -n bash scripts/install-host-logging.sh
HOST_LOGGING_WARNING = WARNING: host log shipping setup failed (scripts/install-host-logging.sh); containers are unaffected
host-logging:
	@$(HOST_LOGGING) || echo "$(HOST_LOGGING_WARNING)" >&2

prod-rollback:
	@test -n "$(TAG)" || { echo "usage: make prod-rollback TAG=<full git sha>" >&2; exit 1; }
	SKIP_BACKUP=1 scripts/deploy-server.sh "$(TAG)"

# DEV/EMERGENCY ONLY: builds on this host (a build filled the 29 GB staging
# disk, 2026-10-23). Servers use prod-pull; the policy forbids server builds.
prod-build: ensure-secrets-prod
	$(COMPOSE_PROD) build && $(COMPOSE_PROD) up -d

prod-rebuild: ensure-secrets-prod
	$(COMPOSE_PROD) build --no-cache && $(COMPOSE_PROD) up -d

prod-down:
	$(COMPOSE_PROD) down

# ---------------------------------------------------------------------------
# Logs
# ---------------------------------------------------------------------------

logs:
	$(COMPOSE) logs -f

logs-app:
	$(COMPOSE) logs -f $(APP_SERVICE)

# ---------------------------------------------------------------------------
# Operations
# ---------------------------------------------------------------------------

ps:
	$(COMPOSE) ps

shell:
	$(COMPOSE) exec $(APP_SERVICE) bash

migrate:
	$(COMPOSE) exec $(APP_SERVICE) uv run flask db upgrade

db-head:
	$(COMPOSE) exec $(APP_SERVICE) uv run flask db current
	$(COMPOSE) exec $(APP_SERVICE) uv run flask db heads

test:
	$(COMPOSE) exec $(APP_SERVICE) uv run pytest

# Each worker uses <test db>_gw0.. (docs/policy/test-harness.md).
test-parallel:
	$(COMPOSE) exec -T $(if $(TEST_DATABASE_URL),-e TEST_DATABASE_URL=$(TEST_DATABASE_URL)) $(APP_SERVICE) \
		uv run --no-sync python -m pytest tests -q -p no:cacheprovider -n 4 --ignore=tests/migrations
	# Migration tests upgrade/downgrade one shared schema; under xdist a worker dies and its queued tests silently never run (digitva-rd0u).
	$(COMPOSE) exec -T $(if $(TEST_DATABASE_URL),-e TEST_DATABASE_URL=$(TEST_DATABASE_URL)) $(APP_SERVICE) \
		uv run --no-sync python -m pytest tests/migrations -q -p no:cacheprovider

# Test and check runs: full output in logs/test-runs/, a report of at most 12 lines
# on stdout (scripts/run-check.sh). check-py needs TEST_DB=<your test db>; ARGS
# passes extra args (check-py with ARGS runs a targeted pytest instead of the full
# suite). The full check-py runs tests/migrations under xdist too (-n PYTEST_WORKERS, default 8);
# run-check.sh fails it if a worker dies or fewer tests ran than were collected.
.PHONY: check-py check-jest check-tsc check-vitest check-e2e check-cargo check-ruff check-bundle check-fast check-all
check-py:     ; @scripts/run-check.sh pytest $(ARGS)
check-jest:   ; @scripts/run-check.sh jest $(ARGS)
check-tsc:    ; @scripts/run-check.sh tsc $(ARGS)
check-vitest: ; @scripts/run-check.sh vitest $(ARGS)
check-e2e:    ; @scripts/run-check.sh e2e $(ARGS)
check-cargo:  ; @scripts/run-check.sh cargo $(ARGS)
check-ruff:   ; @scripts/run-check.sh ruff $(ARGS)
check-bundle: ; @scripts/run-check.sh check-web
# check-fast takes minutes; check-all adds the ~12-minute backend suite. Run them
# with make -k to see every result, never -j: vitest must run before pytest (it is
# load-sensitive) and neither preflight sees the other.
check-fast: check-ruff check-tsc check-jest check-vitest check-bundle
check-all: check-fast check-cargo check-py

# Every step to the Collect Plus arm64 APK in a pinned amd64 container (scripts/collect-plus-local/run.sh): default the working tree,
# SRC=git REF=<branch|sha> a clean clone. NATIVE=1 builds on this Mac with its own toolchains instead of the container.
# DRY_RUN=1 prepares inputs only, SKIP_CHECKS=1 skips tests. Debug-signed, local use only.
collect-plus-local:
	SRC="$(SRC)" REF="$(REF)" NATIVE="$(NATIVE)" DRY_RUN="$(DRY_RUN)" SKIP_CHECKS="$(SKIP_CHECKS)" scripts/collect-plus-local/run.sh

# Jest mocks native-only modules, so only a real export proves the web bundle
# still builds (a phone-only import once broke it). Writes to a temp dir, never
# to dist/, which dev serves. The pre-commit hook runs it for mobile/vendor changes.
.PHONY: check-web
check-web:
	@out=$$(mktemp -d); cd mobile/digitva-collect && npx expo export --platform web --output-dir "$$out" >"$$out.log" 2>&1; \
	status=$$?; if [ $$status -ne 0 ]; then grep -E "rror|Unable to resolve" "$$out.log" | head -20; fi; \
	rm -rf "$$out" "$$out.log"; exit $$status

# Local-only Maestro e2e suite on the Android emulator (never CI, never a real phone).
# The script creates the e2e users, enrols them, runs every flow in
# mobile/digitva-collect/.maestro/flows, then deletes the phone profiles and tears the
# users down. Secrets stay in its environment; see mobile/digitva-collect/.maestro/README.md.
# Optional: make maestro-android FLOWS="10-consent 30-media" to run a subset.
.PHONY: maestro-android
maestro-android:
	mobile/digitva-collect/.maestro/run-suite.sh $(FLOWS)

# Seeds TST001 (organization, pick-and-choose) and its accounts, then lists the
# classical (sites) projects already in the DB. Idempotent. The seed itself
# refuses a non-debug app; this target does not weaken that guard. It never
# resets the schema: scripts/restore-test-db.sh does, so run it by hand for
# the classical test dataset (private/test_data.sql).
test-projects:
	$(COMPOSE) exec -T $(APP_SERVICE) uv run --no-sync flask db upgrade
	$(COMPOSE) exec -T $(APP_SERVICE) uv run --no-sync flask seed test-project
	@echo ""
	@echo "Login http://localhost:8051/   password Aiims@123 (dev only)"
	@echo "  test.all@digitva.com       ONE login: report deaths, review, code, supervise"
	@echo "                             TST001 organization + pick_and_choose; SADEMO classical + random allocation"
	@echo "  testadmin@digitva.com      Admin@123, admin and project PI"
	@echo "  test.mo.dh01@digitva.com   coder, TST001 (pick_and_choose)"
	@echo "  test.rev.dh01@digitva.com  reviewer, TST001"
	@echo "  test.anm.sc01@digitva.com  death reporter, TST001"
	@echo "  test.cho.sc01@digitva.com  interviewer, TST001 (more: docs/current-state/test-project-tst001.md)"
	@echo ""
	@echo "Classical (sites) projects with active coders in this DB (project, intake mode, coders):"
	@$(COMPOSE) exec -T minerva_db_service sh -c 'psql -U "$$POSTGRES_USER" -d "$$POSTGRES_DB" -At -F "  " -c "select p.project_id, p.coding_intake_mode, count(distinct g.user_id) from va_user_access_grants g left join va_project_sites s on s.project_site_id = g.project_site_id join va_project_master p on p.project_id = coalesce(g.project_id, s.project_id) where g.role = '"'"'coder'"'"' and g.grant_status = '"'"'active'"'"' and p.project_structure_mode = '"'"'sites'"'"' group by 1, 2 order by 1"'
	@echo "No classical coders? ./scripts/restore-test-db.sh loads the classical dataset (resets the schema)."

restart-celery:
	$(COMPOSE) restart minerva_celery_worker minerva_jobs_worker minerva_celery_beat

# ---------------------------------------------------------------------------
# Database
# ---------------------------------------------------------------------------

backup-db:
	./scripts/manual-db-dump.sh
