"""Every contextual help entry must link to a help page that exists."""

from app.routes import help as help_routes
from app.services.contextual_help_service import CONTEXTUAL_HELP_PAGES
from tests.base import BaseTestCase


def _resolves(slug: str) -> bool:
    if slug.startswith("/help/docs/"):
        return slug.rsplit("/", 1)[1] in {d[0] for d in help_routes.ENGINEERING_DOCS}
    return slug.startswith("/help/") and slug[len("/help/"):] in {
        p[0] for p in help_routes.HELP_PAGES
    }


class ContextualHelpSlugTests(BaseTestCase):
    def test_every_contextual_help_slug_is_a_registered_page(self):
        self.assertTrue(CONTEXTUAL_HELP_PAGES)
        bad = {
            key: entry["help_slug"]
            for key, entry in CONTEXTUAL_HELP_PAGES.items()
            if not _resolves(entry["help_slug"])
        }
        self.assertEqual(bad, {})
