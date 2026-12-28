# Frontend Structure

DevBrain renders pages with Flask and Jinja. Templates live in `app/templates`. Styles and browser behavior live in `app/static`. There is no package manager or frontend build command.

## Templates

`app/templates/layout.html` owns the shared page shell, navigation, flashes, and static asset links. Public pages use the marketing header. Signed-in pages use the app sidebar. Admin navigation is shown only to admins, while `@admin_required` protects the routes themselves.

Shared Jinja helpers live in `app/templates/components/macros.html`. Page templates should extend the layout and use route names from the existing Flask blueprints.

## CSS

`app/static/css/main.css` is the stylesheet entry point. It imports design tokens, base styles, layout, components, utilities, page styles, and compatibility rules from `legacy/shim.css`.

Keep styles close to their purpose:

- `tokens/`: colours, spacing, type, radii, motion and z-index. `colors.css` holds the light palette in `:root` and a dark block under `prefers-color-scheme: dark` that redefines the same names. No raw colour values belong anywhere else.
- `layout/`: page shell, header, sidebar, footer, and grid
- `components/`: buttons, inputs, panels, tables, badges, alerts, code blocks
- `pages/`: `marketing.css` for the public pages, `app.css` for signed-in pages
- `legacy/shim.css`: old class names that remain in `quiz.html`, which no route renders

The older `base.css`, `layout.css`, `components.css`, and `pages.css` files are compatibility imports. New page styles belong under `pages/`.

### Design rules

- Paper background, ink text, navy for links and the primary action, one amber rule under a page title. Semantic colours for success, warning and danger only.
- Newsreader for headings (`--db-font-display`), Schibsted Grotesk for text, JetBrains Mono for code and small counters.
- A section opens with a rule (`.db-panel`), not a card. `.db-card` is a hairline box for small bounded things. Figures go in ruled rows (`.metric-grid`, `.facts`, `.score-panel`).
- No gradients, glows, blur, drop shadows or hover lifts. Hover and selection change a border colour or a background tint.
- Buttons and inputs are at least 44px tall. Corner radii are 2px to 4px.
- Icons are limited to navigation and the menu button. Content does not get decorative icons.

## JavaScript

`app/static/js/app.js` handles mobile navigation, icon setup, and answer selection in the quiz form. Quiz answers are submitted with the form. The server checks ownership, answer state, and selected options.

Keep DOM text updates safe. If a new feature needs server data, add a server-rendered value or a focused API route with normal authentication and response checks.

## External assets

The layout loads Google Fonts and Lucide from their public CDNs. The app itself has no frontend dependency install or compile step.
