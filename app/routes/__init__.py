from app.routes.va_main import va_main
from app.routes.va_auth import va_auth
from app.routes.coding import coding
from app.routes.reviewing import reviewing
from app.routes.sitepi import sitepi
from app.routes.va_form import va_form
from app.routes.admin import admin
from app.routes.data_management import data_management
from app.routes.health import health
from app.routes.public_pages import public_pages
from app.routes.profile import profile
from app.routes.api import api_v1
from app.routes.help import help_bp
from app.routes.intake import intake
from app.routes.area import area
from app.routes.people_roles_page import people_roles_page
from app.routes.translation_suggestions_page import translation_suggestions_page
from app.routes.training_demo import training_demo
from app.routes.icd11_client_api import bp as icd11_client_api
# Extends the `admin` blueprint in place (like app/routes/admin_organization.py);
# imported here so its rules are registered before the blueprint is.
from app.routes import admin_translations  # noqa: F401
from app.routes import admin_ui_strings  # noqa: F401
from app.routes import translator_workbench  # noqa: F401
from app.routes import admin_va_definitions  # noqa: F401
from app.routes import admin_coding_search_telemetry  # noqa: F401
from app.routes import admin_devices  # noqa: F401
from app.routes import admin_icd11_clients  # noqa: F401
from app.routes import admin_xlsform  # noqa: F401
# Extends the `data_management` blueprint in place, the same way.
from app.routes import ai_questions  # noqa: F401


def register_blueprints(app):
    app.register_blueprint(health)
    app.register_blueprint(public_pages)
    app.register_blueprint(va_main)
    app.register_blueprint(va_auth, url_prefix="/vaauth")
    app.register_blueprint(profile, url_prefix="/profile")
    app.register_blueprint(coding, url_prefix="/coding")
    app.register_blueprint(reviewing, url_prefix="/reviewing")
    app.register_blueprint(sitepi, url_prefix="/sitepi")
    app.register_blueprint(va_form, url_prefix="/vaform")
    app.register_blueprint(admin, url_prefix="/admin")
    app.register_blueprint(data_management, url_prefix="/data-management")
    app.register_blueprint(api_v1, url_prefix="/api/v1")
    app.register_blueprint(help_bp)
    app.register_blueprint(intake, url_prefix="/intake")
    app.register_blueprint(area, url_prefix="/area")
    app.register_blueprint(people_roles_page)
    app.register_blueprint(translation_suggestions_page)
    app.register_blueprint(training_demo)
    app.register_blueprint(icd11_client_api, url_prefix="/api/icd11-client/v1")
