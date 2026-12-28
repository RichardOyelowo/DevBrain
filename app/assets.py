"""One CSS file per deploy.

main.css imports twenty small files. Browsers and the CDN cache each of them
for hours, so after a deploy a page could load the new main.css with stale
imports. This module inlines the imports at startup and serves the result at
a URL that contains a hash of its content, so a change in any file changes
the URL and nothing stale is ever reused.
"""
import hashlib
import re
from pathlib import Path

from flask import Response, url_for

IMPORT = re.compile(r"""@import\s+url\(\s*["']?([^"')]+)["']?\s*\)\s*;""")


def _inline(path: Path, seen: set) -> str:
    path = path.resolve()
    if path in seen:
        return ""
    seen.add(path)
    text = path.read_text(encoding="utf-8")

    def replace(match):
        target = match.group(1)
        if target.startswith(("http:", "https:", "//")):
            return match.group(0)
        return _inline(path.parent / target, seen)

    return IMPORT.sub(replace, text)


def build_bundle(static_folder) -> tuple[str, str]:
    css = _inline(Path(static_folder) / "css" / "main.css", set())
    return css, hashlib.sha1(css.encode("utf-8")).hexdigest()[:12]


def register(app):
    app.extensions["css_bundle"] = build_bundle(app.static_folder)

    def current():
        if app.debug:
            app.extensions["css_bundle"] = build_bundle(app.static_folder)
        return app.extensions["css_bundle"]

    @app.get("/assets/<version>/app.css")
    def css_bundle(version):
        css, live = current()
        response = Response(css, mimetype="text/css")
        if version == live:
            response.headers["Cache-Control"] = "public, max-age=31536000, immutable"
        else:
            response.headers["Cache-Control"] = "no-cache"
        return response

    @app.context_processor
    def inject_css_bundle():
        return {"css_bundle_url": url_for("css_bundle", version=current()[1])}
