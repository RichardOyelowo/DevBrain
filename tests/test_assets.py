import re

from tests.base import DevBrainTestCase


class CssBundleTests(DevBrainTestCase):
    def bundle_url(self):
        html = self.client.get("/").get_data(as_text=True)
        match = re.search(r'href="(/assets/[0-9a-f]{12}/app\.css)"', html)
        self.assertIsNotNone(match, "layout should link the hashed bundle")
        return match.group(1)

    def test_bundle_inlines_every_import(self):
        response = self.client.get(self.bundle_url())
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.mimetype.startswith("text/css"))
        css = response.get_data(as_text=True)
        self.assertNotIn("@import", css)
        self.assertIn("--db-bg-base", css)
        self.assertIn(".db-btn", css)
        self.assertIn(".hero {", css)
        self.assertIn("immutable", response.headers["Cache-Control"])

    def test_old_bundle_url_still_serves_but_is_not_cached(self):
        response = self.client.get("/assets/000000000000/app.css")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.headers["Cache-Control"], "no-cache")
