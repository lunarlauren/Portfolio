# Lauren Leven — design portfolio

A lightweight portfolio of product UX, visual design, and illustration. The production-facing static site is in **`public/`** and is configured as a Cloudflare Worker with static assets. The obsolete root-level prototype files were removed on October 27, 2026 to prevent accidental edits to a non-deployed version. **All website changes belong in `public/`**.

> **Designer quick guide:** See [docs/DESIGNER_GUIDE.md](docs/DESIGNER_GUIDE.md) for a short edit map, theme guidance, and accessibility checks.
> **Developer handoff:** See [docs/HANDOFF.md](docs/HANDOFF.md) for detailed file ownership, UX evidence boundaries, and validation notes.

## CSS typography ownership

Shared heading hover/focus behavior and reduced-motion support live in `public/components/foundations.css` under **DISPLAY HEADING INTERACTIONS**. Base section-heading spacing and default status-dot color also live there. Hero headline, paragraph and CTA colors belong in `public/components/homepage-base.css`; header wordmark and navigation hover styles belong in `public/components/navigation.css`; case-study headline defaults belong in `public/components/case-study-base.css`. To change a heading's size, use its section's component stylesheet instead of adding an override to `public/styles.css`. The default Newsreader variation is already `normal`; do not add a duplicate baseline declaration. The `docs/HANDOFF.md` file remains the detailed editing guide.

## Source of truth

- **Live site:** `https://portfolio.bertinoln.workers.dev/`
- **Deployment configuration:** `wrangler.jsonc` → `assets.directory: ./public`
- **Website entry point:** `public/index.html` (not a root-level HTML file)
- **Case-study layout and tabs:** `public/components/case-study.css` and `public/components/case-study.js`; the mobile chapter strip intentionally has no fade mask
- **Validation:** run `node scripts/check-content.mjs` before merging or deploying. This does not replace browser testing.
- **Do not recreate root-level website files.** Historical versions remain recoverable in Git history.

## Hoylu website concept (`/hoylu/`)

`public/hoylu/` is a separate, self-contained workspace for a new Hoylu website concept. It has its own `index.html`, `styles.css` and `script.js` and loads **no** portfolio stylesheets or scripts, so changes there cannot affect the portfolio (and vice versa). It is marked `noindex` and is intentionally left out of `sitemap.xml`; keep the "website concept by Laur3n · not the official Hoylu site" note (under the hero buttons and in the footer) while it lives on laur3n.net. It is unrelated to the `/ux/case-studies/hoylu/` case-study routes.

The page is one scrolling story: a drawing of a construction site stays pinned while seven chapters scroll past, and each chapter changes what the drawing shows. Each file opens with a guide to itself.

| To change… | Edit |
| --- | --- |
| The words | `public/hoylu/index.html` (the outline is in the comment at its top) |
| Colours, type, layout, what each chapter shows in the drawing | `public/hoylu/styles.css` (numbered contents at the top; chapters are in §11) |
| Camera framing, labels, card layouts per chapter | `CHAPTERS` at the top of `public/hoylu/script.js` |
| The drawing itself | `scripts/hoylu-site.py`, then run `python3 scripts/hoylu-site.py` from the repo root (it rewrites the `svg.site` in `index.html`; don't edit that SVG by hand) |

After an edit, bump the `?v=` on the CSS and JS links in `index.html` so browsers fetch the new files.

**Hoylu concept versions.** Every version is self-contained under `public/<slug>/` (its own page, styles, script, fonts and `img/machines.svg`), noindex, and opens with a draft bar whose version dropdown is written by `python3 scripts/hoylu-versions.py` (edit `VERSIONS` there to add one). `worker.js` redirects `/hoyluvN` to `/hoyluvN/` and sends noindex headers for every `/hoylu…/` path; `/hoylu2` redirects to `/hoyluv2/`.

| Version | What it is | Drawing generator |
| --- | --- | --- |
| `/hoylu/` V1 | The original scroll story | `scripts/hoylu-site.py` |
| `/hoyluv2/` V2 | V1's story across the whole project lifecycle (Marius's customer journey): new pre-design, schematic, tender, detailed design + GC bid and handover chapters around V1's six, which keep their words | `scripts/hoyluv2-site.py` (imports V1's) |
| `/hoyluv3/` V3 | The homepage brief: hero, ten-chapter journey, product showcase (screenshot placeholders), customers, teams, integrations, FAQ, closing | `scripts/hoyluv3-site.py` (imports V2's) |
| `/hoyluv4/` V4 | V1 word for word plus section#lifecycle, "One project. Every phase." | `scripts/hoyluv4-site.py` (phase pictures only) |
| `/hoyluv5/` V5 | Playground, improved by an hourly scheduled task; see `public/hoyluv5/CHANGELOG.md` | `scripts/hoyluv5-site.py` |

In V2, V3 and V5, script.js `SCENES` maps each chapter to a state of the shared drawing (styles.css §11 and §16); a chapter with two scenes plays them in turn rather than asking for a second scroll. Scroll snapping is off in these versions. Claims on V3/V5 were checked against hoylu.com in Dec 2026 (customer stories, integrations page, solution pages); don't add claims that aren't published there.

## Siren reef game (`/sirenreef/`)

`public/sirenreef/` is a self-contained browser game (left thumb swims, right thumb looks, Sing and Dive buttons). `index.html` holds the page, styles and game code; `three.min.js` is the 3D library (three.js r149). It loads no portfolio styles or scripts. Yunoire's hips are a small edge-loop cage (`ROWS`); her head, torso, arms (`FACE`) and hands (`HAND`) are reshaped from the MakeHuman base mesh (CC0), with ears (`ears`) and proportions traced from her character sheet. The tail (`drawTail`) and hair (`drawHair`) are simulated. Difficulty lives in `rules` and movement speeds in `TUNE`, both near the top of the script.

Build sources, checks and changelog: `tools/siren-reef/`.

## SEAFOAM game (/playseafoam/)

See [SEAFOAM developer handoff](docs/SEAFOAM_DEVELOPER_GUIDE.md) for the source map, local setup, story and save contracts, and QA checklist. Run `node scripts/check-seafoam.mjs` for the game-specific structural checks.

## Project map

- `public/index.html` — page structure, header, hero, contact and theme toggle.
- `public/content.js` — company/project data, UX case-study writing, image briefs and galleries.
- `public/script.js` — project index, archive facts, routing and homepage interactions. Case-study rendering lives in `public/components/case-study.js`; evidence helpers live in `public/components/project-content.js`.
- `public/styles.css` — remaining **legacy** overrides only; do not add new global behavior here. Colors, focus rings, touch feedback, reduced motion, and forced-colors rules are in `public/components/foundations.css`. Section-specific styling belongs in its component file.
- `public/LL logo.svg` and `public/laurenlevenportfolioheroportrait.png` — current brand and portrait assets.
- `wrangler.jsonc` — Worker configuration; `assets.directory` points to `./public`.
- `scripts/check-content.mjs` — dependency-free content and JavaScript smoke checks.

### CSS accessibility ownership (October 30, 2026)

For beginners: `@media` means “apply these rules only when the condition matches.” In `public/components/foundations.css`, `prefers-reduced-motion` avoids unnecessary animation, `pointer:coarse` provides touch feedback, `forced-colors` preserves borders when Windows overrides colors, and `prefers-contrast` strengthens secondary text. These settings are global and should **not** be copied into `styles.css`. The shared `button,a {touch-action:manipulation}` rule already covers the links and buttons in the touch-feedback list.

When editing, keep the reduced-motion pressed-state rule **after** the touch pressed-state rule so the visitor's motion preference wins. Check desktop/mobile, both themes, keyboard Tab focus, forced colors, and reduced motion in a real browser before deployment. Source tests alone cannot confirm visual equivalence.

### UX evidence and illustration handoff (October 26, 2026)

Case-study text distinguishes documented contributions, design rationale, and verified delivery from unverified research or outcomes. **Hoylu Mobile Insights is a shipped UX/UI contribution**, even though its planned portfolio illustrations are not screenshots of the shipped product. The Connected Planning, Mobile Insights, Campaigns & Events, Motion & Storytelling, Customizable Patient Portal, and AI-Assisted IOL Planning image briefs are explicitly **ILLUSTRATIVE**. These are proposed portfolio visuals, not source screenshots, event photographs, validated iterations, production architecture, or clinical UI. Navigator and Stateroom TV instead request **approved real product screens**; do not fabricate those assets. Replace these placeholders only with approved artifacts, and update the accompanying claims only when their provenance is documented. The chapter heading **Process & design rationale** intentionally avoids implying that proposed alternatives were implemented or tested.

The source smoke test guards these distinctions. It does not verify browser layout, color contrast, screen-reader behavior, clinical correctness, or deployment. Review both themes and phone widths before release.

### Responsive navigation handoff (October 26, 2026)

The sticky header uses **two rows at 650px and below**, with tighter spacing at 360px and below. Visible and keyboard order match: logo, Work/Playground/About, Contact, then theme. All controls retain 44px hit heights. The case-study chapter index uses the shared 110px phone header offset and additional heading scroll margin to clear both sticky bars. Update `public/components/navigation.css` and `public/components/case-study.css` together when changing header dimensions. The source smoke test checks these declarations, **not** their rendered geometry. Still verify 320, 375, 420, 421, 650 and 760px widths, both themes, keyboard focus, and chapter scrolling in a browser before release.

### Professional project archive metadata (October 26, 2026)

Professional archive cards now show **My contribution** and **Delivery** in a compact description list. Both labels reuse the existing `projectEvidence` map in `public/script.js`, which also powers the three-part case-study overview. This makes shipped work (including **Hoylu Mobile Insights**) distinguishable from design contributions whose release status has not been confirmed. Keep this map synchronized with approved `public/content.js` copy; do **not** infer shipment, metrics, research, or implementation from image briefs. The archive metadata is intentionally omitted from Playground cards.

The visual treatment uses the existing stationery filing tabs and shared `--ink`, `--muted`, and `--line` tokens, with a single-column facts layout on narrow screens. The smoke check verifies the shared lookup and markup, but a real browser is still required to assess wrapping, keyboard navigation, contrast, and responsive behavior.

### Case-study readability and illustration boundaries (October 26, 2026)

- **Phone facts:** `public/components/case-study.css` keeps the audience/constraints definition list in two columns at tablet widths, but switches to **one column at 480px and below**. Long descriptions must not be squeezed into narrow columns at 320px or under browser zoom. Evidence and tradeoff annotations now have square edges to match the stationery language. Keep light/dark surface colors intact.
- **Shipped work versus illustrative art:** **Hoylu Mobile Insights is shipped**. Its `imageBrief` and `galleryBriefs` describe **proposed portfolio illustrations**, not screenshots, documented design iterations, usability-tested flows, or verified production components. The gallery explicitly uses the same project-manager audience scenario as the case-study copy. Do not substitute a speculative mockup for a shipped screenshot without keeping its illustrative status visible.
- **Validation:** `scripts/check-content.mjs` now checks the illustration labels, audience consistency, iteration disclaimer, one-column phone breakpoint, and square process-note styling. These are **source checks only**; real browser, zoom, keyboard, screen-reader, and deployment checks remain required.

## UX case-study editing guide

Each project in `window.PORTFOLIO` should make the designer's **reasoning** as clear as the final visual work:

1. `summary` — the hook, written for someone scanning the portfolio.
2. `audience` / `constraints` — short, source-backed professional-project facts displayed in the case-study sidebar. Label hypothetical audience scenarios as **design framing**, never as validated personas or research findings.
3. `details` — problem, context, the designer's actual role and the people affected.
4. `process` — evidence or feedback **only when documented**, plus explorations, decisions, tradeoffs and iterations that can be substantiated.
5. `outcome` — what was delivered or shipped and what was learned. Use measurable impact only when verified.
6. `image` / `gallery` — approved project visuals. Empty image fields intentionally render descriptive `imageBrief` / `galleryBriefs` placeholders; those briefs are **not evidence of completed artifacts**.

The case-study view presents these as **Challenge & role → Process & design rationale → Deliverables & learning**. `caseFactsMarkup` in `public/components/project-content.js` renders an accessible `<dl>` for discipline, context and optional audience/constraints; the responsive two-column layout is scoped to `.case-view .case-facts` in `public/styles.css`. Playground projects may omit the optional fields. Preserve that sequence when adding projects. Keep `projectEvidence` in `public/script.js` and `caseHighlights` in `public/components/project-content.js` aligned with any verified status or scope changes in `public/content.js`.

**Evidence guardrails:** Never invent user interviews, usability tests, adoption numbers, conversion lifts, shipped features, or collaborators. Clearly distinguish concept/prototype work from shipped contributions. The user has confirmed **Hoylu Mobile Insights shipped**; do not describe its delivery as concept-only. The Holland America Line Navigator and stateroom TV contributions are also described as shipped. For Stateroom TV, the remote-control interaction model and Voyage Tracker scope are documented; the case study explicitly separates interface rationale from any unprovided guest research, tests, or impact measures. For Alcon **AI-Assisted IOL Planning**, the UX/UI workflow and connection between patient scans, model predictions, and another tool are documented, but clinical testing, safety validation, deployment, and impact are **not** verified; never present suggested labels or clinician review states as implemented safeguards. If the delivery status or outcome is unknown, say so rather than implying success.

### Illustration and independent-work handoff (October 26, 2026)

`Illustration & Experiments` describes an ongoing personal practice, **not** a verified sequence of completed studies. Its `evidence` and `tradeoffs` fields explain what is known and what is only design rationale. The three `PLANNED /` gallery briefs are intentional placeholders; replace each only with approved original work and captions describing actual choices. Do not imply sketch rounds, audience tests, or finished assets without source material. `projectEvidence` in `public/script.js` now labels this status, and the Fallout highlight lookup uses the exact title key from `content.js`. Keep those keys synchronized when renaming projects.

**Validation performed:** The repository smoke-test assertions (176 assertions) were executed against GitHub-fetched sources in a V8 JavaScript harness with Node file imports adapted. This is not a Node test run or browser/visual/deployment verification. Full Node execution and 320px–desktop keyboard, dark-mode, and reduced-motion QA remain open.

## Evidence and decision notes (October 2026)

The professional project index uses each project's `summary` for the problem and
the first sentence of `process` for a short **Design approach** preview. The
`processTeaser` helper reuses the existing copy instead of inventing research or
outcomes. Each card has **one** case-study link, avoiding duplicate tab stops.

Case studies may include two optional, plain-text fields in `public/content.js`:
`evidence` (what is confirmed and what supporting research/metrics are absent)
and `tradeoffs` (design tensions and rationale, without implying unverified tests
or decisions). `processNotesMarkup` renders these in labeled callouts. These fields are used on documented professional case studies including Hoylu **Connected Planning** and **Mobile Insights**, Alcon **Customizable Patient Portal**, and Holland America Line **Navigator App** and **Stateroom TV App**. Mobile Insights and Navigator remain explicitly **shipped**. Navigator's documented passenger feedback does not establish a quantified improvement or formal study.

For **Connected Planning**, preserve the distinction between documented UX/visual design contribution, unverified delivery or impact, and the breadth-versus-detail design rationale. The associated content smoke check protects that boundary.

For **Campaigns & Events**, describe the actual formats, viewing-distance constraints, and visual hierarchy choices; avoid presenting unmeasured booth response, lead generation, or campaign metrics as verified results. The optional `evidence` and `tradeoffs` fields are rendered as explicit case-study notes and checked in the content smoke test.

For **Motion & Storytelling**, the verified scope is a roughly 30-second product storyboard and motion-design planning, **not** a confirmed finished or shipped animation. Explain frame hierarchy and pacing as design rationale; the intended audience is framing rather than documented user research. Do not add review cycles, animation delivery, audience testing, or comprehension metrics without source evidence. `scripts/check-content.mjs` includes a regression assertion for this distinction. The October 26 update passed 10 targeted source-level V8 checks (content and renderer parsing, data shape, links, Motion evidence and Mobile Insights shipped status); the Node smoke command, browser QA, and deployment were **not** run or verified.

For **Forktactics**, describe the working AI-assisted prototype and observed iteration issues as self-directed exploration, **not** recruited user research or validated usability findings. Keep the automation-versus-control, ingredient-variety, and TCG-readability tradeoffs visible; do not claim verified grocery savings, reduced food waste, or a production launch. Its `evidence` and `tradeoffs` fields have regression assertions in `scripts/check-content.mjs`. Source-level parsing and targeted assertions passed for this update; the Node suite, browser QA, and deployment were not verified.

For **Fallout 76 ; What I'd Design**, treat the three proposals as independent fan-concept briefs, not completed or shipped Bethesda features. The case study now labels the audience, designer role, and three distinct design tensions; `evidence` explicitly distinguishes planned illustrations/UI mockups from finished artifacts. The case-study overview in `public/script.js` labels these speculative proposals as unshipped. Update both that overview and the assertions in `scripts/check-content.mjs` if the owner supplies finished work or verified feedback.

Do not treat descriptive image briefs as completed wireframes, test artifacts, or
verified outcomes. Add actual discovery, iterations, collaboration details, and
results only when supported by owner-approved materials. Update
`scripts/check-content.mjs` whenever new structured case-study fields are added.

## Local preview and checks

From the repository root:

```sh
python3 -m http.server 8000 --directory public
# In another terminal:
node scripts/check-content.mjs
node --check public/script.js
```

Open the local server in a browser. The content smoke check validates data shape, required process fields, unique project names, navigation targets, script syntax, and the known Mobile Insights delivery-status consistency. It is **not** a browser accessibility or visual regression test.

## Deployment

`wrangler.jsonc` configures a Worker named `portfolio` with static assets served from `./public`. Deployment depends on the owner's Cloudflare setup; changes committed to GitHub are **not proof of deployment**. Check the Cloudflare deployment status and the live site after publishing.

## Manual QA before publishing

Review at narrow and wide mobile widths and desktop; check light/dark contrast, keyboard focus order, skip link, work → project → back navigation, reduced-motion behavior, image alt text, and the Contact underline near the bottom of the page. Verify all copy and imagery with the portfolio owner. Run Lighthouse or axe in a browser before calling an accessibility pass complete.


## Project-first homepage navigation

The Work section renders **every professional project once** using the canonical company/project data in `public/content.js`. `professionalProjects` in `public/script.js` preserves each project's original company ID and index for stable case-study links. The old company tile layer and collection markup have been removed. Historical `#company/...` URLs redirect to `#work` for existing bookmarks. Do not reintroduce a second company gallery or a second set of featured project cards.

Project previews use existing summaries and intentionally labeled image placeholders. Avoid invented research, outcomes, or metrics. Test every project link, the return-to-work route, and browser back navigation on mobile before release.

## Notebook redesign — incremental implementation

The visual direction is a college-ruled creative notebook: warm paper, subtle blue rules, a pink margin, and replaceable illustrated stickers. The notebook tokens and light-mode backgrounds live under **NOTEBOOK VISUAL SYSTEM** in `public/styles.css`. The star sticker is a temporary accessible button in `public/index.html`, with its repeatable animation initialized near the end of `public/script.js`. Replace the glyph with approved owner-drawn artwork later; preserve the button label, hit area, keyboard support, and reduced-motion behavior.

The URL hash is the application's router. **Never use `href="#case-..."` for in-page chapter jumps inside a case study.** Chapter controls use `data-case-jump` buttons, `scrollIntoView`, and heading focus without changing the hash. Case-study back navigation returns to `#work`; historical `#company/...` links redirect to `#work`.

This redesign is in progress. Before calling it finished, verify at mobile widths (including 320px), test all project routes and chapter jumps in a real browser, check dark mode and reduced-motion behavior, inspect contrast and keyboard focus, and confirm the actual deployment separately from GitHub commits.


### Hero and project index cleanup (pass 4)
The hero heading uses CSS tokens rather than inline color declarations. The `.notebook-hero-note` annotation is text-only and can later be accompanied by owner-drawn sticker assets. Preserve the original portrait asset. The professional gallery is data-driven; avoid duplicating `companyGrid` declarations or maintaining a separate featured list. Keep cache-busting stylesheet and script URLs in `public/index.html` synchronized with changes.

**Pending verification:** JavaScript syntax check, narrow-mobile layout, real-browser chapter navigation, keyboard access, dark-mode contrast, and deployed Cloudflare version. No claim of a passing test without executing it.


### Pass 5–6 — navigation cleanup and release checks
The obsolete company expansion renderer has been retired. Work is a single data-driven gallery; legacy company hashes redirect to `#work`. Case-study text has notebook-paper treatment but images remain on solid surfaces. Project previews omit missing process copy rather than showing empty headings.

**Required before release:** run a JavaScript syntax check, verify project and chapter navigation in a browser, inspect 320px mobile and desktop layouts, keyboard/focus behavior, reduced motion, and dark-mode contrast. GitHub commits do not establish deployment.


### Pass 7 — Work gallery DOM simplification
The Work gallery now mounts directly inside `#work`; the retired `#company-grid` and `#collection` elements and their script references have been removed. The `#company/...` hash still redirects to `#work` for existing links. Do not reintroduce empty company navigation containers.

A JavaScript parse check was performed on the updated `public/script.js` source. Browser rendering, interaction testing, and deployment status remain unverified.


### Pass 8 — scan-first project cards
Project cards show the project identity, preview, and short summary. The longer design-process explanation belongs in the case study, not repeated in the index. The obsolete `.featured-project-context` styles and related selector rules were removed from `public/styles.css`. Keep this division of content when adding new projects.


### Pass 9 — mobile interaction and landmarks
The dynamic case-study container is a named region rather than a second `main` landmark. Mobile project navigation, case-study chapter buttons, back/next links, and header controls have explicit minimum touch target heights and focus-visible outlines. Verify actual 320px wrapping and tab order in a browser before release.


### Pass 10 — narrow-screen navigation
At widths up to 420px the header uses a two-row CSS grid: logo, Contact, and theme toggle on top; Work, Playground, and About underneath. The hero headline, decorative star, and project cards also have narrow-width safeguards. The earlier mobile header overrides remain candidates for consolidation after real-browser visual QA. Verify 320px, 375px, 390px, and 420px, including zoomed text, before considering this complete.


### Pass 11 — mobile CSS consolidation
Removed four superseded mobile header blocks (old 650px/390px/365px rules, including a competing two-row grid). The current 421–650px layout and <=420px two-row layout remain. Static checks: `public/script.js` parses as JavaScript and stylesheet braces are balanced. These checks do **not** validate browser layout or CSS semantics; test responsive header, hero portrait, and keyboard focus in a real browser before release.


### Pass 12 — hero portrait layout
The portrait now has bounded mobile widths, and its speech bubble stays aligned with the portrait on touch devices rather than inheriting desktop offsets. The featured-card footer reserves space for the portrait. This is a CSS-level change; visually verify the bubble at 320/375/390/420/760px, portrait crop, and the card's links before marking complete.


### Pass 13 — route landmarks and process previews
When the homepage is hidden on a project route, the case-study view takes the `main` landmark; when the homepage is shown, the case-study view is hidden. Project-card process previews are only rendered when source copy exists. The portrait's About link has an explicit keyboard focus outline in both themes. JavaScript parsing was checked, but actual screen-reader/browser route behavior still requires QA.


### Pass 14 — navigation QA
Returning from a project case study now focuses the relevant Work or Playground heading, rather than always focusing Work. Changed nonstandard `behavior: "instant"` scroll options to `"auto"`. Static checks confirm both script files parse, destination heading IDs exist, and case-study main landmark setup is present. Browser QA and screen-reader verification remain outstanding.


### Pass 15 — release cache and route focus
Updated HTML query versions for CSS and JavaScript to ensure new deployments request the latest assets. Case-study exit now restores heading focus only for explicit `#work` and `#playground` returns; other destinations retain native hash navigation. Source-level JavaScript parsing checked. Browser QA, deployed-asset verification, and cross-device testing are still required before sign-off.


### Case-study landmark and return navigation (accessibility pass)
The dynamically rendered case-study `role="main"` is named by its visible `#case-title` heading; the homepage `<main>` is hidden while a case study is open. The project overview's context, contribution, and delivery labels form a named group. Preserve the **shipped** designation for Hoylu Mobile Insights and the evidence boundaries in every case study when editing these templates. Returning to a project card uses standard `scrollTo({behavior:"auto"})` before restoring keyboard focus. `scripts/check-content.mjs` guards these source-level contracts, but real keyboard/screen-reader and responsive browser QA are still required.


### Mobile case-study reading pass (2026-10-26)
Added scoped <=600px text wrapping, line-height, 44px chapter targets, and responsive case-study image sizing without changing content, image placeholders, or theme tokens. Refreshed the stylesheet query version. Source checks: CSS braces balanced; `public/script.js` and `public/content.js` parse as JavaScript; HTML points to the new stylesheet version. **Not verified:** browser layout, keyboard/screen-reader interactions, contrast measurements, deployed site, or the native Node test suite.


### Phone featured-card clarity (2026-10-26)
Based on a supplied iPhone screenshot, hide the redundant bottom “Scroll to explore” link and portrait speech bubble at <=600px. The featured art remains a Work link; the portrait remains an About link. Keep both keyboard-accessible and preserve the desktop bubble. CSS version updated. Source checks passed: stylesheet braces, JS parsing, expected markup/selectors. Actual updated browser appearance and deployed assets are **not** verified.


### Mobile Insights process and source-check maintenance (2026-10-26)
The shipped Hoylu **Mobile Insights** case study now opens with the design audience/scenario, the designer's UX/UI role, the phone-sized information constraint, and the decision tension. Its process copy explains hierarchy and navigation rationale without claiming a specific explored variant shipped. Evidence notes explicitly mark research, iteration history, collaboration/implementation handoff, and metrics as undocumented; add those details only when verified source material is supplied. Keep the shipped status in both `public/content.js` and the `projectEvidence` overview in `public/script.js`.

`scripts/check-content.mjs` no longer pins an obsolete CSS cache token (the stylesheet version changes across deployments). It now checks the presence of a versioned CSS reference, the Mobile Insights role/audience/evidence boundary, the mobile sticky project-name markup, and the Playground light-theme contrast override after the generic notebook-paper rule. **Validation:** 192 source-level assertions passed in an in-memory V8 runner with Node assertion/VM shims; `public/content.js` and `public/script.js` parsed, and CSS braces balanced. **Not run:** the native Node smoke command, browser/device tests, screen-reader or contrast measurements, or Cloudflare deployment checks.

## Seafoam story game (`/playseafoam/`)

| To change… | Edit |
| --- | --- |
| What anyone says | `public/playseafoam/script.js` (plain text; how to edit it is at the top) |
| Order of scenes, choices, endings, screens | `public/playseafoam/index.html` |
| Colours, type, layout | `public/playseafoam/vn-stage.css` (lettering and glossy buttons follow watchseafoam.com) |
| Minigames | `public/playseafoam/minigames.js` (where each one sits in the story: `PLAY` in `index.html`) |
| Painted room and sea backdrops | `public/playseafoam/scenery.js` |
| Where scenes wait, who is about, conversation cameras, rooms and doors | `public/playseafoam/world/overworld.js` (plain settings with notes at the top) |
| The 3D ship | `public/playseafoam/world/ship.js` (colours are in `PAINT`) |
| Port, island, lab, home, dream | `public/playseafoam/world/places.js` |
| 3D figures of the cast | `public/playseafoam/world/people.js` (colours and hair in `LOOKS`) |
| 3D drawing, walking and camera | `public/playseafoam/world/world.js` |
| Character cut-outs, tarot cards, skies, fonts | `public/playseafoam/art/` (from the Seafoam repo). To add someone new, put a trimmed cut-out there and list them in `portraits` and `figures` in `index.html` |

After an edit, bump the `?v=` on the CSS and JS links in `index.html`. Uploaded sprites and backgrounds from the scene studio (`?studio`) still take priority over the built-in art.

Between scenes Alex explores in 3D and walks to the next one; conversations put the 2D cut-outs over a slowly moving 3D shot of the same room. `GOALS` in `overworld.js` decides which scenes get a walk; a scene not listed there starts straight away. Crew members met while exploring only repeat lines from scenes already played, listed by scene and line number in `CREW`, so no new dialogue is needed. If 3D is unavailable the story plays on the painted backdrops. The crew move around as the episodes go by: each `when` row in `CREW` is first episode, last episode, room, position, direction faced. `SPOTS` with a `vista` are places where Alex stops to take in the view. `EPISODES` holds optional episode names for the title cards (blank shows just the number). Sea, wind, rain, fire, footsteps and doors are made in the browser by `world/sound.js`, with no sound files; to add music, put a file in the folder and name it in `MUSIC` in `overworld.js`. A glowing trail on the floor always leads to the next scene; it is worked out for you, so moving a goal moves the trail. Walls and furniture need no setting up: the game reads them from the models, so if you move a table people walk round it (a room can add invisible boxes with `solid` if you ever want one). It is always night outdoors; the sky and sea colours are at the top of `world/world.js`. In `DOORS`, a row ending in `'walk'` is a staircase: the room changes as Alex passes that point, with no button. A goal with nobody waiting (`who`) starts its scene as soon as Alex walks into the marker. The speaker button mutes everything and is remembered. three.js r170 is kept in `world/` so nothing loads from another site.


### Painting the 3D world

Every room, place and main character in `/playseafoam` has a painting sheet (the PSDs are in Dropbox, in "Seafoam UV maps").

1. Save the painted sheet as a PNG in `public/playseafoam/textures/`, for example `crew-quarters.png`.
2. Add its name to `PAINTED` at the top of `public/playseafoam/world/overworld.js`: `PAINTED: ['crew-quarters'],`

Sheets that aren't listed keep their flat colours. Changing a model's shape or its `as('...')` name moves its spot on the sheet, so the sheet then has to be made again.
