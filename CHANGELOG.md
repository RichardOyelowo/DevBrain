# Changelog

This file records the notable changes in each existing release and the work prepared for the next release. Existing tag names and dates are kept as they appear in Git. The tags are not in semantic version order: `v0.1-public` was created after `v1.0.1`.

## v2.1.1 - 2026-12-28

### Fixed

- After the 2.1.0 deploy, browsers and the CDN kept the old imported stylesheets for up to four hours (`max-age=14400`) while serving the new templates, so pages rendered as new HTML with the old styles. The app now inlines `main.css` and its imports at startup and serves one file at `/assets/<content hash>/app.css`, cached for a year. Any CSS change changes the URL.

## v2.1.0 - 2026-12-28

### Changed

- Frontend rebuilt on a paper and ink palette: Newsreader for headings, Schibsted Grotesk for text, JetBrains Mono for code. Light by default, dark through `prefers-color-scheme`. Every colour lives in `app/static/css/tokens/colors.css`.
- Gradients, glows, blurred headers, drop shadows and hover lifts removed. Sections open with a rule instead of sitting in a card. Figures sit in ruled rows.
- Home, About and Plans pages rewritten: a real sample question in the hero, a facts row, numbered steps, plans as rows, questions as a definition list. The invented dashboard preview and sample statistics are gone.
- Dashboard figures row drops the Strongest and Weakest entries, which repeat the Next session list. Streak reads "1 day" when it is one.
- Quiz setup quota reads as a sentence instead of a box. History grading scale reads as a sentence.
- Logo images dropped from the header and sidebar in favour of the wordmark.

### Added

- Security headers on every response: `X-Content-Type-Options`, `X-Frame-Options`, `Referrer-Policy`, `Permissions-Policy`, and `Strict-Transport-Security` on HTTPS requests.
- 404 and 500 pages rendered from `error.html` inside the normal layout. The 500 handler rolls the session back first.
- `tests/test_headers.py`.

### Fixed

- Elements with the `hidden` attribute, such as the quiz Next button before an answer, were shown because the button class set `display`. A base rule now honours `hidden`.

## v2.0.1 - 2026-12-28

### Changed

- CI runs a second job against Postgres 16: it creates the Supabase roles the RLS policies reference, applies, reverts, and reapplies every migration on an empty database, checks that the catalog seed is idempotent, and runs the suite. The SQLite job stays for speed.
- The one SQLite-only test (legacy schema patching) skips itself on other databases.
- README: CI badge and a description of the two test jobs.

## v2.0.0 - 2026-10-18

### Added

- New responsive design system and shared page components for marketing, account, quiz, review, history, profile, and admin pages.
- Free, Pro, and Unlimited plan quotas. Pro allows 50 quizzes per week. Unlimited has no quiz limit.
- Authentication rate limits, CSRF checks on protected admin actions, POST-only logout, stronger session validation, and password reset invalidation after password changes.
- User plan storage and migrations, including checks for normalized duplicate email addresses in legacy data.
- Setup, deployment, plans, and product guides updated to match the current application.
- `psycopg[binary]` for PostgreSQL URLs using psycopg 3.

### Changed

- Reworked marketing and application pages to use the shared design system and navigation.
- Updated page typography tokens to improve readability across the site.
- Avoided loading dashboard catalog counts when the dashboard does not use them.
- Added SQLAlchemy connection health and recycle settings.

### Fixed

- Tightened quiz and admin route permissions and authentication edge cases.
- Hardened plan migrations and email normalization checks.
- Corrected frontend regression expectations and PostgreSQL driver setup.

## v0.1-public - 2026-05-25

### Added

- Queued password reset emails and a full project README with database tables and initial data guidance.
- Row-level security support for Supabase PostgreSQL.

### Changed

- Added and updated runtime dependencies and Railway startup configuration.
- Set a timeout for password reset email requests and reorganized backend imports.
- Ignored local question packs.

### Fixed

- Corrected the password reset flow and a Flask form placeholder mismatch.

## v1.0.1 - 2026-05-02

### Added

- PostgreSQL-backed application setup, SQLAlchemy models, and starter data.
- User account and authentication routes, quiz handling, question management, and admin routes.
- User dashboard metrics, profile page, quiz review, and administration pages for managing questions.
- Initial automated test suite and CI workflow.

### Changed

- Replaced the initial SQLite application storage with PostgreSQL.
- Added the first full application templates, static assets, theme images, and Gunicorn configuration.
- Added the initial deployment setup and license.

## v0.0.1 - 2026-03-27

### Added

- Initial public application release with user registration, login, quiz sessions, scoring, and answer history.
- Question API integration, Redis-backed sessions, application layouts, and deployment setup.

### Changed

- Established the first Flask application structure and core quiz flow.
