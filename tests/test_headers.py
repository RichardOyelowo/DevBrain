from tests.base import DevBrainTestCase


class SecurityHeadersTests(DevBrainTestCase):
    def test_every_response_carries_the_security_headers(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.headers["X-Content-Type-Options"], "nosniff")
        self.assertEqual(response.headers["X-Frame-Options"], "DENY")
        self.assertEqual(response.headers["Referrer-Policy"], "strict-origin-when-cross-origin")
        self.assertIn("camera=()", response.headers["Permissions-Policy"])

    def test_hsts_only_when_the_request_came_over_https(self):
        # The test client follows PREFERRED_URL_SCHEME, which is https.
        secure = self.client.get("/")
        self.assertIn("max-age=31536000", secure.headers["Strict-Transport-Security"])

        plain = self.client.get("/", base_url="http://localhost/")
        self.assertNotIn("Strict-Transport-Security", plain.headers)

        forwarded = self.client.get("/", base_url="http://localhost/", headers={"X-Forwarded-Proto": "https"})
        self.assertIn("max-age=31536000", forwarded.headers["Strict-Transport-Security"])

    def test_unknown_page_renders_the_error_template(self):
        response = self.client.get("/no-such-page")
        self.assertEqual(response.status_code, 404)
        self.assertIn(b"No page at that address", response.data)
        self.assertEqual(response.headers["X-Frame-Options"], "DENY")
