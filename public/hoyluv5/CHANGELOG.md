# Hoylu V5 · playground changelog

V5 lives at laur3n.net/hoyluv5. It is the playground for the most convertible
homepage scrollytelling Hoylu could have. An hourly scheduled task researches
one improvement, ships it, verifies it, and logs it here (newest first).

Ground rules (kept by every run):
- Only public/hoyluv5/ and scripts/hoyluv5-site.py change (plus this log and
  the shared version bar via scripts/hoylu-versions.py). V1-V4 stay as they are.
- Noindex, unofficial-concept footer note, and no invented claims: customer
  results and integrations must match hoylu.com; screenshots stay labelled
  placeholders until Hoylu supplies approved ones.
- Render and inspect desktop and phone, scroll both ways, before deploying.

Current focus (from Lauren, 2026-12-22): simplify the journey illustration,
pass by pass, following TRAJECTORY.md. All nine passes are done (pass 9 on
2026-12-22); until Lauren sets a new focus, runs go back to picking one
researched conversion or clarity improvement.

## 2027-01-02 · The FAQ opens on "Why switch?", not the master-schedule question the section above just answered
Principle: an FAQ should let a buyer "rule out most of the topics quickly"
and echo the concerns still open (Susan Farrell, "FAQs still deliver great
value", Nielsen Norman Group, nngroup.com/articles/faqs-deliver-value, the
source of the 2026-12-22 buying-questions order). Fixes a problem shown by
measurement; it keeps that entry's order otherwise. hoylu.com could not be
read unattended this run (page-read permission unanswered), so no copy,
claim or link changed.
Problem shown: the FAQ sits straight after the integrations section, whose
heading is "Keep your master schedule.", whose lede says Hoylu "doesn't
replace your master schedule" and whose panel asks P6 and Microsoft Project
teams to a demo. The FAQ then opened on "Does Hoylu replace our master
schedule?", answered no, with the same P6 demo ask: the same point twice in
a row, and it pushed the buying questions down. At 390x844 (FAQ link from
the header) "How is Hoylu priced?" ended at y=900, below the fold.
- index.html: "Does Hoylu replace our master schedule?" moves from first to
  seventh, after pricing and security, before lean and PPC. Wording, links
  and its #faq-master-schedule id unchanged; the FAQPage structured data
  follows the new order (--faq-only). styles.css and script.js unchanged,
  no ?v= bump.
- Measured after (question bottoms, #faq loaded): 390x844 pricing 801
  (was 900), security 871 (was 970); 375x667 and 1440x900 each move the
  first six up one slot (1440: pricing 529, security 598, all nine on the
  first screen as before).
- Checked: the general contractors card's "Does it replace your master
  schedule? ↓" still opens the answer and sets #faq-master-schedule, the
  question landing 92-108px from the top at 1440x900 and 390x844, normal
  and reduced motion (screenshots inspected at both sizes, plus the FAQ's
  first screen at 390x844). Journey wheel-scrolled forward to the platform
  section and back to scrollY 0 at the same sizes and motion settings: no
  console errors, no horizontal overflow. check-content passes.

## 2027-01-02 · "5-minute" reads inline again: the platform section's demo sentence no longer breaks into three lines
Principle: a sentence next to the primary call to action should read as one
run of words; a stray line break there looks like an error at the point of
decision. Fixes a side effect of the previous entry (hyphenated words kept
whole), shown by measurement, not a new idea. No source fetched this run.
Problem shown: the .nowrap span is a <span>, and two existing span rules
caught it. (1) .proof-cta p span { display: block } turned "5-minute" in the
platform section's ask into its own line, so desktop and phone read "Watch
Hoylu's" / "5-minute" / "demo, then walk through..." (screenshot, 1440x900).
(2) In flex links (.text-link, the phone menu's video link) the span became
a flex item, so "Watch the 5-minute demo" got 8px gaps around "5-minute",
and .text-link:hover span nudged the word down 3px with the arrow.
- styles.css: .proof-cta p > span (child only); new .text-link .nowrap,
  .site-nav a .nowrap { display: contents } so the word joins the label's
  text run, keeps white-space: nowrap, and no longer moves on hover.
  ?v=v5-153 (styles.css only). Words, links and markup unchanged.
- Checked: no .nowrap renders as block or flex and none splits across lines
  at 1440x900, 768x1024, 390x844, 375x667 and 320x568. Screenshots inspected
  of the platform ask (1440, 390), the customers ask hovered (390) and the
  open phone menu (390x844). Journey wheel-scrolled forward past chapter 9
  and back to scrollY 0 at 1440x900, 390x844, 375x667, 320x568 (normal) and
  1440x900, 390x844 (reduced motion): no console errors, no horizontal
  overflow. check-content passes.

## 2027-01-02 · Hyphenated words stay whole: "look-ahead", "design-build" and "sticky-note" no longer break at the hyphen
Principle: a line should not break inside a compound word, least of all a
product term or a link label (the usual typesetting rule; the page already
keeps "5-minute" whole for this reason, see the .nowrap entry). Browsers
treat a hyphen as a break opportunity, so on phones the footer read
"Design and design-" / "build ↗" and chapter 6's demo ask split Hoylu's own
feature name as "Bring your look-" / "ahead to a demo". Standing guidance,
measured on this page; no source fetched for it. Also read this run,
looking for unused published proof: go.hoylu.com's two demo landing pages
(construction-planning-software, right-tech-for-job); their quotes carry no
job titles, so none was added.
Problem shown, measured: a scan of every hyphenated word in the visible
text at 12 widths (320-1920px, FAQ answers open) found 13 splitting at the
hyphen, among them look-ahead (chapter 4, chapter 6's demo ask, the closing
lede), look-aheads (platform tab and panel), design-build (team card
heading at 360-375px, footer at 390-768px), sticky-note (EllisDon result,
also at 1920px), high-level, short-interval, design-phase, high-hazard and
sign-on.
- index.html: each hyphenated word in running text sits in the existing
  .nowrap span (32 words; list items that were already nowrap, like the
  stage rail and "In Hoylu" lists, left alone). Words unchanged, so the
  FAQ structured data, rebuilt with --faq-only, is unchanged. styles.css
  and script.js unchanged, no ?v= bump.
- Checked: the same scan afterwards finds no split at any width, and no
  .nowrap word runs past its container or the screen at 320-1440px.
  Screenshots inspected of the phone footer (390x844), the design team card
  (375x844) and the hero at 1440x900. Journey wheel-scrolled forward
  through chapters 1-9 and back to scrollY 0 at 1440x900, 390x844 and
  320x568 (normal) and 1440x900 and 390x844 (reduced motion): no console
  errors, no horizontal overflow. axe-core WCAG 2.2 AA at 1440x900 and
  390x844: no violations before the change. check-content passes.

## 2027-01-02 · The general contractors card marks where its DAVIS quote is cut: "…coordination meetings…"
Principle: a quotation that stops mid-sentence should say so (the usual
editorial rule, and this page's own: AFRY's "the right input…" and W. M.
Jordan's "by 80 percent…" both mark their cuts). Of every quote on the page,
only Shawn Mongold's on the general contractors card ended with no
punctuation and no mark, so it read as a typo beside three siblings that end
on a full stop. The run that added it logged that the source sentence goes
on ("Quotes verbatim and unpunctuated where the source sentence goes on",
entry adding the team-card quotes), so an ellipsis is the accurate mark.
Source: that entry and the DAVIS story it read,
https://www.hoylu.com/james-g-davis-davis-construction-corporation/
(not re-read this run: hoylu.com page-read permission went unanswered again).
Words unchanged; attribution, link and markup unchanged.
- index.html: "…set up those coordination meetings" gains "…" inside the
  closing quote mark. A scan of every “…” on the page finds no other quote
  ending without punctuation. styles.css and script.js unchanged, no ?v= bump.
- Checked: the card screenshotted at 1440x900 and 390x844 (still three lines
  at both); journey wheel-scrolled forward through chapters 0-9 and back to
  scrollY 0 at 1440x900 and 390x844, normal and reduced motion. No console
  errors, no horizontal overflow. check-content passes.

## 2027-01-02 · Desktop: "Settle the order together" ends with the drawing saying "Order agreed", not "Trades collide here"
Principle: in scrollytelling the picture should land on the chapter's
point, and a label must name what is on screen (TRAJECTORY.md pass 4: one
label naming the one thing that changed). Chapter 7's heading promises a
settled order; its drawing settles the board and fades Level 2's coral
clash (styles.css, .seq-done), yet the pill kept saying "Trades collide
here" in the settled picture, pointing at a clash no longer drawn, so the
last thing a reader saw contradicted the heading. No source fetched this
run (hoylu.com: page-read permission unanswered again); no copy, claim or
link changed beyond the drawing's own label.
- script.js: CHAPTERS[5] gains doneLabel "Order agreed"; a new setDone()
  adds .seq-done and swaps a doneLabel pill's words (re-measured, so it
  stays centred), and showChapter() swaps them back when the chapter
  replays. Same coral pill, same place: the opening clash still reads
  "Trades collide here" for the ~3.5s the drag takes. Reduced motion,
  which shows the settled board from the start, shows "Order agreed" at
  once. Chapter 3's sequence unchanged. ?v=v5-152 (script.js only).
- Phones, portrait tablets and narrow desktops (NARROW_MAX_W) never showed
  this pill and still don't.
- Checked: chapter 7 at 0.7s and 5.7s after arriving, then on to chapter 8
  and back (it replays: collide, then agreed) at 1440x900, 1920x1080,
  1100x800 and 390x844, normal and reduced motion; journey wheel-scrolled
  forward and back to scrollY 0 in each. Screenshots inspected at
  1440x900 and 1920x1080 (settled) and 390x844. No console errors, no
  horizontal overflow; an axe-core WCAG 2.2 AA pass at 1440x900 and
  390x844 found no violations before the change. check-content passes.

## 2027-01-02 · The pre-design chapter gets a customer voice: AFRY on bringing the owner into planning
Principle: proof works best beside the claim it backs, and the first chapter
is where a scrolling visitor decides whether to keep going. Chapters 2-9 each
carry a published quote or fact; chapter 1 ("Plan it together from day one",
owners, architects and engineers in one shared space) was the only one that
made its claim with no customer behind it.
Source (read this run): AFRY's story on hoylu.com,
https://www.hoylu.com/afry-improves-design-phase-planning-accuracy-and-schedule-visualization-with-hoylu/
where design manager Aleksander Svien says "When we get the owner involved
in our planning, they see how important it is for us to get the right input
at the right time so we can keep the progress going" (Results section, about
working with the project owner during the design phase). Also read, with no
early-phase quote found: the Walbridge "Digital from the beginning" and
W. M. Jordan stories.
- index.html: chapter 1 adds the quote, cut with a marked ellipsis after
  "the right input…", captioned "Aleksander Svien, Design manager, AFRY ·
  planning with the owner" and linked to the story. The caption names the
  owner collaboration rather than pre-design, since the story places it in
  design. Same j-proof markup as chapters 2-8; styles.css and script.js
  unchanged, no ?v= bump.
- The full quote was tried first: at 360x640 the longer card covered the
  whole drawing, "Concept sketches" label included. Cut, the card's top sits
  at 142px at 360x640 and 187px at 375x667, in line with chapters 2-3 there.
- Checked: journey wheel-scrolled forward and back, chapter 1 screenshots at
  1440x900, 390x844 (normal and reduced motion), 360x640, 375x667; measured
  at 1200x800, 1920x1080, 1024x768, 820x1180 and 844x390 too. No console
  errors, no horizontal overflow. check-content passes.

## 2027-01-02 · Desktop: the chapter picker names what happens in each chapter, not the stage the rail already shows
Principle: a label should add information where the eye lands (NN/g on
information scent and on labels that repeat a neighbour), and scrollytelling
navigation works best as a table of contents of the story, not a list of
phases. Standing guidance, not fetched this run; hoylu.com still could not
be read unattended (homepage: page-read permission unanswered), so no claim,
result or link changed.
Problem shown: since the 2026-12-31 entry the current chapter's circle keeps
its label showing at 1200px and wider. In chapters 1-4 and 9 that label said
"Pre-design", "Schematic design", "Detailed design", "Construction", "Client
handover", the same word the stage rail highlights right above the drawing,
while chapters 5-8 named their point ("Mark it done", "Rain stops the pour").
Hovering down the nine circles read as four phases and four ideas.
- index.html: chapter picker labels 1-4 and 9 now come from each chapter's
  own heading: "Plan from day one", "Coordinated plan", "Make it buildable",
  "Trades move together", "Deliver as planned". Chapters 5-8 unchanged; the
  stage rail still names the phases. styles.css and script.js unchanged, no
  ?v= bump. Phones and tablets don't show the picker, so they look the same.
- Measured label widths at 1200px: 127-156px (old 88-131; widest on the page
  stays near "Rain stops the pour", 141). "A coordinated plan" was tried
  first and touched the workspace board's edge at 1200x800, so it became
  "Coordinated plan" (127px, narrower than the old "Schematic design").
- Checked: journey wheel-scrolled chapter by chapter and back to scrollY 0
  at 1440x900 and 390x844 (normal and reduced motion), 1200x800 and
  1920x1080; picker area screenshots inspected for chapters 1-9 at 1200,
  1440 and 1920: each standing label sits over empty drawing or building,
  covering no board text or tag. No console errors, no horizontal overflow.
  Also checked this run, no change needed: WCAG 1.4.12 text-spacing
  overrides at 1440x900 and 390x844 clip no HTML text (only the placeholder
  illustration's drawn title, which is artwork), and 320x640 reflows with no
  overflow. check-content passes.

## 2027-01-02 · The header's and footer's "Pricing" open the page's own pricing answer, with its demo ask, instead of leaving for hoylu.com
Principle: a visitor who clicks "Pricing" is close to buying, and on
hoylu.com that page lists plans, not prices, so the header sent the most
purchase-minded visitors off this page, in a new tab, away from every demo
ask. The page already answers the question ("How is Hoylu priced?": quoted
by Hoylu's sales team, what each plan includes), and that answer ends with
"See plans on hoylu.com" and "Ask for your project's price in a demo". Same
reasoning as the 2026-12-31 footer entry that kept "Integrations" on the
page, and as standing B2B guidance that buyers look for pricing early and
should get a straight answer with a next step (not fetched this run:
hoylu.com and the web could not be read unattended, page-read permission
unanswered, so no copy or claim changed).
- index.html: header nav (desktop and the phone menu) and footer "Pricing"
  now link to #faq-pricing, without the ↗ and "opens in a new tab", since
  they stay on the page. The answer opens and is marked as the linked one
  (the existing FAQ deep-link behaviour); the header shows FAQ as current.
  The answer's own hoylu.com/pricing link is unchanged, so the plans page
  is one click away. styles.css and script.js unchanged, no ?v= bump.
- Checked: header and footer "Pricing" clicked at 1440x900 and 390x844 (via
  the menu), with and without reduced motion: the answer opens, its
  question lands just under the sticky header (92px / 108px from the top),
  screenshots inspected. Journey wheel-scrolled forward to the platform and
  back to scrollY 0 at both sizes, both motion settings: no console errors,
  no horizontal overflow. Header links stay one line at 1101, 1280 and
  1366px wide. check-content passes.

## 2027-01-02 · The customers section says how many published stories sit behind its link: "All 12 customer stories"
Principle: specific, checkable numbers read as more credible than vague
ones, and a buyer deciding whether to book a demo wants to know there is
more proof than the six stories shown (the same reason the hero names
"130,000+ users"). Source: hoylu.com/success-stories/, read this run,
lists 12 customer stories (Walbridge, DAVIS, W. M. Jordan, AF Gruppen,
Swinerton, Veidekke Sweden, Veidekke and AFRY, AFRY, Sweco, EllisDon,
Chandos, and the P&H electrical contractor story).
- index.html: the customers section's fine-print link "All customer
  stories" now reads "All 12 customer stories", same link. No other copy,
  claim or style changed; styles.css and script.js unchanged, so no ?v=
  bump. If hoylu.com adds or removes a story, update the count.
- Also read this run (no change made): the Walbridge / Scout Motors and
  AF Gruppen stories publish no measured results, only qualitative ones,
  so neither adds a result card.
- Checked: screenshots inspected at 1440x900 and 390x844 (link on one
  line, 44px tall, no wrap), and at both sizes with reduced motion. Journey
  screenshotted chapter by chapter at 1440x900 and 390x844, then
  wheel-scrolled back to scrollY 0: no console errors, no horizontal
  overflow. check-content passes.

## 2027-01-02 · No page change this run: two speed ideas measured and dropped
This run shipped no change to the page: the one change it built was not
clearly better when measured, so under the rules it was not shipped.
It's logged here so later runs don't build it again. hoylu.com still could not be
read unattended (homepage and /meet/: page-read permission unanswered),
so no copy, claim or link was considered. index.html, styles.css and
script.js unchanged.
- Tried: serving a comment-free build of styles.css. Comments are 62% of
  its compressed size (27 of 45KB gzipped; 16KB without them), and the
  built file's 618 rules matched the source exactly (CSSOM compared rule
  by rule). But on a throttled phone (390x844, 4x CPU slowdown, 1.6Mbps,
  150ms latency, gzip on, 6 loads each) first paint stayed at about 940ms
  either way: the stylesheet arrived 230ms sooner (575 vs 806ms) and the
  paint didn't move. First paint is held by parsing and laying out the
  284KB page, not by the CSS download. Dropped: a second file to keep in
  step with styles.css isn't worth a 0ms gain.
- Tried: content-visibility: auto on the sections after the journey. Same
  throttled test, first paint 950 vs 948ms. Dropped (it would also throw
  off the measured section positions the journey and header rely on).
- Checked and found fine: axe-core (WCAG 2.2 AA + best practice) 0
  violations at 1440x900 and 390x844 (top, journey, lower sections). Every
  text colour on the page measured at least 5:1 against the navy, so a
  prefers-contrast rule would change little. Direct loads of #platform,
  #customers, #solutions, #integrations, #faq, #faq-ppc, #contact and
  #journey land their target just under the sticky header (#faq-ppc open)
  at both sizes. Settled journey chapters 1-9 at 768x1024 read as intended.
  Screenshots inspected at 1440x900, 1366x768, 768x1024, 390x844 and
  2560x1440: no console errors, no horizontal overflow. Reduced motion was
  not rechecked this run (no page change). check-content passes.
- A lead for later: because first paint is held by the page itself, the
  lever is what the browser must parse before the hero (the inline SVGs
  below the fold, for example). Measure it before building anything.

## 2027-01-02 · Schematic design shows the same task in every view, not two views and four ghosts
Principle: in scrollytelling each step's picture carries that step's one
idea, and faded leftovers read as disabled or unfinished UI (TRAJECTORY.md
pass 2, and the 2027-01-01 "Detailed design shows the board and the model"
entry, which applied it to chapter 3's tender cards; standing NN/g
guidance on visual noise, not fetched this run). hoylu.com could not be
read this run (page-read permission unanswered for /meet/, the homepage
and success stories), so no copy, claim or link changed.
Problem shown: in chapter 2 ("Turn ideas into a coordinated plan") on
side-by-side layouts the board titled "Project workspace · same tasks,
every view" lit only Whiteboard and Kanban. Design pull plan, Phase plan,
Look-ahead and Weekly work plan sat at 16% opacity, their titles barely
legible (screenshot at 1440x900, settled), so the same live task showed in
two views, and "design pull planning", which the chapter's "In Hoylu" line
names, looked switched off. They only lit up in chapter 3.
- styles.css: .v2-view is at full strength whenever the board shows; the
  three per-chapter opacity rules are gone. Chapter 3 is unchanged (same
  board; its new picture is the design model). ?v=v5-151 (script.js
  unchanged). Phones frame only the tender package in chapter 2, so they
  look the same.
- Checked: all six views measured at opacity 1 in chapters 2 and 3 at
  1440x900, 1024x768, 820x1180 and 390x844, and at 1440x900 and 390x844
  with reduced motion. Screenshots inspected: chapter 2 at 1440, 1024, 820,
  390 and 1440 reduced motion, chapter 3 at 1440. Wheel-scrolled from the
  top to the platform section and back to scrollY 0 at all six setups: no
  console errors, no horizontal overflow. check-content passes.

## 2027-01-02 · Each team card's demo button names the team it is for
Principle: a call to action matched to who the visitor is outperforms a
generic one (HubSpot's analysis of 330,000+ CTAs, "Personalized calls to
action perform 202% better than basic CTAs", the source the 2026-12-22
"Each team card ends with its own demo ask" entry already cites; standing
guidance, not fetched this run). hoylu.com could not be read this run (the
page-read permission went unanswered for the homepage and success
stories), so no claim or link changed; the buttons still open
hoylu.com/meet/ like every other demo button.
Problem shown: that earlier entry put the role only in screen-reader text
("Request a demo for general contractors"). Sighted visitors saw four
identical "Request a demo" buttons in the 2x2 Solutions grid, so the card
a "Built for" chip lands on looked no different from the other three at
its decision point.
- index.html: the visible labels now read "Request a GC demo", "Request a
  trade demo", "Request an owner demo" and "Request a design demo"; the
  screen-reader part keeps only "(opens in a new tab)", so the accessible
  name starts with the visible label. Longer labels ("Request a trade
  partner demo", "...design team demo") wrapped to two lines at 1024x768,
  1920x1080 and 360px and were cut; an <abbr> for GC picked up the
  button's 10px flex gap on both sides and was dropped (the card heading
  above it says "General contractors").
- styles.css: below 360px wide the team buttons use .08em tracking and 14px
  side padding so "Request an owner demo ↗" stays on one line at 320px.
  ?v=v5-150 (script.js unchanged).
- Checked: all four buttons measured one line (44px tall) and inside their
  card at 1440x900, 1280x720, 1024x768, 1920x1080, 820x1180, 390x844,
  360x740 and 320x640; screenshots inspected at 1440, 1024, 390 and 320,
  and at 390x844 with reduced motion. Wheel-scrolled top to bottom and back
  to scrollY 0 at 1440x900, 1024x768, 390x844 and 390x844 with reduced
  motion: no console errors, no horizontal overflow. axe-core (WCAG 2.2 AA
  + best practice) 0 violations at 1440 (FAQ open, chapter 8) and 390 (menu
  open, chapter 6). check-content passes.

## 2027-01-02 · The team cards' question links read as questions, in sentence case on one line
Principle: text set in all capitals is read more slowly than mixed case,
because word shapes are lost (Nielsen Norman Group's long-standing
guidance on all-caps text; standing guidance, not fetched this run). Caps
suit short labels like "Request a demo", not full questions. hoylu.com was
not read this run, so no copy or claims changed.
Problem shown: each solutions card ends with an in-page link to the FAQ
answer for that team's main objection ("Does it replace your master
schedule?", "Will your trade partners use it?", "How is planning
reliability measured?", "Planning in Excel or Miro today?"). In the
page's 13px tracked capitals they read as two more labels under "Hoylu
for ..." and, measured in Playwright, wrapped to two lines: 2 of 4 at
1440x900, 3 of 4 at 1024x768, all 4 at 1920x1080.
- index.html: the four links get class team-faq (text and targets
  unchanged). styles.css ?v=v5-149 (script.js unchanged).
- styles.css: .team-faq is 14px, weight 600, sentence case, no tracking,
  underlined like the cards' "Read the story" links.
- Checked: at 1440x900, 1024x768, 1920x1080, 820x1180, 390x844 and 360x740
  all four links are one line (235-288px wide, 46px tap height) inside
  their card; screenshots inspected at 1440, 1024 and 390 (reduced motion).
  Wheel-scrolled top to bottom and back to scrollY 0 at 1440x900,
  1024x768, 390x844 and 390x844 with reduced motion: no console errors, no
  horizontal overflow. Clicking the owners card's link lands on #faq-ppc
  with the answer open. check-content passes.

## 2027-01-02 · The customers section's demo ask offers the 5-minute demo video too
Principle: at each decision point, pair the high-commitment ask with a
lighter one for visitors not ready to talk to sales (the rule the hero,
platform, closing and phone-menu entries already follow; standing guidance,
not fetched this run). hoylu.com could not be read this run (page-read
permission unanswered for /meet/ and /success-stories/), so no copy or
claim changed; the video link is the one already used on the page, from
hoylu.com's "Hoylu for construction" page.
Problem shown: "Planning a project like these?" after the published
results and quotes, the page's strongest trust moment, was the only demo
panel with a lone "Request a demo" button; a visitor the proof persuaded but
who wasn't ready for a call had no next step there.
- index.html: "Watch the 5-minute demo ↗" beside the demo button, same link
  and screen-reader text as the closing section's.
- styles.css: on desktop and landscape tablets the panel's words take the
  room beside the actions, as in the integrations panel, so both actions sit
  on the right on one row; comment updated. ?v=v5-148 (script.js unchanged).
- Checked: 1440x900, 1024x768, 820x1180, 390x844, 360x740 and 390x844 with
  reduced motion: wheel-scrolled top to bottom and back to scrollY 0, no
  console errors, no horizontal overflow; panel measured (button 224x48,
  link 255x44, side by side at 1024 and wider and at 820, stacked on phones,
  nothing overflows the panel) and screenshots inspected at 1440, 820 and
  390. axe-core (WCAG 2.2 AA + best practice) reports 0 violations at 1440,
  390 and 320 before the change. check-content passes.

## 2027-01-02 · Phones: the dark band behind the chapter words glides with the drawing instead of jumping, and the journey no longer shifts layout
Principle: Core Web Vitals counts unexpected movement of laid-out content as
Cumulative Layout Shift (good is 0.1 or less; web.dev "Cumulative Layout
Shift"), and animating transform instead of top or height is the standard
way to move something without re-laying out the page (web.dev "How to
create high-performance CSS animations"). Standing guidance, not fetched
this run; hoylu.com could not be read (the page-read permission went
unanswered), so no copy or claims changed.
Problem shown, with a PerformanceObserver in Playwright scrolling the page
top to bottom: at 390x844 the journey logged 0.098 of layout shift (five
shifts, all a 390x260 box), and 0.073 at 360x740, right at the "good"
limit. The box was the shared backdrop behind the chapter words
(.journey-stage::after): on chapter changes script.js sets --fit-cut and
the backdrop's top jumped 70-95px at once, while the drawing above it
glided into its new frame over .4s. Desktop (1440x900) and portrait
tablets (820x1180) logged 0.
- styles.css: the backdrop keeps its resting top and is moved by
  translateY(-var(--fit-cut)) (fitted chapters: 56px - --fit-cut, the same
  resting place as before), with a .4s transition matching the phone
  camera. Reduced motion: no transition, it lands at once, as before.
  styles.css ?v bumped to v5-147; script.js unchanged.
- Checked: layout shift over a full top-to-bottom scroll is now 0 at
  390x844, 360x740, 375x667, 820x1180 and 1440x900. Chapters 1-9 forward
  and back at 390x844, 360x740, 820x1180 and 390x844 with reduced motion:
  resting screenshots pixel-compared with the previous version show the
  band in the same place (only the drawing's animated cursors and figures
  differ; reduced motion identical), side-by-side inspected for chapter 7
  at 360x740. Sampled mid-change at 390x844 the band moves -69 to 26px
  over the .4s; with reduced motion it lands on the next frame. No console
  errors, no horizontal overflow at any step. 1440x900, normal and reduced
  motion: wheel-scrolled through the journey and back to scrollY 0, no
  console errors or overflow, screenshot inspected. check-content passes.

## 2027-01-02 · If script.js is blocked or fails, phones get the readable one-column story, not words over a pinned drawing
Principle: progressive enhancement means the enhanced layout is switched on
only once the enhancing code has actually run (GOV.UK Service Manual,
"Building a resilient frontend using progressive enhancement": most
no-JavaScript visits are scripts that failed or were blocked, not browsers
with JavaScript off). Standing guidance, not fetched this run. This closes
the open item from the previous entry. Problem shown, in Playwright with
script.js aborted, and again with it answered by an HTML error page (a
parse error): the inline <head> script had already set html.js, so the
pinned story layout stayed on with nothing driving it. At 390x844 the
chapter words scrolled over the sticky drawing (screenshot inspected) and
the header's Menu button did nothing; the same at 360x740 and 820x1180.
No copy or claims changed.
- index.html: the inline script that sets html.js also listens for
  DOMContentLoaded and takes .js off again unless script.js has set
  window.hoyluV5Script. Deferred scripts run before DOMContentLoaded, so
  when script.js works nothing changes, and .js is still there from the
  first frame (no flash of the fallback layout).
- script.js: sets window.hoyluV5Script = true as its first statement.
  script.js ?v bumped to v5-146; styles.css unchanged.
- Checked: with script.js aborted and with it unparseable, html.js is off
  at 390x844, 360x740 and 820x1180, the stage is position: relative, the
  text-over-drawing sweep (every 40px through the journey) finds 0
  overlapping positions, the dead Menu button is hidden and there is no
  horizontal overflow; screenshots at 390x844 and 1440x900 inspected
  (desktop shows the chapters beside the still drawing, at full
  strength). With script.js working, at 1440x900 and 390x844, normal and
  reduced motion: wheel-scrolled past the journey and back to scrollY 0,
  no console errors, no horizontal overflow at any step, html.js kept,
  and the phone menu opens (screenshot inspected). check-content passes.
- Left as is: a runtime error inside script.js after its first line would
  still leave the pinned layout on; the file loads whole or not at all far
  more often than it throws part-way.

## 2027-01-02 · Phones without JavaScript: the story reads as one column, and the dead Menu button is gone
Principle: progressive enhancement. The words and the demo ask must work
before any script does (GOV.UK Service Manual, "Building a resilient
frontend using progressive enhancement"; GDS's 2013 measurement found about
1 in 93 visits got no JavaScript enhancements). Corporate browsers and
content blockers that switch scripts off are a realistic case for a B2B
construction buyer. Problem shown, with JavaScript off in Playwright: on
phones and portrait tablets the hero scene stayed pinned under the header
and every chapter's words scrolled up over the building and board. Chapter
text overlapped the drawing at 112 of 214 scroll positions at 390x844. The
header's Menu button did nothing, because the menu opens from script.js.
Standing guidance, not fetched this run. hoylu.com could not be read (the
page-read permission went unanswered, so Shawn Mongold's DAVIS quote is
still not re-checked). No copy or claims changed.
- styles.css: with no .js class on <html> (the class is set in the <head>),
  in the phone and portrait-tablet layout the journey stage is not sticky
  (it shows once, with the hero, and scrolls away), the shared text
  backdrop is off, and the chapter tracks and cards lose their screen-tall
  heights and sticky pinning. Below 1041px the Menu button is hidden without
  JavaScript; the header keeps its demo button and the footer lists the
  same links. With JavaScript on nothing changes: every rule is gated on
  html:not(.js), and the stage and cards compute as sticky as before.
  styles.css ?v bumped to v5-145; script.js unchanged.
- Checked with JavaScript off: text-over-drawing sweep every 40px through
  the journey shows 0 overlapping positions at 390x844, 360x740 and
  820x1180 (it was 112 at 390x844). Screenshots at 390x844 and 1440x900
  inspected: phone chapters read in one column under the hero drawing,
  desktop unchanged. With JavaScript on, 1440x900 and 390x844, normal and
  reduced motion: wheel-scrolled to the closing section and back to scrollY
  0, no console errors, no horizontal overflow at any step; the phone menu
  still opens; a construction chapter screenshot at 390x844 matches the
  pinned layout. check-content passes. Also audited this run, nothing to
  fix: axe-core (WCAG 2.2 AA plus best practice) found 0 violations at both
  sizes; CLS 0; a keyboard Tab sweep found no focused control hidden under
  the sticky header.
- Left as is: if the inline .js class is set but script.js itself fails to
  load, the pinned layout still assumes script.js. Covering that would mean
  setting the class from script.js, a wider change for a later run.

## 2027-01-01 · The trade partners quote comes from the P&H story hoylu.com publishes today, with James Lessard's current title
Principle: a quote is proof only if a buyer who clicks through finds it,
word for word, under the same name and title (the ground rule: customer
claims must match hoylu.com, linked to the source). Problem shown: runs since
2026-12-31 flagged that the trade partners card quoted James Lessard as
"General superintendent" from the older
how-a-new-england-electric-crane-contractor-uses-hoylu/ page, while
hoylu.com/customer-story-ph/ ("Leading electrical contractor supercharges
operations with Hoylu", read this run) names him "General foreman,
Piquette & Howard Electric" and does not contain the card's quote. The
older page still could not be read (fetch permission unanswered), so the
card's quote could not be checked anywhere.
- index.html: the card now quotes the story's own pull quote, opening
  sentence verbatim: "Basically, you're doing a two-year project in seven
  months." Caption: "James Lessard, General foreman, Piquette & Howard
  Electric, on the build schedules that moved its planning out of Excel"
  (the story gives those compressed life-sciences schedules as why P&H left
  Excel-based planning). "Read the story" now opens customer-story-ph/.
  No other copy, no new claim; styles.css and script.js unchanged, no ?v
  bump.
- Checked: the card at 1440x900 and 390x844, normal and reduced motion
  (screenshots inspected): quote and caption inside the card, no clipping.
  Wheel-scrolled the whole page down and back at both sizes and motion
  settings: back at scrollY 0, no console errors, no horizontal overflow at
  any step. check-content passes.
- Open item closed: James Lessard's title. Also read: Shawn Mongold's title
  on the general contractors card matches his DAVIS story ("Senior
  superintendent"); his quote's wording was not re-checked this run.

## 2027-01-01 · Phones: a chapter's hidden links no longer open a tab when you tap blank space
Principle: nothing invisible should catch a tap (WCAG 2.2's focus on
predictable targets, 3.2 "Predictable"; Apple HIG: controls respond only
where people can see them). An unexpected new tab mid-story is a lost
reader, not a demo request. Problem shown, measured at 390x844 with touch
emulation: once a chapter passes (.is-past) its card snaps to opacity 0,
but script.js only made it untappable when its scroll fade reached 0,
~50px of scroll later. In that band the passed card's "Read the story" and
demo links sat invisible in the blank space above the next chapter's words:
at scrollY 2960 a tap at (195, 695), empty navy on screen, opened
hoylu.com/meet/ in a new tab ("Bring your design deliverables to a demo");
the same at 2200 (AF Gruppen story) and 5400 (Swinerton story, look-ahead
demo ask). Seen too at 360x740, 375x667 and 820x1180 (the tablet's phone
layout). No hoylu.com claims or copy involved.
- styles.css (phone card layout, §9): `.js .j-step.is-past > .j-card` gets
  `pointer-events: none` beside its opacity 0, so a passed card stops
  catching taps the moment it hides. Keyboard and switch focus still reach
  its links: focusing one scrolls its chapter back, where it shows and taps
  as before. Desktop is unchanged (the rule is inside the phone query).
  styles.css ?v bumped to v5-144; script.js unchanged.
- Checked: swept the journey every 20px at 390x844 (normal and reduced
  motion), 360x740, 375x667 and 820x1180: zero opacity-0 links catch taps
  (was 9-12 per pass); the same tap at scrollY 2960 now opens nothing.
  Focusing AFRY's "Read the story" from a later scroll brings the card back
  at full opacity, tappable (screenshots at 390x844, both motion settings,
  inspected, plus 1440x900 and 390x844 tops). Wheel-scrolled to the closing
  section and back at 1440x900 and 390x844, both motion settings: back at
  scrollY 0, no console errors, no horizontal overflow. check-content passes.
- Left as is: hero lines fading under the drawing stay tappable until fully
  gone; they are still partly visible, so a tap there hits what it shows.

## 2027-01-01 · The adoption answer ends with a demo ask: "Ask how to start small in a demo"
Principle: answers to buying questions should end with the next step, not
only more reading (the 2026-12-23 entry's sources: DataDab and Genesys
Growth on calls to action inside FAQ answers). Problem shown: the previous
entry left "Will our superintendents and trade partners actually use it?"
as the only one of nine answers with no demo ask, yet it is where the trade
partners card's "Will your trade partners use it? ↓" lands. The lighter fix
it asked for: no story links removed (each backs a quote in the answer);
one short link added that picks up the answer's own first words, "Start
small." This run could not read hoylu.com/hoylu-for-trade-contractors (the
page-read permission went unanswered), so no words from it were added and
no new claims made.
- index.html: the answer's link row ends "Ask how to start small in a demo ↗
  (opens in a new tab)", to hoylu.com/meet like every demo ask, in the
  existing .faq-more row. FAQ structured data regenerated (links are
  stripped, so its text is unchanged). styles.css and script.js unchanged,
  no ?v bump.
- Checked: answer opened at 1440x900, 390x844 and 360x740, normal and
  reduced motion: the new link is one 28px line inside the column at every
  size, wrapping to the row's second line at 1440 and its own line on phones
  (screenshots at 1440x900 and 390x844 inspected). Wheel-scrolled the
  journey down and back at the same sizes and motion settings: back at
  scrollY 0, no console errors, no horizontal overflow. check-content passes.
- Every FAQ answer now ends with a demo ask.

## 2027-01-01 · The field and security answers end with a demo ask
Principle: answers to buying questions should end with the next step, not
only more reading (the 2026-12-23 entry's sources: DataDab and Genesys
Growth on calls to action inside FAQ answers). Problem shown: the previous
entry left "Can our field team use it on a tablet or phone?" and "Is our
project data secure?" as two of the three answers with no way to act, only
off-site help pages. Field use and IT review are the objections that stall
a deal after the champion is sold, so each now hands the reader's own
question to a demo. This run could not read hoylu.com/meet, the app
downloads page or the Enterprise FAQ (the page-read permission went
unanswered), so no words from them were added and no new claims made.
- index.html: the field answer's links end "Bring your field team's
  questions to a demo ↗", the security answer's "Bring your IT team's
  questions to a demo ↗" (both opens-in-new-tab, to hoylu.com/meet like
  every demo ask), in the existing .faq-more row. FAQ structured data
  regenerated (links are stripped, so its text is unchanged). styles.css
  and script.js unchanged, no ?v bump.
- Checked: both answers opened at 1440x900, 390x844 and 360x740, normal and
  reduced motion: the new link is one 28px line at 1440 and a 48px two-line
  tap target at 390 and 360, inside the column (screenshots at 1440x900 and
  390x844 inspected). Wheel-scrolled the journey to the platform section
  and back at the same sizes and motion settings: back at scrollY 0, no
  console errors, no horizontal overflow. check-content passes.
- Left for a later run: the adoption answer still ends without a demo ask
  (its link row already holds four story links, so it needs a lighter fix).

## 2027-01-01 · "Does Hoylu replace our master schedule?" ends with a demo ask for P6 and Microsoft Project teams
Principle: answers to buying questions should end with the next step, not
only more reading (the 2026-12-23 entry's sources: DataDab and Genesys
Growth on calls to action inside FAQ answers). Problem shown: the
master-schedule answer is the general contractor's first objection, and
since the 2027-01-01 GC card change it is where "Does it replace your
master schedule? ↓" lands, yet it was one of three answers ending with no
way to act, only the off-site import page. Source: hoylu.com's own P6 page
(https://www.hoylu.com/p6-integration/, read this run) ends on "we'll
tailor a demo to your P6 or Microsoft Project workflows", so the ask names
those two tools; no new claims were added.
- index.html: the answer's links now read "How the schedule import works ↗"
  then "Bring your P6 or Microsoft Project schedule to a demo ↗ (opens in a
  new tab)", to hoylu.com/meet like every demo ask, in the existing
  .faq-more row. FAQ structured data regenerated (links are stripped, so
  its text is unchanged). styles.css and script.js unchanged, no ?v bump.
- Checked: clicked the GC card's link at 1440x900, 390x844 and 360x740,
  normal and reduced motion: the answer opens, the address becomes
  #faq-master-schedule, the question lands 92-108px from the top; the new
  link is one 28px row at 1440 and a 64px two-line tap target at 390 and
  360, inside the column (screenshots at 1440x900 and 390x844 inspected).
  Wheel-scrolled the journey to the platform section and back at the same
  sizes and motion settings: chapters 0-9 and 9-0, back at scrollY 0, no
  console errors, no horizontal overflow. check-content passes.
- Left for a later run: the security and field answers still end without
  a demo ask.

## 2027-01-01 · The design phase ends with its own demo ask: "Bring your design deliverables to a demo"
Principle: let a reader act where they are convinced, with more than one ask
on a long page as long as each has the same purpose (Unbounce, "Where's the
best place to put your CTA?",
https://unbounce.com/conversion-rate-optimization/landing-page-cta-placement/,
already cited in the 2026-12-25 entry that added chapter 6's ask), placed
right after proof. Problem shown: the journey's only mid-story ask is in
chapter 6, a construction moment. Owners and design teams, whose part of
the story ends with detailed design (chapter 3, AFRY's backwards-planning
quote), had three construction chapters to scroll before any demo ask in
the journey; the hero's "Design teams" chip and the design card's new FAQ
link both send those readers into material that never asks in their terms.
hoylu.com's design and design-build page could not be read this run (the
page-read permission went unanswered), so no words from it were added; the
ask uses the chapter's own words ("pull-plans its deliverables").
- index.html: chapter 3 ("Make the vision buildable") ends with one text
  link after the AFRY quote, "Bring your design deliverables to a demo ↗
  (opens in a new tab)", to the same hoylu.com/meet page as every other
  demo ask. It reuses chapter 6's .j-ask style: a text link, not a button,
  so the button-weight ask stays at the end of the journey.
- styles.css: comment only (.j-ask now names both chapters); ?v=v5-143.
  script.js unchanged.
- Checked: screenshots inspected with the link in view while chapter 3 is
  active at 1440x900 (one line under the quote), 390x844 and 375x667 (two
  lines, nothing clipped); at 390x844, 375x667 and 360x740 it reaches full
  opacity fully on screen, exactly as chapter 6's ask does, and it is the
  element under a tap. Wheel-scrolled the journey to the platform section
  and back at 1440x900, 1024x768, 820x1180, 390x844, 375x667 and 360x740,
  normal and reduced motion: chapters 0-9 forward and 9-0 backward, back at
  scrollY 0, no console errors, no horizontal overflow. check-content
  passes.

## 2027-01-01 · The design teams card links to "We plan on sticky notes, in Excel or on a general whiteboard today. Why switch?"
Principle: answer an objection where the buyer raises it (the last three
entries did this for the trade partners, general contractors and owners
cards; the design card was the one left without an answer link). A design
team's first question is usually "we already plan this somewhere": the
page's own answer to it is the "Why switch?" FAQ, whose Oslo government
quarter example (Veidekke with AFRY, "It's Miro, just better.") is a
design-and-build project, the same AFRY relationship the card's quote
comes from. Sources: the AFRY and Veidekke/AFRY Oslo stories on hoylu.com
already cited on the page; this run could not re-read them (the page-read
permission went unanswered), so no new words from them were added.
- index.html: the Design and design-build teams card's actions end with
  "Planning in Excel or Miro today? ↓", an in-page link to
  #faq-why-switch, which opens that answer on arrival. Both tools are
  named in that answer. No other words changed; the demo button stays
  first. Existing team-link styles apply, so styles.css and script.js are
  unchanged (no ?v bump).
- Checked: card screenshots at 1440x900 and 390x844 (inspected): the link
  reads on two lines under "Hoylu for design teams" at 1440, one line at
  390 (right edge 351 of 390), 44-61px tall. Clicked it at 1440x900,
  1024x768, 390x844 and 360x740, normal and reduced motion: the answer
  opens, the address becomes #faq-why-switch, and the question lands
  92-108px from the top, below the sticky header (390x844 screenshot
  inspected). Wheel-scrolled the journey to the platform section and back
  to scrollY 0 at the same sizes and motion settings: no console errors,
  no horizontal overflow. check-content passes.

## 2027-01-01 · The owners card links to "How does Hoylu measure planning reliability?"
Principle: answer an objection where the buyer raises it (the last two
entries did this for the trade partners and general contractors cards).
An owner's question is "where does my project really stand?". Hoylu's own
post on owner communication says owners want "a better understanding of
the project's real-time status", that many "are not familiar enough with
construction scheduling tools like critical path method or Gantt charts",
and that status "needs to be visually digestible and updated in real
time". Source: hoylu.com, "4 benefits to better owner project
communication", 12 Dec 2024,
https://www.hoylu.com/4-benefits-to-better-owner-project-communication/
(read this run; used as reasoning only, no new words from it on the page).
https://www.hoylu.com/hoylu-for-owners/ returned an empty page this run.
Problem shown: the page's most concrete answer to that question is the FAQ
on percent plan complete (PPC calculated from the plan, with Skanska's
quote), but the Owners and developers card, where an owner picks their
path, offered only the demo and hoylu.com links.
- index.html: the Owners and developers card's actions end with "How is
  planning reliability measured? ↓", an in-page link to #faq-ppc, which
  opens that answer on arrival. No other words changed; the demo button
  stays first. Existing team-link styles apply, so styles.css and
  script.js are unchanged (no ?v bump).
- Checked: card screenshots at 1440x900, 1024x768 and 390x844
  (1440 and 390 inspected): the link reads on two lines under "Hoylu for
  owners", inside the column (right edge 691 of a 691px column at 1440;
  366 of 390 on phones). Clicked it at 1440x900, 1024x768, 390x844 and
  360x740, normal and reduced motion: the answer opens, the address becomes
  #faq-ppc, and the question lands 23-39px below the sticky header
  (screenshot at 390x844 inspected). Wheel-scrolled the journey to the
  platform section and back at the same sizes and motion settings:
  chapters 0-9 forward and 9-0 backward, back at scrollY 0, no console
  errors, no horizontal overflow. check-content passes.

## 2027-01-01 · The general contractors card links to "Does Hoylu replace our master schedule?"
Principle: answer an objection where the buyer raises it (the previous
entry did this for field adoption on the trade partners card). The other
big objection is fit with the systems a team already runs: in Bluebeam's
AEC Technology Outlook 2026 (more than 1,000 AEC professionals),
"Twenty-three percent of respondents cited integration as their primary
barrier", and the article says integration complexity has overtaken cost
as the industry's top barrier. Source: Bluebeam blog, "AEC Tech Spending Is
Up, Integration Still Lags", 7 Jan 2026,
https://blog.bluebeam.com/aec-tech-spending-integration-still-lags/ (read
this run; used as reasoning only, nothing from it is on the page). For a
general contractor that system is the master schedule in P6 or Microsoft
Project. The Dodge article cited in the previous entry could not be
re-read this run (permission unanswered), and neither could hoylu.com, so
Shawn Mongold's team-card quote and James Lessard's title are still to be
checked.
Problem shown: the FAQ's first answer ("No. Your master schedule stays in
Primavera P6 or Microsoft Project...") is the page's most direct reply to
that objection, but the General contractors card, where a GC picks their
path, offered only the demo and hoylu.com links.
- index.html: the General contractors card's actions end with "Does it
  replace your master schedule? ↓", an in-page link to
  #faq-master-schedule, which opens the answer on arrival. No other words
  changed; the demo button stays first. The existing rule for a second
  text link in a team card spaces it, so styles.css and script.js are
  unchanged (no ?v bump).
- Checked: card screenshots at 1440x900, 1024x768 and 390x844 (inspected):
  the link reads under "Hoylu for general contractors" on two balanced
  lines, inside the column. Clicked or tapped it at 1440x900, 1024x768,
  820x1180, 390x844 and 360x740, normal and reduced motion: the answer
  opens, the address becomes #faq-master-schedule, and the question lands
  24-40px below the sticky header (screenshot at 390x844 inspected). Link
  boxes touch but don't overlap. Wheel-scrolled the journey to the platform
  section and back at 1440x900 and 390x844, normal and reduced motion:
  chapters 0-9 activate forward and 9-0 backward, back at scrollY 0, no
  console errors, no horizontal overflow (also none at 320, 360, 768, 844,
  1024, 1280 and 1920 wide). check-content passes.
- Noted, not changed: at 320x568 the journey drawing shrinks to a sliver
  in most chapters so the words fit (by design for very short phones).

## 2027-01-01 · The trade partners card links to "Will our superintendents and trade partners actually use it?"
Principle: answer an objection where it comes up, not only in a FAQ the
visitor has to find. Field adoption is the objection construction buyers
raise first: in Dodge Data & Analytics' study of 153 US and Canadian
contractors, "the top barrier to contractors' adoption of new cost
management technologies is concern about getting field workers'
acceptance" (61% named it in their top three). Source: Construction Dive,
"Dodge: Worker acceptance, IT integration top challenges to construction
tech adoption", 23 May 2018,
https://www.constructiondive.com/news/dodge-worker-acceptance-it-integration-top-challenges-to-construction-tec/524111/
(read this run; used as reasoning only, nothing from it is on the page).
hoylu.com still could not be fetched unattended (both story pages:
permission unanswered); a search of hoylu.com confirms both story pages
exist but not their wording, so Shawn Mongold's team-card quote and James
Lessard's title are still to be checked.
Problem shown: the page answers "Will our superintendents and trade
partners actually use it?" in the FAQ (Sweco, EllisDon, W. M. Jordan), but
nothing on the page linked to it: no href to #faq-adoption (or to any FAQ
answer) anywhere. A trade-partner visitor reading the Trade partners card
met the question and only the demo and hoylu.com links.
- index.html: the Trade partners card's actions end with "Will your trade
  partners use it? ↓", an in-page link to #faq-adoption. The FAQ script
  already opens an answer reached by its address, so the link lands on the
  open answer. No words changed elsewhere; the demo button stays first.
- styles.css: a second text link in a team card sits right under the first
  (no 12px row gap); each keeps its 44px tap height and they don't overlap.
  styles.css ?v bumped to v5-142; script.js unchanged.
- Checked: card screenshots at 1440x900 and 1024x768 (inspected): the link
  reads under "Hoylu for trade partners", wraps to two lines at 1024 and 360
  wide, inside the column. Clicked it at 1440x900, 1024x768, 820x1180,
  390x844 and 360x740, normal and reduced motion: the adoption answer opens,
  the address becomes #faq-adoption, and the question lands 23-39px below
  the sticky header (screenshot at 390x844 inspected). Link boxes touch but
  don't overlap. Wheel-scrolled the journey to the platform section and back
  at 1440x900 and 390x844, normal and reduced motion: chapters 0-9 activate
  forward and 9-0 backward, back at scrollY 0, no console errors, no
  horizontal overflow. axe-core (WCAG 2.2 AA + best practice) finds no
  violations at 1440x900 or 390x844. check-content passes.

## 2027-01-01 · No page change this run: audit found nothing clearly better to ship
This hour's run shipped no change to the page: nothing it found was clearly
better than what's there (the rule is not to ship in that case). It's logged
so later runs don't repeat these checks. hoylu.com still could not be fetched
unattended (DAVIS and Piquette & Howard stories: permission unanswered), so
Shawn Mongold's team-card quote and James Lessard's title are still to be
checked. index.html, styles.css and script.js unchanged.
- Checked and found fine: no running animation 6s after each chapter and
  section settles, except the scroll-linked progress bar (1440x900 and
  390x844); no layout shift on load, and the h1 is the largest paint (168ms
  and 240ms locally); every in-page link lands its heading below the sticky
  header (1440x900 and 390x844); WCAG 1.4.12 text spacing leaves no text
  clipped, and the only overflow is the journey drawing's by-design crop
  (1440, 390, 320 wide); with JavaScript off, the page reads top to bottom
  with no horizontal overflow; the phone menu and the handover chapter
  (phones and portrait tablets, once settled) read as intended.
- Considered and left as is: at 1536x864 and 1280x800 the hero's "Built
  for" chips cross the bottom of the first screen (the chips need 502px;
  the column is 430px, so they can't fit on one row without renaming the
  teams). A cut-off row there still signals that the page scrolls. The
  458px of scroll after the handover chapter's asks at 1440x900 is the
  pinned drawing letting go (2026-12-27 entry).

## 2027-01-01 · Desktop: each FAQ answer ends with its next steps on a row of their own
Principle: an objection answer should end with a clear, scannable next step,
and a link shouldn't break across lines or sit crowded against its
neighbours: WCAG 2.2 SC 2.5.8 (target size minimum, 24px, or 24px spacing)
and NN/g's standing guidance that links need to stand out to be scanned
(known references, not fetched this run). hoylu.com pages could not be
fetched unattended (the DAVIS story and the trade partners page: permission
unanswered), so no copy or claim changed; Shawn Mongold's team-card quote
and James Lessard's title are still to be checked.
Problem shown, measured at 1440x900 with a mouse: the links ending each
answer ran on at the end of its last sentence, split only by " · ". Five
broke across two lines ("Ask about safety planning in / a demo", "See your
own PPC in / a demo", "Enterprise / security FAQ", "Skanska on / objective
planning data", "Getting / trade partners started"), so three of the
answers' demo asks were split in two, and seven pairs of the 19px-tall
links failed 2.5.8's spacing test (also 6 pairs at 390x844 and 360x740
without touch). Touch screens already put them on their own row
(2026-12-24 entry); mouse screens didn't.
- styles.css: on every screen the links sit on one row under the answer,
  24px apart, each 28px tall, dots hidden, and (480px and wider) no link
  breaks across lines. The touch rule still makes each 44px tall. Same
  links, same words, same order. styles.css ?v bumped to v5-141; script.js
  unchanged.
- Also removed public/hoyluv5/s/focus-hero-390.png, a stray check
  screenshot that was being served publicly and used by nothing.
- Checked: FAQ screenshots (all answers open) at 1440x900: every answer's
  links read on their own row, none broken; with touch at 390x844 the links
  stack 44px tall as before. Link boxes measured at 1440, 1024, 820, 480 and
  390 wide: all 28px tall (44px with touch), none past the column. The 2.5.8
  spacing check now finds no failures at 1440x900, 390x844 and 360x740.
  Wheel-scrolled the journey to the platform section and back at 1440x900
  and 390x844, normal and reduced motion: chapters 1-9 activate forward and
  9-1 backward, back at scrollY 0, no console errors, no horizontal
  overflow. check-content passes.

## 2027-01-01 · The closing ask pairs "Request a demo" with the 5-minute demo video, not a pricing page
Principle: at each decision point, pair the high-commitment ask with a
lighter one for visitors not ready to talk to sales. The hero (desktop and
phones) and the platform section already do this with Hoylu's 5-minute demo
video (the same principle as today's hero entries; standing guidance, not
fetched this run). hoylu.com pages could not be fetched unattended this run
(the two Piquette & Howard pages: permission unanswered), so no claim or
customer copy changed and James Lessard's title is still to be checked.
Problem shown: the closing section, the page's last ask, paired "Request a
demo" with "Compare plans ↗". Earlier today's pricing entry read
hoylu.com/pricing: it lists plan contents with only a "Contact Sales" button
and no price. So the closing section's lighter option also led back to
sales, and gave the visitor nothing a demo wouldn't. Pricing stays one tap
away in the sticky header ("Pricing ↗"), the footer and the FAQ's pricing
answer.
- index.html: the closing section's secondary link is now "Watch the
  5-minute demo ↗" (the video the hero, platform section, menu and footer
  already link; screen-reader name "Watch the 5-minute demo video (opens in
  a new tab)"). hoylu.com/pricing is still linked three times. styles.css
  and script.js unchanged (no ?v bump).
- Checked: closing-section screenshots at 1440x900, 1024x768, 390x844,
  360x740, 320x640 and 844x390 sideways. The link reads on one line beside
  or under the button and is a 44px-tall target; no horizontal overflow.
  Wheel-scrolled the journey to the platform section and back at 1440x900
  and 390x844, normal and reduced motion: chapters 0-9 activate forward and
  9-0 backward, no console errors, no horizontal overflow. axe-core (WCAG
  2.2 AA + best practice, FAQ answers open): no violations at 1440x900 and
  390x844, normal and reduced motion. check-content passes.
- Also looked at this run, left as is: on phones, as chapter 1 becomes
  active the hero's "Built for" pills are still at about 20% opacity over
  the pre-design drawing. They are gone after roughly 100px more scroll,
  before the chapter's words reach reading position, so it's a brief
  handoff by design (script.js hero-line fade). Shawn Mongold's team-card
  quote is the only quote without closing punctuation; left until the
  DAVIS story can be read to confirm the wording.

## 2027-01-01 · Phones: the hero offers the 5-minute demo video under the demo ask
Principle: pair the high-commitment ask with a lighter one for visitors not
ready to talk to sales, where the first ask is made, and don't leave a key
action only inside a hidden menu: hidden navigation is used and noticed far
less than visible links (NN/g's research on hidden vs visible navigation;
standing guidance, not fetched this run). hoylu.com pages could not be
fetched unattended (homepage and /meet/: permission unanswered), so no copy
or claim changed; the video is the one this page already links.
Problem shown, measured: desktop got "Or watch 5 minutes" in the hero earlier
today, but phones hid it (the note would wrap). There the only visible offer
of the video before the platform section was inside the closed menu: the
first on-page link sat at 11,001px on 390x844 (13 screens down), 10,129px on
360x740, 9,442px on 375x667 and 7,291px on 844x390 sideways.
- styles.css: on phones (under 701px wide, or sideways under 501px tall)
  "Or watch 5 minutes ↗" shows on its own line under "A one-to-one demo,
  about your project.", with 7px padding above and below so the tap area is
  32px tall. Words, link and screen-reader text unchanged; desktop and
  portrait tablets unchanged. styles.css ?v bumped to v5-140; script.js
  unchanged.
- Trade-off: the note grows 33px on phones. At 390x844 the Chandos proof
  line still fits on the first screen (782-824px); at 360x740 and 375x667
  it now starts just below it (it was already half cut off there).
- Checked: phone hero screenshots at 390x844 and 360x740 (link on its own
  line, readable, focus ring visible when tabbed to at 390x844) and 844x390
  sideways (link under the note, clear of the drawing). Wheel-scrolled the
  journey to the platform section and back at 1440x900 and 390x844, normal
  and reduced motion: chapters 0-9 activate forward and 9-0 backward, the
  hero is active at the top, no console errors, no horizontal overflow.
  axe-core: no violations at 1440x900 and 390x844 (whole page). check-content
  passes.

## 2027-01-01 · Detailed design shows the board and the model, without chapter 2's ghosted tender cards
Principle: in scrollytelling each step's picture carries that step's one
idea, and leftover faded elements read as disabled or unfinished UI, not
as context (the trajectory's own rule, pass 2 of TRAJECTORY.md, and
standing NN/g guidance on visual noise; not fetched this run). hoylu.com
pages still couldn't be fetched unattended (customer-story-ph/ and the
older Piquette & Howard page: permission unanswered), so no copy or claim
changed and James Lessard's title is still to be checked by a later run.
Problem shown: pass 2 (2026-12-22) says detailed design shows "the design
model beside the full planning board" and drops the GC bid step, but the
CSS still kept chapter 2's tender package, Bidders A-C and a "GC proposal"
card at 35% opacity under the board. At 1440x900 and 1024x768 chapter 3
showed them as three grey, half-legible cards, one titled "GC proposal",
competing with the board and the model the words describe.
- styles.css: in chapter 3 (scene 2, beat 2) the whole tender layer
  (#v2-tender) fades to 0; the two 35% rules are gone. Chapter 2 keeps the
  tender package, bidders and its pill at full strength. styles.css ?v
  bumped to v5-139; script.js unchanged.
- Measured the tender layer's opacity while wheel-scrolling the journey to
  the platform section and back at 1440x900, 1024x768, 820x1180 and
  390x844, normal and reduced motion: 1 in chapter 2, 0 in chapter 3 and
  every other chapter, in both directions; no console errors, no
  horizontal overflow.
- Checked: screenshots of chapters 2 and 3 at 1440x900 (and chapter 3 with
  reduced motion), 1024x768, 820x1180 and 390x844. Desktop chapter 3 now
  reads as the board and the exploded model only; at 1024x768 the ground
  under the board is empty; portrait tablets and phones never framed the
  tender cards in chapter 3, so they look the same. Keyboard tab walk at
  1440x900 and 390x844 found no focused control covered. axe-core: no
  violations (hero, chapters 2-3, journey). check-content passes.

## 2027-01-01 · Desktop: the hero's six customer names each read on one line
Principle: a row of customer names works as a logo wall only if each name
scans as one unit; readers scan the first words of items, and a name broken
over two lines reads as two (NN/g guidance on scanning and logo walls;
standing guidance, not fetched this run). Research this run: hoylu.com's
own paid landing page (go.hoylu.com/construction-planning-software, read
this run) puts a strip of eight customer logos straight after its headline
and demo button, each one a single clean mark. V5's hero names stand in for
logos until approved ones exist, so they should read as cleanly. No copy,
names or links changed.
Problem shown, measured: on side-by-side layouts the names sat in three
equal columns (about 137px each in the 430px hero column at 1440x900), so
"Chandos Construction" and "DAVIS Construction" broke onto two lines with
the arrow under them, while EllisDon, Walbridge, Swinerton and AFRY sat on
one; screenshots at 1024x768, 1280x720, 1366x768, 1440x900 and 1920x1080
all showed it.
- styles.css: from 1101px wide (and 961-1100px landscape) the name row is a
  wrapping flex row; each tile sizes to its name (nowrap, 14px side padding)
  and the rows share out the spare width, so the wall stays two full rows of
  44px tiles, the same height as before. Phones and portrait tablets keep
  their three-column grid. styles.css ?v bumped to v5-138; script.js
  unchanged.
- Measured at 961x700, 1024x768, 1100x900, 1180x820, 1280x720, 1366x768,
  1440x900, 1920x1080 and 2560x1440: six names, one line each, two rows,
  row edges flush with the hero column, no text past a tile border, no
  horizontal overflow. 390x844, 768x1024, 820x1180 and 1024x1366 still use
  the grid, unchanged.
- Checked: screenshots of the hero at 1440x900 (with a tile focused: focus
  ring intact), 1024x768 and 1280x720, and the phone hero at 390x844
  (unchanged). Wheel-scrolled the journey to the platform section and back
  at 1440x900 and 390x844, normal and reduced motion: chapters 0-9 forward,
  9-0 backward, no console errors, no horizontal overflow. axe-core had no
  violations before the change. check-content passes.
- Also read this run: hoylu.com/customer-story-ph/ (Piquette & Howard
  Electric) now names James Lessard "General foreman"; the trade partners
  card quotes him as "General superintendent" from the older
  how-a-new-england-electric-crane-contractor-uses-hoylu/ page, which could
  not be fetched (permission unanswered). Left as is until that page can be
  checked; a later run should compare the two.

## 2027-01-01 · Phones: the construction chapter names the plan in the site trailer
Principle: in scrollytelling, each step's picture should show the thing its
words are about, and annotate it when it is too small to spot; unlabelled
detail reads as decoration (standing data-storytelling and NN/g guidance on
labelling graphics; not fetched this run). hoylu.com pages still couldn't be
fetched unattended (/meet/ and /success-stories/: the fetch permission went
unanswered), so no copy or claim changed.
Problem shown: chapters 4-6 share the wide site frame on phones. Chapters 5
and 6 name their one change ("Level 2 ready", "Weather logged"), but chapter
4, "Keep every trade moving together. On site, the plan lives where the work
happens", had no label: the trailer's plan board was about 50px wide and
unnamed at 390x844, while desktop names it "The plan, in the site trailer".
- script.js: scene 0's label also shows on phones (phoneLabel [0, -40], just
  above the board) but only in chapter 4 (new phoneChapters option); the
  phone hero stays without it. Where the drawing room is so short that the
  pill would be pushed onto the board it names (375x667), it stays hidden.
  styles.css: .phone-off / .covers hide it. Desktop is unchanged.
  styles.css ?v bumped to v5-137, script.js ?v to v5-130.
- Measured with the label on in chapter 4: 390x844, 390x664, 360x740,
  414x896, 430x932, 600x960, 768x1024, 820x1180 and 1024x1366: pill below
  the stage rail, inside the screen, above the board; hidden at 375x667.
- Checked: screenshots of chapter 4 at 390x844, 390x664, 360x740, 600x960,
  768x1024 and 375x667, the phone hero (no label) and chapters 3, 5 and 6
  (unchanged), and 1440x900 chapter 4 and hero (label as before). Wheel-
  scrolled the journey to the platform section and back at 1440x900, 390x844,
  768x1024 and 375x667, normal and reduced motion: label on only in chapter 4
  on phones (hero and chapter 4 on desktop), no console errors, no horizontal
  overflow. check-content passes.

## 2027-01-01 · Portrait tablets: the stage rail names all five stages, not one and four bare dots
Principle: a progress indicator in a step-by-step story should name every
step when there's room, so readers see the whole path and where they are on
it (NN/g wizard and progress-indicator guidance; standing guidance, not
fetched this run). hoylu.com pages still couldn't be fetched unattended
(the /meet/ fetch permission went unanswered), so no copy or claim changed.
Problem shown: portrait tablets (700-1100px wide) use the phone rail above
the journey drawing, so in every chapter only the current stage was named
and the other four were unlabelled dots in a 350px row, although desktop
fits all five names in about 630px. Screenshots at 768x1024 showed
"Schematic design" and "Construction" alone over four blank dots.
- styles.css: from 700px wide on portrait layouts (700-960px any shape over
  500px tall, and 961-1100px portrait) each stage takes an equal column of
  min(19vw, 168px) with its name at 11px. The current stage stays white
  with its lit dot; the others are #9aa6cf (5.7:1 on the navy; the rail's
  own #6f7ca8 is 3.3:1, too faint at 11px). Columns stay equal, so the dots
  still hold still as stages change. Phones under 700px and desktop are
  unchanged. styles.css ?v bumped to v5-136; script.js unchanged.
- Measured at 700x1000, 744x1133, 768x1024, 800x1280, 820x1180, 834x1194,
  900x1000, 960x1280, 1024x1366 and 1100x1400 in the hero and chapters 2, 5
  and 9: five names, one line each, at least 6px apart, all inside the
  screen, no horizontal overflow. 390x844 and 600x960 still name one stage
  (two in the hero).
- Checked: screenshots at 768x1024 (chapters 2 and 9) and 700x1000
  (chapter 6): names read, nothing runs into the drawing or the handover
  board; 1440x900 and 390x844 rails look as before. Wheel-scrolled the
  journey to the platform section and back at 1440x900, 390x844 and
  768x1024, normal and reduced motion: chapters 0-9 forward, 9-0 backward,
  no console errors, no horizontal overflow. axe-core: no violations at
  1440x900 or 390x844. check-content passes.
- Also re-measured last run's open note (FAQ demo card below the fold at
  the end of the first long answers): opening each answer and scrolling
  down through it as a reader does, the card was in view at the start and
  end of all nine at 1440x900, 1280x720, 1920x1080 and 1024x768, so the
  card stays where it is. The earlier reading came from jumping back up to
  each answer's end.

## 2027-01-01 · Desktop: "Question not on the list?" stays beside the answers while they're read
Principle: keep the next step in view at the moment a question is answered
or left unanswered; a sticky side panel beside long content keeps the call
to action reachable without competing with the reading column (common B2B
landing-page and NN/g sticky-element guidance: stick secondary panels only
within their own section, never over content; standing guidance, not fetched
this run). hoylu.com pages could not be fetched this run (the fetch
permission went unanswered while unattended: /meet/, /getting-started/,
/hoylu-for-construction/), so no copy or claim changed.
Problem shown, measured: on side-by-side layouts the FAQ's demo card sits
under the resource links and scrolled away as answers were read. Opening each
of the nine answers in turn and scrolling to it at 1440x900, the card was out
of view at the start of the last three answers (security, lean, PPC) and at
the end of the three longest (master schedule, why switch, field team); with
several answers open it was gone for most of the list.
- styles.css: in the two-column FAQ layout, .faq-ask is position: sticky,
  top: header + 24px. Its grid row already runs to the end of the question
  list, so it stops with the last question, never covers the resource links
  above it or the closing section below. Phones and portrait tablets (one
  column) are unchanged. styles.css ?v bumped to v5-135; script.js unchanged.
- After: in view at the start of every answer at 1440x900, 1280x720,
  1920x1080 and 1024x768; with all answers open it holds 92px from the top
  through the list and leaves with the last answer. It is still below the
  fold when the first long answers are read to their end (its natural spot
  is lower than that), noted for a later run: moving the card above the
  resource links would fix that too.
- Checked: screenshots at 1440x900 with one answer open and with all open
  (card stuck under the header, nothing overlapped) and at 390x844 (card
  static, layout as before). Wheel-scrolled the journey to the platform
  section and back to scrollY 0 at 1440x900 and 390x844, normal and reduced
  motion: chapters 0-9 activate forward and 9-0 backward, no console errors,
  no horizontal overflow. check-content passes.

## 2027-01-01 · Desktop: the hero offers the 5-minute demo video beside the demo ask
Principle: pair the high-commitment ask with a lighter one for visitors who
aren't ready to talk to sales, right where the first ask is made (common B2B
homepage guidance: a primary "book a demo" with a secondary "watch a demo";
standing guidance, not fetched this run). The video is the one hoylu.com
publishes and this page already links from the phone menu, the platform
section and the footer; hoylu.com pages were not fetched this run, so no
claim changed.
Problem shown: on desktop (over 1040px wide, where the header has no menu)
the first offer of the video came in the platform section, about 7,500px
below the hero, so a visitor not ready for a call had no next step but
scrolling the whole journey. The last run logged this and noted that a
second line under the demo button would push "Built for" down.
- index.html: the hero's note reads "A one-to-one demo, about your project.
  Or watch 5 minutes ↗" (link to the 5-minute demo video; screen readers
  hear "…of Hoylu's demo video (opens in a new tab)"). "own" is dropped so
  the note stays one line: at 13px it measures about 406px of the 430px
  column, checked at 1101x700, 1180x820, 1280x720/800, 1366x768, 1440x900,
  1536x864 and 1920x1080, and the "Built for" links sit where they were.
- styles.css: .hero-video keeps the link in one piece and underlines it;
  it is hidden on phones (under 701px wide, or sideways under 501px tall),
  where the note would wrap and the menu already offers the video.
  styles.css ?v bumped to v5-134; script.js unchanged.
- Checked: hero screenshotted at 1440x900 (note on one line, link readable,
  focus ring visible when tabbed to) and 390x844 (note unchanged apart from
  "own", no video link). Wheel-scrolled the journey to the platform section
  and back to scrollY 0 at 1440x900 and 390x844, normal and reduced motion:
  chapters 0-9 activate forward and 9-0 backward, no console errors, no
  horizontal overflow. check-content passes.

## 2027-01-01 · The owners card's caption ends like every other quote caption
Principle: repeated elements should follow one pattern, so the eye reads a
caption as a caption and not as a sentence running into its link (Nielsen's
heuristic 4, "Consistency and standards"; standing guidance, not fetched
this run). hoylu.com pages could not be fetched this run (the fetch
permission prompt went unanswered while unattended: /getting-started/ and
/meet/), so no copy or claim changed beyond one full stop.
Problem shown: of the page's 13 quote captions, only the owners card's ended
in a full stop ("…checking construction for the Swedish Transport
Administration. Read the story"), though it is a fragment like Piquette &
Howard Electric's "…on inviting GCs and clients into Hoylu" beside it. The
stop put a sentence end between the attribution and its source link.
- index.html: the stop is removed; words, link and layout otherwise
  unchanged. styles.css and script.js unchanged (no ?v bump).
- Looked for and not changed this run: a desktop spot for the 5-minute demo
  video in the hero (phones have it in the menu, desktop first sees it in
  the platform section); a second line under the hero's demo button would
  push the last "Built for" links below the first screen at 1440x900, so it
  needs a layout pass of its own.
- Checked: the owners card screenshotted at 1440x900 and 390x844 (caption
  reads cleanly into "Read the story", nothing clipped). Wheel-scrolled the
  journey to the platform section and back to scrollY 0 at 1440x900 and
  390x844, normal and reduced motion: chapters 0-9 activate forward and 9-0
  backward, no console errors, no horizontal overflow. Also measured: no
  layout shifts on load and the headline is the largest paint at both
  sizes (4x CPU throttle). check-content passes.

## 2027-01-01 · The pricing answer says prices come from Hoylu's sales team, and the demo is how to get one
Principle: B2B buyers who click "pricing" expect a number, and a page that
sends them off to find none loses trust; when pricing is quote-based, say so
plainly and give the route to a price (NN/g on B2B websites and hidden
pricing; standing guidance, not fetched this run). Source fetched this run:
hoylu.com/pricing lists two plans, Project and Enterprise, each with only a
"Contact Sales" button (mailto:sales@hoylu.com) and no price in the page
text; hoylu.com/meet is the "1:1 demo with a Hoylu sales representative".
Problem shown: the FAQ's "How is Hoylu priced?" answered only "By project or
for your whole organization", and the closing section's secondary link said
"Compare plans and pricing ↗", so a buyer expecting figures left for a page
without any, and nothing told them the demo is where a price comes from.
- index.html: the pricing answer now opens "By project or for your whole
  organization, quoted by Hoylu's sales team: hoylu.com lists what each plan
  includes, not a price." (plan details unchanged, now their own paragraph);
  its demo link reads "Ask for your project's price in a demo ↗". The FAQ
  structured data matches the new answer. The closing link reads "Compare
  plans ↗" (same target). Header and footer "Pricing ↗" unchanged.
  styles.css and script.js unchanged (no ?v bump).
- Checked: the open pricing answer at 1440x900 and 390x844 and the closing
  section at both sizes (screenshots inspected; nothing clipped). Wheel-
  scrolled the journey to the platform section and back to scrollY 0 at
  1440x900 and 390x844, normal and reduced motion: chapters 0-9 activate
  forward and 9-0 backward, no console errors, no horizontal overflow.
  axe-core reports no violations at 1440x900 or 390x844. check-content
  passes.

## 2027-01-01 · Desktop: the design chapters' workspace board reads at full strength, title included
Principle: the words a picture depends on must read at full contrast (WCAG
1.4.3 contrast; NN/g on legibility), and this page already fixed the same
fade on the handover board (12-31 "handover chapter shows the whole
finished building" entry, the edge-band mask). Standing guidance, not
fetched this run: hoylu.com pages could not be fetched (fetch permission
unanswered while unattended), so no copy or claim changed.
Problem shown, measured: in chapters 2-3 (schematic and detailed design) the
oval fade over the drawing reached the workspace board at the box's left.
The board's title, "Project workspace · same tasks, every view" (the point
of both chapters), started at 34-60% opacity and "Whiteboard" at 69-86%, at
every desktop size checked (1024x768 to 2560x1440; worst at 1280x720 and
1366x768). The massing/detailed model's right face also faded to 60-79%.
- styles.css: on side-by-side layouts, scene 2 uses thin edge bands instead
  of the oval (6% left, 10% right, 6% top, 12% bottom), the handover's
  pattern with a narrower left band. Landscape phones and phones keep their
  own masks. styles.css ?v=v5-133 (script.js unchanged).
- Measured: every board title, the tender package and all three bidders at
  100% at 1024x768, 1195x800, 1280x720, 1280x800, 1366x768, 1440x900,
  1536x864, 1680x1050, 1920x1080 and 2560x1440; the model's right edge and
  top now 100% too, its base fades less than before at every size.
- Checked: chapter 2 and 3 screenshots at 1440x900 and 1280x720 (board and
  model whole, nothing clipped). Wheel-scrolled the journey to the platform
  section and back to scrollY 0 at 1440x900 and 390x844 (normal and reduced
  motion, phones with touch), 1280x720 and 1024x768: scenes advance and
  return in order, no console errors, no horizontal overflow.
  check-content passes.

## 2026-12-31 · Footer: "Integrations" stays on the page, like the header's, and the FAQ is listed
Principle: the same label should lead to the same place wherever it appears
(Nielsen's heuristic 4, "Consistency and standards"), people who reach a
footer are often looking for something they missed (NN/g, "Web Page Footers
101", cited in the 12-26 footer entry), and a link shouldn't open a new tab
when the visitor doesn't expect it (NN/g on opening links in new windows).
Standing guidance, not fetched this run; no hoylu.com copy or claim changed.
Problem shown: the header's "Integrations" jumps to this page's "Keep your
master schedule" section (P6, Microsoft Project, demo ask), but the footer's
"Integrations ↗" opened hoylu.com/integrations in a new tab, so a buyer
looking for the P6 answer from the bottom of the page left the page that
holds the demo ask for that question. The footer also had no way to the
FAQ, the header's fifth link.
- index.html (footer only): Product's "Integrations" links #integrations,
  same tab, no ↗ (hoylu.com/integrations stays one click away, from the
  section's "All integrations ↗"). Resources starts with "FAQ" (#faq).
  styles.css and script.js unchanged (no ?v bump).
- Measured: both footer links land their section's top 68-84px from the
  viewport top (under the sticky header), same tab, at 1440x900, 390x844
  and 844x390, normal and reduced motion. Footer +40px on desktop (Resources
  has five rows); unchanged height on phones (it matches "Get started").
- Checked: footer screenshots at 1440x900 and 390x844. Wheel-scrolled the
  journey to the platform section and back to scrollY 0 at 1440x900 and
  390x844, normal and reduced motion: chapters 0-9 activate forward and
  9-0 backward; also 844x390. No console errors, no horizontal overflow.
  check-content passes.

## 2026-12-31 · Hero: the "Built for" chips line up with each other
Principle: items in one group should share one left edge, and a label should
sit apart from the things it labels, so the eye reads a wrapped row as one
list (Gestalt alignment and proximity; NN/g on visual hierarchy). Standing
guidance; no hoylu.com copy or claim changed.
Problem shown, measured: the four team chips (General contractors, Trade
partners, Owners, Design teams) wrapped back under the "Built for" label at
every width checked except 768: the second row started at the label's x
(168 against 231 at 1440x900; 24 against 87 at 390x844), so "Owners" or
"Trade partners" sat where the label is and the row read as two lists.
- index.html: the chips sit in a .role-chip-list of their own beside the
  label (same links, same order, same nav landmark).
- styles.css: above 600px the chips wrap in their own column (a hanging
  indent); at 600px and narrower the label takes its own line above the
  chips, like "Read how they plan with Hoylu" above the customer names.
  styles.css ?v=v5-132 (script.js unchanged).
- Measured: every row starts at the same x at 1920, 1440, 1280, 1024, 768,
  390 and 360. Height: unchanged on desktop (the row ends at 894 of 900 at
  1440x900, still in the first screen); +27px at 390 (label line), -17px at
  360 (three chip rows became two).
- Checked: hero screenshots at 1440x900 and 390x844. Wheel-scrolled the
  journey to the platform section and back to scrollY 0 at 1440x900,
  390x844 and 844x390, normal and reduced motion: chapters 1-9 activate
  both ways, no console errors, no horizontal overflow. check-content
  passes.

## 2026-12-31 · Phones: the source links line up with their text
Principle: keep things aligned and keep line spacing even, so a link reads
as part of the text above it and not as a stray element (Gestalt
alignment and proximity; the same rule as the 12-31 "stray dot" entry).
Standing guidance. hoylu.com and the live site couldn't be reached from
this run's network, so no copy or claim changed.
Problem shown: at 390x844, the closing section's "See their results ↑"
(an inline-block with 6px of padding, there to make the tap target bigger)
shared the last line of the customer-names sentence, so that line sat a few
px lower than the rest. Below it, the customers' "All customer stories ↗"
and integrations' "All integrations ↗" source links wrapped onto their own
line but kept the 6px gap meant to follow "hoylu.com.", so they started 6px
right of the text's left edge (30px against 24px; 26 against 20 at 360).
- styles.css: ".close-proof a" is display: table and centred, so it sits on
  its own line at every width, as it already did on desktop (same padding
  and tap area). At 600px and narrower ".fine .text-link" gets its own line,
  flush left. Above 600px the link still fits after the sentence (checked at
  601 and 768). styles.css ?v=v5-131 (script.js unchanged).
- Measured: link offsets from their paragraph 0px on phones (were 6px). The
  closing link is centred at 1440, 768, 390 and 360 (218px from the left in
  a 576px block at 1440).
- Checked: screenshots of the three lines at 1440x900 and 390x844. Wheel-
  scrolled the journey to the platform section and back to scrollY 0 at
  1440x900 and 390x844, normal and reduced motion: chapters 0-9 activate
  both ways, no console errors, no horizontal overflow. I looked at the
  phone hero after scrolling back and at chapter 6 with reduced motion at
  1440x900. check-content passes.

## 2026-12-31 · Desktop: the chapter picker names the chapter you're reading
Principle: navigation should say where you are without making you hunt for
it (Nielsen's heuristic 1, "Visibility of system status"), and icons or dots
that only reveal their meaning on hover are "mystery meat" navigation (NN/g
on hover-only labels and unlabelled dot indicators). Standing guidance;
hoylu.com could not be fetched this run (fetch permission unanswered for
/meet/, /hoylu-for-construction/ and /success-stories/), so no copy or
claim changed.
Problem shown: on desktop the nine circles on the right are the only place
the sub-chapters ("Mark it done", "Rain stops the pour", "Settle the order",
"Clear reporting") are named, but their names showed only on hover or
keyboard focus. The stage rail above the drawing names only the five
phases, so four chapters in a row read as just "Construction".
- styles.css: at 1200px and wider, the current chapter's circle keeps its
  name showing beside it, in the hover label's style with the picker pill's
  outline, scaled back to 12px (the current circle is drawn at 1.35x).
  Other circles still name themselves on hover and focus. Narrower desktop
  and landscape-tablet layouts keep hover-only labels: at 1024px a standing
  label covered the design pull plan card (chapter 3) and the drywall
  sticky (chapter 7). styles.css ?v=v5-130 (script.js unchanged).
- Measured: labels 88-141px wide, ending 24px left of their circle, at
  1200, 1440 and 1920px; at 1024px they stay hidden until hovered.
- Checked: screenshots of all nine chapters inspected at 1200x800,
  1440x900, 1920x1080 and 1024x768 (the label sits on the drawing's edge and
  covers no board text or tag at 1200 and wider), plus chapter 6 with
  reduced motion at 1440x900. Wheel-scrolled the journey to the platform
  section and back to scrollY 0 at 1440x900 and 390x844, normal and reduced
  motion: chapters 0-9 activate both ways, every chapter's name shows in
  turn at 1440, none on phones (the picker stays hidden there), the picker
  is off at the hero, no console errors, no horizontal overflow.
  check-content passes.

## 2026-12-31 · Gilbane's quote links to the hoylu.com page that publishes it
Principle: every customer quote must be checkable at its source (this
playground's ground rules: only what hoylu.com publishes, linked to the
source), and a source link should land where the claim is, not on a page
the visitor has to search (NN/g, "Information scent"). Source read this run:
https://www.hoylu.com/hoylu-for-construction/ (fetched 2026-12-31), section
"Hear from our 130,000+ users", which carries Scott Carrico, "Scheduling
Executive at Gilbane Building Company": "We use Hoylu on a $2.5 billion
healthcare project and it is working great for the trade partners and
staff."
Problem shown: the customers section's Gilbane quote linked "As quoted on
hoylu.com" to the hoylu.com homepage, and runs since 12-30 logged it as
unverified because no page read carried his words. It is now verified: the
wording, name, title and company on this page match the published quote
word for word (title kept in this page's sentence case).
- index.html: the link points to /hoylu-for-construction/ and reads "As
  quoted on Hoylu for construction". HTML only, no ?v= bump; no drawing
  changed, so the generator wasn't run.
- Checked: screenshots of the quotes inspected at 1440x900 and 390x844 (the
  link fits on one line in its card at both, nothing clipped). With touch
  at 390x844, a tap 8px above and below the link lands on it (the existing
  coarse-pointer hit area). Wheel-scrolled the journey to the platform
  section and back to scrollY 0 at 1440x900 and 390x844, normal and reduced
  motion: chapters 1-9 activate both ways, no console errors, no horizontal
  overflow at any step. check-content passes.
- Also on that page, not used yet: John Kyle (Chandos), "We have been using
  Hoylu for four years with outstanding results!"

## 2026-12-31 · Phones: the reporting chapter's "Why work slipped" shows all three reasons, not two and a ghost
Principle: in scrollytelling the picture has to show what the words claim
(TRAJECTORY.md principle 4, "Phones first"), and nothing in it should be
clipped or unreadable (this playground's ground rules). Standing guidance;
hoylu.com could not be fetched this run (fetch permission unanswered for
the homepage and /meet/), so no copy or claim changed.
Problem shown, measured: chapter 8 ("Daily planning becomes clear
reporting") says work slips for reasons the report rolls up, but on phones
the Insights card's last rows sat in the drawing's bottom fade. At 390x844
and 414x896 "Crew" was a ghost; at 375x667 and 360x740 "Why work slipped"
was dim and Weather, Materials and Crew all but gone (the 12-25 entry noted
Crew as "softened by the fade"). The card was 198 units tall with 15-19
units of spare gap above and below its donut, framed from y 76-78.
- scripts/hoyluv5-site.py, simplify_insights: the card closes up 12 units:
  donut and legend up 5, "Why work slipped" up 11, its three bars up 12;
  nothing resized or removed. Re-ran the generator (the journey drawing and
  the platform section's "Understand performance" picture both change).
- script.js, chapter 8 camera: phone and short frames start at the card's
  top edge (y 82 and 84, were 76 and 78). ?v=v5-129 for script.js
  (styles.css unchanged).
- Measured with the chapter active (screenshots at 2x): 390x844 and
  414x896 all three bar names read, Crew only slightly softened; 375x667
  "Why work slipped" and Weather now read (Materials and Crew still fade:
  the room above the words is too short at the zoom that keeps 9.5px text);
  360x740 Weather and Materials read, Crew fades.
- Checked: chapter 8 screenshots at 1440x900 (card sits in the board, clear
  of its edges) and 390x844 normal and reduced motion; the platform
  "Understand performance" picture at 1440x900 and 390x844. Wheel-scrolled
  the journey to the platform section and back at 1440x900 and 390x844,
  normal and reduced motion: chapters 0-9 activate both ways, no console
  errors, no horizontal overflow. axe-core (WCAG 2.2 AA + best practice):
  no violations at 1440 and 390, after the change.
  check-content passes.

## 2026-12-31 · The design card's heading matches the "Design teams" link that leads to it
Principle: a link's words should match the heading it lands on, so the
visitor knows they arrived where they meant to (NN/g, "Information scent";
the same rule behind the 12-30 heading entries), and a heading should sit
with its own text (Gestalt proximity). Standing guidance; hoylu.com could
not be fetched this run (fetch permission unanswered for /success-stories/,
/getting-started/ and /meet/), so no claim changed. The new name follows
hoylu.com's own page title, "Hoylu for design and design build firms"
(cited in the 12-21 design-card entry), and this page's footer link
"Design and design-build".
Problem shown, measured: the hero's "Built for" chip says "Design teams",
the card's link says "Hoylu for design teams", the footer says "Design and
design-build", but the card the chip jumps to was headed "Architects and
design-build teams", the one team whose heading didn't start with its
chip's words. On desktop that heading wrapped to two lines at every window
from 1100 to 1920px, and because the side-by-side cards line up row by row
(12-23), "Owners and developers" then floated 30px above its own text
instead of 8px.
- index.html: the heading reads "Design and design-build teams".
  scripts/hoyluv5-site.py: the design vignette's docstring says the same
  (no drawing changed, so the generator wasn't run). HTML only, no ?v= bump.
- Measured heading-to-text gaps: 8px on all four cards at 1100, 1180, 1280,
  1366, 1440, 1536 and 1920px (owners was 30px at each before); 1024px
  still wraps the design heading as before. Phones unchanged in layout.
- Checked: screenshots of the solutions section inspected at 1440x900 and
  390x844. Wheel-scrolled the journey forward and back at 1440x900 and
  390x844, plus reduced motion at both: every scene activates both ways, no
  console errors, no horizontal overflow. check-content passes.

## 2026-12-31 · The customers section says what kinds of project its results come from
Principle: social proof persuades most when it comes from people like the
reader (Cialdini's "similarity" in social proof, Influence ch. 4), and a
section should say what it holds before the details (NN/g, "Inverted
pyramid"). Standing guidance; hoylu.com could not be fetched this run
(fetch permission unanswered for the homepage and /success-stories/), so
the new line only restates projects the page already cites, each with its
hoylu.com story link.
Problem: the journey tells one building's story, so a rail, civil or
retrofit buyer reaches "Real projects. Published results." still asking
"is this for work like mine?". The section went straight from its heading
to four figures; the range of project types (hospital redevelopment,
hospital MEP retrofits, a rail line, a wastewater project) was only
discoverable by reading every result and quote.
- index.html: a one-line lede under the heading: "Hospital redevelopments
  and retrofits, a rail line, a wastewater project: what changed when these
  teams planned the work in Hoylu, as their published stories tell it."
  (EllisDon Royal Columbian, Swinerton healthcare MEP retrofits, Gilbane
  healthcare quote, Sweco East Link, Veidekke Sickla; all already on the page.)
- styles.css: .proof-lede, same measure and size as the integrations lede.
  ?v=v5-128 for styles.css (script.js unchanged).
- Checked: lede measured at 1440x900, 1024x768, 820x1180, 390x844 and
  320x640 (no horizontal overflow; 3-6 lines, 34px above the results);
  screenshots inspected at 1440x900 and 390x844. Wheel-scrolled the journey
  forward and back at 1440x900 and 390x844, plus reduced motion at both:
  every scene activates both ways, no console errors, no horizontal
  overflow. axe-core (WCAG 2.2 AA + best practice): no violations at 1440
  or 390. check-content passes.

## 2026-12-31 · Desktop: the handover chapter shows the whole finished building, clear of the chapter picker
Principle: the end of a story is its payoff, so the picture that closes it
should show the outcome whole; and controls laid over content must not hide
it (WCAG 2.2 SC 2.4.11, focus not obscured, applies the same idea to
focus). Standing guidance; hoylu.com could not be fetched this run (fetch
permission unanswered for the homepage and /success-stories/), so no copy
or claim changed.
Problem shown, measured: "Deliver what you planned" (chapter 9) is the
journey's last picture, right above "That's one project, first sketch to
handover" and its demo button. From 1440px windows up, the camera frame's
right edge lands on the window's edge, where the chapter picker floats, so
the finished building's right face ran under the picker and off-screen
(1440x900: building to 1422px, picker from 1391px; 1920x1080: to 2116px of
drawing past a 1920px window). The delivered building read as cut in half.
- script.js: the desktop handover frame is 850 drawing units wide from
  x -110 (was 810 from -120). The building now ends 19-85px left of the
  picker at 1280, 1366, 1440, 1536, 1680, 1920 and 2560px windows; the board
  is about 5% smaller. Shifting the frame instead (tried first) faded the
  board's "Handover" and "Open".
- styles.css: every desktop handover frame takes the thin edge bands that
  narrow frames and chapters 7-8 already use, not the oval. With the wider
  frame the oval faded the board title's first letters to 54-70%
  (computed at 1280-1920px); in the bands it stays at 100%. Chapter 8 to 9
  no longer swaps mask shapes mid-move. ?v=v5-127 for both files.
- Phones, portrait tablets and 1024-1194px windows (narrow frame) are
  unchanged; screenshots at 390x844 and 1024x768 match before.
- Checked: chapter 9 screenshots inspected at 1280x720, 1440x900, 1536x864
  and 1920x1080, plus reduced motion at 1440x900. Wheel-scrolled the journey
  forward and back at 1440x900, 1920x1080 and 390x844, plus reduced motion
  at 1440 and 390: all ten chapter scenes activate both ways, no console
  errors, no horizontal overflow. check-content passes.

## 2026-12-31 · The hero's six customer names show they open a story, with the same ↗ as every other story link
Principle: links that do the same job should look the same, and a link that
opens a new tab should say so (Nielsen's heuristic 4, consistency and
standards; NN/g "Opening links in new browser windows and tabs"; WCAG
technique G201). Standing guidance; hoylu.com and its /meet/ page could not
be fetched this run (fetch permission unanswered), so no copy or claim
changed. go.hoylu.com/construction-planning-software was read: it leans on
named customers (logos and G2 reviews) right under its demo button, the same
job these tiles do here.
Problem shown, measured: the six name tiles under the hero's proof
(Chandos Construction ... AFRY) each open that customer's hoylu.com story in
a new tab, but they were the page's only new-tab links without the ↗ arrow,
so they read as plain labels, the same bordered shape as the in-page
"Built for" chips beside them. On a phone nothing hinted they were tappable.
- index.html: each tile's name ends in a small ↗ (aria-hidden; the
  screen-reader text "story (opens in a new tab)" is unchanged). The arrow
  follows the last word with a no-break space, so two-line names keep it.
- styles.css: the arrow takes the link blue. Under 390px a tile is too
  narrow for "Construction ↗", so the arrow sits in the tile's top-right
  corner instead; under 340px the names drop to 11px, which also fixes a
  pre-existing fault: "Construction" ran 4px past each side of its border
  at 320px. ?v=v5-126 (script.js unchanged).
- Checked: tile heights identical to before at 320, 360, 375, 390, 430,
  700, 768, 820, 1024x768, 1024x1366, 1280, 1366, 1440, 1920 and phones held
  sideways (844x390); no arrow splits from its word; no text past a tile's
  border at any of those widths (measured). Tile screenshots inspected at
  320, 390 and 1440, and the first screen at 1440x900 and 390x844.
  Wheel-scrolled the journey forward and back at 1440x900 and 390x844, plus
  reduced motion at both: chapters 0-9 activate both ways, no console
  errors, no horizontal overflow. check-content passes.

## 2026-12-31 · Portrait tablets: customer results and quotes sit two to a row, at a readable line length
Principle: body text reads best at roughly 45-75 characters a line; much
longer lines make the eye lose its place on the return sweep (Baymard
Institute, "Readability: the optimal line length"; Butterick's Practical
Typography, "Line length"). Standing guidance; hoylu.com could not be
fetched this run (fetch permission unanswered for the homepage and
/success-stories/), so no copy or claim changed.
Problem shown, measured: from 700 to 960px wide, and on large tablets held
upright (to 1100px), the four results and two quotes in the customers
section stacked one per row across the full width. A result's text ran up
to ~80 characters a line at 744-834px and ~96 at 1024x1366, and the
section's demo ask ("Planning a project like these?") sat 1,450-1,490px
below the section's top, a screen and a half of scrolling on those tablets.
- styles.css: results and quotes stay two per row down to 700px; one per
  row is for phones (699px and narrower) only. Desktop unchanged.
  ?v=v5-125 (script.js unchanged).
- Checked: two columns at 700, 744, 768, 820, 834 and 1024x1366; result
  text now ~32-48 characters a line, the big figures stay on one line, and
  the demo ask moves up to 1,027-1,122px (390px narrower in every case).
  Phones (390, 699) and desktop (1024x768, 1100, 1440) measure exactly as
  before. Screenshots inspected at 700x1000, 820x1180 and 1024x1366, and the
  print view at 794px (two columns, readable). Wheel-scrolled the journey
  forward and back at 1440x900, 820x1180 and 390x844, plus reduced motion
  at 1440 and 390: chapters 0-9 activate both ways, no console errors, no
  horizontal overflow. check-content passes.

## 2026-12-31 · Desktop: "Hoylu for general contractors ↗" reads on one line, like the other team links
Principle: links that do the same job should look the same (Nielsen's
usability heuristic 4, consistency and standards). Standing guidance;
hoylu.com could not be fetched this run (fetch permission unanswered for
the homepage and /meet/), so no copy or claim changed.
Problem shown, measured: in the solutions section, the GC card's link to
Hoylu's general-contractor page needs 322px on one line, but its text
column was 300-315px at 1366-1920px windows (the drawing column grows to
190px there). It broke into "HOYLU FOR GENERAL / CONTRACTORS ↗" (61px tall)
while the trade, owner and design links sit on one line (44px).
- styles.css: the team drawings' column tops out at 176px (was 190), so
  the text column is 324-331px and the link holds one line. ?v=v5-124
  (script.js unchanged).
- Checked: link height 44px for all four cards at 1101, 1180, 1280, 1366,
  1440, 1536, 1680, 1920 and 2560px. 1024px (landscape tablets) still
  balances it over two lines: its column is 300px whatever the cap.
  Solutions screenshots inspected at 1440x900, 1920x1080 and 390x844
  (phones unchanged). Wheel-scrolled the journey forward and back at
  1440x900, 1920x1080, 1366x768 and 390x844, plus reduced motion at 1440
  and 390: chapters 0-9 activate both ways, no console errors, no
  horizontal overflow. axe-core: no violations at 1440 or 390 (run before
  the change). check-content passes.

## 2026-12-31 · Desktop: the hero's crane stands clear of the stage names
Principle: the first screen's picture should show its subject whole, and
words should never sit on the drawing's lines (the same rule the rail's soft
patch and the 2026-12-26 "chapter picker" entries follow; NN/g "First
impressions matter": visitors judge a page within seconds of the first
screen). Standing guidance; hoylu.com could not be fetched this run (fetch
permission unanswered for the homepage and /meet/), so no copy or claim
changed.
Problem shown, measured: the hero framed the drawing in the whole box, but
the stage rail sits over the box's top ~40px. On the commonest laptop and
desktop screens the crane's peak and counterweight ran up under the stage
names: crane top 33px above the rail's bottom at 1280x720 and 1366x768, 31px
at 1536x864, 6px at 1920x1080, while 59-109px of empty plaza showed under
the ground.
- script.js: the hero's desktop frame is centred in the part of the box
  below the rail (12px under the stage names), and is 20 units shorter
  (740, was 760; the cut is empty plaza under the mixer). Phones and every
  later chapter frame as before. ?v=v5-123 (styles.css unchanged).
- Checked: crane top now 16-100px under the rail at 1024x768, 1101x800,
  1280x720, 1366x768, 1440x900, 1536x864, 1680x1050, 1920x1080 and
  2560x1440; the mixer stays 65px or more above the box's bottom edge.
  Hero screenshots inspected at 1280x720, 1440x900, 1920x1080 and 390x844
  (phone unchanged). Wheel-scrolled from the top to the platform section and
  back at 1440x900, 1280x720 and 390x844, normal and reduced motion: every
  scene activates both ways, the hero frame returns with the crane clear, no
  console errors, no horizontal overflow. check-content passes.

## 2026-12-31 · Header: "Pricing ↗" and "Log in ↗" get the space before their arrow
Principle: the arrow marks a link that leaves the page, so it should read as
a mark beside the word, spaced the way every other "↗" on the page is
(Butterick's Practical Typography: keep consistent word spacing, and
letterspaced caps need their spaces kept, not squeezed). Standing guidance;
hoylu.com could not be fetched this run (fetch permission unanswered for
the homepage and /meet/), so no copy or claim changed.
Problem shown, measured: header links are flex boxes, and flex drops the
space between "Pricing" and its arrow. Measured from the last letter to the
arrow: 0px for "Pricing" and "Log in" at every width from 1041 to 1440px
and in the phone menu, so they read "PRICING↗" and "LOG IN↗". The demo
buttons on the page keep 10px, and text links 8px.
- styles.css: header links get a 6px gap, so the arrow sits a space after
  the word, desktop and phone menu. ?v=v5-122 (script.js unchanged).
- Checked: arrow gap measured 6px at 1041, 1060, 1100, 1180, 1181, 1280
  and 1440px and in the open phone menu at 390x844; the desktop header
  stays one row with no overlap down to 1041px (demo button ends 28px
  inside the header at 1041). Header screenshots inspected at 1041, 1440
  and 390 (menu open). Wheel-scrolled from the top to the platform section
  and back at 1440x900 and 390x844, normal and reduced motion: chapters
  0-9 activate both ways, no console errors, no horizontal overflow.
  Section screenshots (platform to contact) at 1440 and 390 show no errors.
  Also ran, no change needed: WCAG 1.4.12 text spacing (no clipped text at
  1440 or 390), forced colours (hero, platform, solutions, contact) and
  load metrics (CLS 0, LCP is the headline). check-content passes.

## 2026-12-31 · Feature lists no longer end a line on a stray dot
Principle: line breaks should fall between items, never leave a separator
hanging (Butterick's Practical Typography, "keep separators with what they
separate"; the same reason the 2026-12-24 entry stopped method names
splitting). Standing guidance; no hoylu.com copy or claim changed.
Problem shown, measured: the hero's methods line and each chapter's
"In Hoylu" line separate items with " · ". Where a line wraps, the dot
stayed at the end of the line: at 1440x900, 1100x800 and 820x1180 the hero
read "Takt ·" and chapters 1, 4, 8 and 9 ended lines on "meeting notes ·",
"look-ahead ·", "(PPC) ·" and "inspection scheduling ·"; at 390x844 chapter
2 ended "kanban ·". The chapter lines were plain text, so "sequence
planning" or "weekly work plans" could also split across two lines.
- index.html: each "In Hoylu" line is a list (role=list, aria-label
  "In Hoylu"), one item per feature, like the hero's methods list; the
  visible "In Hoylu:" label is hidden from screen readers so it isn't read
  twice. Words unchanged.
- styles.css: both lists are wrapping flex rows; each item stays on one
  line and its dot is drawn in the gap to its left, and the list clips its
  left edge, so an item that starts a new line takes its dot out of view.
  Dots use CanvasText in forced colours. ?v=v5-121 (script.js unchanged).
- Checked: measured every dot at 1440x900, 1100x800, 820x1180, 390x844,
  360x740 and 320x568: a dot shows only between two items on the same line,
  and no item runs past its list. Screenshots of the hero list and chapters
  1, 4 and 8 inspected at those widths, and chapter 8 at 1440x900 and
  390x844. Wheel-scrolled from the top to the platform section and back at
  1440x900 and 390x844 (normal and reduced motion): chapters 0-9 activate
  both ways, no console errors, no horizontal overflow. check-content passes.

## 2026-12-31 · Desktop: each team's drawing sits beside its team name
Principle: proximity (Gestalt; NN/g "Proximity principle in visual design"):
a picture placed next to a heading reads as that heading's label, and a
picture beside unrelated text reads as decoration. Standing guidance;
hoylu.com could not be fetched this run (fetch permission unanswered for the
homepage, /success-stories/ and /meet/), so no copy or claim changed.
Problem shown, measured: in the solutions section's two-column layout
(1101px and up, and landscape 961-1100px) each team drawing was centred on
the whole card, so it started 80-118px below the team name (1440x900: 81,
109, 80, 100px; 1100x800: 95, 118, 99, 116px) and sat beside the customer
quote. Tablets and phones already put the drawing level with the name, so
the same card read two ways depending on the screen.
- styles.css: in the subgrid layout the drawing aligns to the top of the
  card (align-self: start), level with the team name; the rows still line
  up across each pair of cards. ?v=v5-120 (script.js unchanged).
- Checked: offset from team name to drawing measured 0px for all four cards
  at 1440x900, 1100x800 and 820x1180; 390x844 unchanged (drawing centred on
  the name, as before). Solutions screenshots inspected at 1440, 1100, 820
  and 390px. Wheel-scrolled from the top to the platform section and back
  at 1440x900 and 390x844 (normal and reduced motion): chapters 0-9
  activate both ways, no console errors, no horizontal overflow. axe: 0
  violations at 1440x900 and 390x844. check-content passes.

## 2026-12-31 · The handover board's closed issues show Hoylu's tick, not only a green stripe
Principle: status shouldn't be carried by colour alone (WCAG 1.4.1 Use of
color), and the drawing should use Hoylu's own task-card vocabulary: a status
notch in the card's bottom-right corner with an icon in it (tick = complete),
as the journey's task cards already do (measured from Hoylu's task card, see
scripts/hoylu-site.py layer_cards). Standing guidance; no hoylu.com copy or
claim changed.
Problem shown, measured: on phones chapter 9 frames only the board's Done
column, and its "Done" header sits under the stage rail (390x844: header
85-100px, rail 73-103px; 375x667, 360x740 and 390x664 hide it under the
9.5px floor). The chapter is about issues moving until they're done, but the
three cards said "done" only through a thin green stripe.
- scripts/hoyluv5-site.py: each issue card's stripe rises into Hoylu's status
  notch, with the tick in it (drawing regenerated).
- styles.css: the tick shows on the issue already in Done and fades in on the
  other two once they arrive (after the move; instant with reduced motion);
  scrolling back to chapter 8 hides it again. ?v=v5-119 (script.js unchanged).
- Checked: chapter 9 screenshots inspected at 390x844 (normal and reduced
  motion), 375x667 and 1440x900 (all three ticks read; desktop still shows
  the Open / In progress / Done headers). Tick opacity measured forward
  (1, 1, 1) and back at chapter 8 (0, 0, 1) at 390x844, 375x667, 768x1024 and
  1440x900. Wheel-scrolled from the top to the platform section and back at
  1440x900 and 390x844 (normal and reduced motion): every scene activates both
  ways, no console errors, no horizontal overflow. check-content passes.

## 2026-12-31 · The header's demo button is no longer the smallest text in the header
Principle: the one persistent conversion button should read at least as
strongly as the links around it (visual hierarchy: the primary action is
the most prominent item in the navigation bar; the page already sets every
other demo button at 13px for this reason, see the 2026-12-23 and 2026-12-24
entries). Standing guidance; hoylu.com could not be fetched this run (fetch
permission unanswered for the homepage and /success-stories/), so no copy
or claim changed.
Problem shown, measured: the header's "Request a demo" ("Demo" on phones)
was set at 11px, smaller than the 12px nav links and the 12px Menu button
beside it, and smaller than the page's other demo buttons (13px). It is the
only demo button that stays on screen the whole way down.
- styles.css: .header-demo is 13px with .12em tracking, like the other demo
  buttons. To pay for the wider label: from 1181px the nav links sit 26px
  apart (were 30px), so the logo keeps its ~30px of room (33px now); at
  1041-1180px the links sit 14px apart (were 16px) and the button's padding
  is 16px (was 18px), logo room 30px at 1041px; under 360px the button's
  padding is 10px (was 12px) so Menu stays inside the 20px margin.
  ?v=v5-118 (script.js unchanged).
- A first try at 13px without the gap changes wrapped "Log in" onto two
  lines at 1440x900 (seen in a screenshot); that is what the gap changes fix.
- Checked: header measured at 19 widths from 320 to 1920px and 4 sideways
  phones (667-932 x 390): one row, every item 44px tall (nothing wraps),
  no overflow, Demo and Menu inside the margins. Header screenshots
  inspected at 1440, 1041, 390 and 320px. Wheel-scrolled from the top to
  the platform section and back at 1440x900 and 390x844 (normal and reduced
  motion), 1041x800 and 320x568: chapters 0-9 activate both ways, no
  console errors, no horizontal overflow. check-content passes.

## 2026-12-31 · Desktop: the chapter picker sits on its own pill, not on the building's lines
Principle: a navigation control must read as separate from the content it
sits on (WCAG 1.4.11 non-text contrast intent, and the scrollytelling rule
that the picture carries the step: nothing should look like part of the
drawing that isn't). Standing guidance; hoylu.com was read this run
(/meet/, the P&H and W. M. Jordan stories, go.hoylu.com's construction
planning landing page) looking for unused published proof or demo details;
nothing new or usable turned up (/meet/ still gives no demo length or
follow-up), so no copy or claim changed.
Problem shown: on desktop and landscape tablets the chapter picker's nine
circles sit fixed 30px from the right edge, where the construction drawing
runs to the edge. In chapters 4-9 (seen at 1440x900, 1920x1080 and
1024x768) the circles and their joining line lay across the crane mast and
the building's facade lines, so the picker read as part of the drawing and
the unread (outlined) circles were hard to pick out.
- styles.css: .chapter-nav gets a navy pill behind the circles
  (rgba(27,34,54,.82), a faint blue hairline, 12px/8px padding) and moves
  from right 30px to 21px so the circles stay where they were (35px from
  the edge, was 36). Circles, colours, hover labels, focus ring and the
  forced-colours rules are unchanged. ?v=v5-117 (script.js unchanged).
- Checked: screenshots of chapters 4 and 8 inspected at 1440x900 (normal and
  reduced motion), 1920x1080 and 1024x768: the pill separates the circles
  from the drawing; hover label and keyboard focus ring inspected at
  1440x900 (both clear of the pill). Wheel-scrolled from the top to the
  platform section and back at those sizes plus 390x844 (normal and
  reduced motion) and 844x390: chapters 1-9 activate both ways, the hero is
  active at the top, no console errors, no horizontal overflow. Phones and
  sideways phones still hide the picker (the stage rail shows the stage).
  check-content passes.

## 2026-12-31 · 375x667 phones: "Settle the order together" names its trades
Principle: in scrollytelling the picture carries the step, and on phones a
closer, readable crop beats a shrunken whole (the same reasoning as the
2026-12-27 "short" crop runs). This closes the item the 2026-12-27 run left
open ("375x667 still shows 'Settle the order' without names"). hoylu.com
could not be fetched this run (the fetch permission went unanswered for the
homepage, /success-stories/ and /meet/), so no copy or claim changed.
Problem shown, measured: on a 375x667 phone (iPhone SE/8 size) chapter 7
leaves the drawing 146px of room. Its short frame would not crop below 174
drawing units, so the camera landed at 0.84px per unit and every card title
fell under the 9.5px floor (hidden). The chapter about six trades agreeing
an order showed six nameless coloured bars. 390x664 and taller phones named
all six.
- script.js: chapter 7's short frame is [26, 94, 348, 150, 0.92] (was
  [26, 86, 348, 174, 0.92]): it may crop down to 150 units, centred 4 units
  higher so the top card clears the stage rail. ?v=v5-114.
- Now: 375x667 names all six cards (Framing to Drywall clear, Inspection
  under the fade, as on 390x844), normal and reduced motion. 390x664 and
  390x844 still name all six; their crop moved by 4 units at most.
  412x780 is unchanged. Not fixed: 360x640 and 320x568 (96-106px of room)
  still show the cards without names; a crop that small would cut half the
  board.
- Checked: chapter 7 screenshots inspected at 375x667 (normal and reduced
  motion), 390x664 and 390x844, with touch emulation. Card names measured
  inside the drawing at all three sizes. Scrolled from the top through the
  journey to the platform section and back to the top at 1440x900 and
  390x844 (normal and reduced motion) and 375x667: chapters 0-9 activate
  both ways, no console errors, no horizontal overflow. Desktop uses a
  different frame and is untouched. check-content passes.

## 2026-12-31 · Reduced motion: "Settle the order together" shows the project manager holding plumbing, not pointing at empty board
Principle: reduced motion should show the same end state the animation
reaches (WCAG 2.3.3 intent: the still version carries the same meaning).
Chapter 7's point is that the project manager moves plumbing into place and
the trades agree; the still version should show that, not a stray cursor
(standing guidance; no hoylu.com copy or claim changed, so nothing was
re-read from hoylu.com this run).
Problem shown: with reduced motion on, chapter 7 jumps straight to the
agreed order, but the cursors were placed against the old card positions.
The project manager's orange cursor sat on empty board below and left of
the cards (seen at 390x844), and the drywall lead's cursor was left behind
where drywall used to be.
- script.js: in the reduced-motion branch of chapter 7's sequence, after the
  cards take their agreed places, the project manager's cursor moves to its
  grip on plumbing and the drywall lead's cursor to its place on drywall,
  where the animated version ends. ?v=v5-113.
- Checked: settled cursor positions are identical with and without reduced
  motion at 390x844 and 1440x900 (measured); screenshots of chapter 7
  inspected at both sizes with reduced motion ("Project manager" tag on
  plumbing, "Drywall" by the drywall card). Wheel-scrolled the whole page
  forward and back at both sizes, normal and reduced motion: chapters 0-9
  activate both ways, no console errors, no horizontal overflow.
  check-content passes.

## 2026-12-31 · Large tablets held upright get the tablet layout: the journey's boards read at twice the size
Principle: TRAJECTORY.md's "if a detail can't be read, cut it or zoom in",
and the layout rule behind the portrait-tablet run of 2026-12-23: on a tall
screen the drawing belongs above the words, full width, not in a narrow
column beside them (standing guidance; hoylu.com could not be fetched this
run, fetch permission unanswered for the homepage and /success-stories/, so
no copy or claim changed).
Problem shown, measured: the tablet layout stopped at 960px wide, so a
12.9-13" iPad held upright (1024x1366; 1032x1376 for the newest) got the
desktop side-by-side layout: a ~500px drawing column beside the text, with
roughly half of each screen empty above and below. Board words were small:
median 9.7px in chapters 2-3, 11.5px in chapters 7-9 (smallest 7.9px), and
the site's floating labels 7.9px, where an 834x1194 iPad (tablet layout)
already shows them at about twice that.
- styles.css: every phone/tablet query (max-width: 960px ...) gets a second
  query for screens 961-1100px wide with an aspect ratio of 4:5 or taller,
  and every desktop query (min-width: 961px ...) is split so those screens
  are left out (min-width: 1101px, or 961px+ and wider than 4:5). Done by a
  mechanical rewrite of 74 media queries; landscape-phone queries
  (max-height: 500px) are untouched. ?v=v5-116.
- script.js: isPhone uses the same two queries, so the camera, label
  hiding and pinned cards follow the CSS. ?v=v5-112.
- Now at 1024x1366 (and 1032x1376): chapter 2's tender board median 23.3px
  (was 9.7), chapter 3's planning board 15.5px (was 9.7, smallest 12.6),
  chapters 7, 8 and 9: 23.8, 20.4 and 19.6px (were 11.5).
- Unchanged, checked by pixel comparison of settled screenshots (reduced
  motion, hero, chapters 3 and 7, FAQ): 1024x768, 1366x1024 (the same iPad
  sideways), 1440x900, 1100x1200 (portrait but wider than 4:5), 768x1024,
  390x844 and 844x390. Only the hero's looping figures differ.
- Trade-off: a desktop browser window 961-1100px wide and much taller than
  wide (a rotated monitor, say) also gets the tablet layout; that is the
  layout this shape suits.
- Checked: every chapter settled at 1024x1366, normal and reduced motion,
  screenshots inspected (each board and label reads, chapter text below,
  nothing clipped); hero, platform, solutions and closing inspected too.
  Wheel-scrolled from the top through the journey to the platform section
  and back at 1024x1366, 1032x1376, 1440x900, 390x844 and 844x390, normal
  and reduced motion: chapters 1-9 activate both ways, the hero is active
  at the top, no console errors, no horizontal overflow. axe-core reports
  no violations at 1440x900 and 390x844. check-content passes.

## 2026-12-31 · Small laptops and landscape tablets: the design-phase planning board reads, chapters 2-3
Principle: the same rule as the chapters 7-9 run, TRAJECTORY.md's "if a
detail can't be read, cut it or zoom in"; the board "Project workspace ·
same tasks, every view" is the page's proof of what Hoylu does in design,
and at small-laptop widths its view names were unreadable. This picks up
that run's "Not done" item (standing guidance; no hoylu.com copy or claim
changed, so nothing was re-read from hoylu.com this run).
Problem shown, measured: at 1024x768 the schematic and detailed design
chapters kept the desktop frame in a 543px drawing box: the board's view
names, the tender package and "Bidder A-C" had a median size of 5.9px
(smallest 4.8px), against 9.4px at 1440x900.
- script.js: chapter 2's camera and its detailed-design beat get a narrow
  frame, [-31, -45, 480, 540]: the planning board and the tender package,
  with the design model out of frame (its "Detailed design model" pill is
  hidden there, as chapter 7's is). Both chapters share it, so the camera
  holds still from 2 to 3. ?v=v5-111.
- Now: 1024x768 median 9.7px (smallest 7.9px), 1112x834 10.6px, 1194x834
  11.7px. 1280x800 and wider, phones and landscape phones (844x390,
  932x430) keep their frames (same word sizes as before, measured).
- Caught while checking: a first, shorter frame (420 units tall) also won
  on landscape phones and pushed the board's title under their stage rail
  and the tender pill out of view; the 540-unit frame does not win there.
- Trade-off: at 1024-1194px the detailed design chapter shows the board
  and the model's edge, not the whole model.
- Checked: chapters 2 and 3 settled, screenshots inspected at 1024x768,
  1194x834, 1440x900, 390x844 and 844x390 (and 1024x768 reduced motion).
  Wheel-scrolled the journey to the end and back to the top at 1024x768,
  1440x900, 390x844 and 844x390, normal and reduced motion: every scene
  activates both ways, the hero is active at the top, no console errors,
  no horizontal overflow. check-content passes.

## 2026-12-30 · Small laptops and landscape tablets: the construction boards read, chapters 7-9
Principle: TRAJECTORY.md's own rule, "if a detail can't be read, cut it or
zoom in", applied beyond phones; a product picture is only proof if its
words can be read (standing guidance, not re-read this run: hoylu.com could
not be fetched again, the fetch permission went unanswered for the homepage,
/p6-integration/, /integrations/ and /success-stories/, so no copy or claim
changed and the Gilbane quote stays unverified).
Problem shown, measured: between 961px and about 1200px wide (a 1024x768 or
1112x834 window, landscape iPads at 1180-1194px), the side-by-side journey
keeps the full desktop frame in a drawing box only 543-736px wide. At
1024x768 the look-ahead board, Insights and the handover issue board had a
median word size of 6.0-6.5px (smallest 4.7px), against 10.3px at 1440x900:
"Inspection · L2", "Why work slipped" and the closed issues were unreadable.
- script.js: frames can carry an optional "narrow" framing, used on the
  side-by-side layout when the drawing box is under 760px wide and the
  narrow frame lands at least 15% larger (so landscape phones, short and
  wide, keep their frame). Chapters 7-8's shared board frame and the
  handover beat get the same narrow frame, [-20, -40, 472, 584]: the board
  with the trailer below, so the camera holds still from 7 through 9. On a
  narrow frame a label whose point falls outside it is hidden instead of
  pushed to the edge: chapter 7's "Trades collide here" points at Level 2
  of the building, now out of frame, and had landed on the site trailer
  (the coral clash outlines on the cards still show the collision).
  ?v=v5-110.
- styles.css: on a narrow frame the handover board takes chapters 7-8's
  thin edge fades instead of the oval, which had faded "Handover" to
  "andover". ?v=v5-115.
- Now at 1024x768: median 10.3px in chapters 7-9 (smallest 8px), at
  1194x834: 11.3px. 1280x800 and wider, phones and landscape phones
  (844x390, 932x430) keep their frames and labels (checked: same label
  states, same word sizes at 1280x800).
- Trade-off: at 1024-1194px the handover chapter shows the board and the
  building's edge, not the whole finished building.
- Checked: chapters 7, 8, 9 settled, screenshots inspected at 1024x768 and
  1194x834 (and 1024x768 reduced motion); chapter 7 at 1440x900 and 390x844
  unchanged. Wheel-scrolled the journey to the platform section and back to
  the top at 1440x900, 390x844 and 1024x768, normal and reduced motion:
  chapters 0-9 activate both ways, hero active at the top, no console
  errors, no horizontal overflow. check-content passes.
- Not done: chapters 2-3 (the planning board beside the design model) have
  the same small words at 1024px (median 6.2px), but their model sits right
  of the board, so a narrow frame would cut it; left for its own run.

## 2026-12-30 · Chandos and EllisDon proof links open the story pages hoylu.com links today; John Kyle carries his published title
Principle: proof only persuades if it checks out. A visitor who clicks the
page's strongest result should land on the story that states it, and the
person quoted should carry the title the source gives (Stanford Web
Credibility Project, "Make it easy to verify the accuracy of the
information on your site"; standing guidance, not re-read this run).
Problem shown, from hoylu.com pages read this run:
- hoylu.com/success-stories/ links "Chandos taps Hoylu to get Canmore
  project back on track" to https://www.hoylu.com/chandos-customer-story/
  and "How Hoylu digitized construction planning for EllisDon" to
  https://www.hoylu.com/ellisdon-customer-story/. V5 linked older slugs
  (/chandos-taps-hoylu-to-get-canmore-project-back-on-track/ and
  /how-hoylu-digitized-construction-planning-for-ellisdon/), four links
  each, including the hero's "2 months" proof and the EllisDon result. The
  old Chandos slug could not be fetched this run (fetch permission), so
  whether it still resolves is unknown; the new URLs both loaded and carry
  the same stories ("Within three weeks of using Hoylu, the team was able
  to regain two months on the schedule"; "pull plans for each floor, over
  20 in total that are managed by multiple superintendents" on the Royal
  Columbian Hospital redevelopment).
- The Chandos story credits John Kyle as "General superintendent, Chandos"
  (body: "Chandos General Superintendent John Kyle"), and so does
  hoylu.com/hoylu-for-general-contractors/. Chapter 4 called him
  "Superintendent".
Change:
- index.html: the eight Chandos and EllisDon links point to the URLs above;
  chapter 4's caption reads "John Kyle, General superintendent, Chandos
  Construction" (sentence case, as the page sets titles). No CSS, JS or
  drawing change, so no ?v= bump.
- Checked: chapter 4 settled at 1440x900 and 390x844, screenshots
  inspected (the caption wraps to two lines on the phone, nothing clipped).
  Wheel-scrolled the journey to the platform section and back to the top at
  1440x900 and 390x844, normal and reduced motion: chapters 0-9 activate
  both ways, no console errors, no horizontal overflow. axe-core (WCAG 2.2
  AA + best practice) reports no violations at either size. check-content
  passes.
- Still unverified: the Gilbane quote. hoylu.com's homepage still could not
  be fetched; the success-stories page shows a Gilbane logo but no Gilbane
  quote or story, and none of the four hoylu.com pages read this run
  carries Scott Carrico's words.
- Noted, not changed: on a 390x844 phone the "Settle the order" chapter
  shows the last card ("Inspection · L2") half cut by the fade above the
  words; script.js's short-phone framing accepts that trade-off to keep the
  card titles readable.

## 2026-12-30 · Phones held sideways: the hero's eyebrow no longer runs into the stage rail
Principle: separate things should look separate. Two labels set side by side
at the same height, in the same small capitals, read as one phrase (Gestalt
proximity; Nielsen Norman Group, "Proximity principle in visual design";
standing guidance, not re-read this run: hoylu.com could not be fetched
again, the fetch permission went unanswered, so the Gilbane quote stays
unverified, and a web search found no other page that carries it). Problem
shown: in landscape on phones (up to 960px wide, under 500px tall) the stage
rail starts 13-17px inside the hero's text column, level with the eyebrow,
with its first name set flush left. Measured at 844x390 and 932x430, the
eyebrow's first line "Collaborative construction" ended 3px before
"Pre-design", so the top line of the page read "Collaborative construction
pre-design planning". At 640x360 the 13px eyebrow took three lines.
- styles.css: in that landscape layout the hero eyebrow takes the portrait
  phone size (11px, .16em tracking, 10px below) and stops 32px short of
  the column's edge. Now 59px clear of "Pre-design" at 844x390, 92px at
  932x430; two lines at 640x360 (was three), so the headline sits higher.
  Desktop, tablets and portrait phones are unchanged. ?v=v5-114. No JS,
  copy or drawing change.
- Checked: eyebrow and rail positions measured at 568x320, 640x360,
  667x375, 740x360, 844x390, 932x430 and 960x500; hero screenshots at
  844x390 (normal and reduced motion), 1440x900 and 390x844 inspected.
  Wheel-scrolled the journey to the platform section and back to the top at
  1440x900, 390x844 and 844x390, normal and reduced motion: chapters 0-9
  activate both ways, no console errors, no horizontal overflow.
  check-content passes.
- Still unverified: the Gilbane quote's link to the hoylu.com homepage.

## 2026-12-30 · The concept footnote shows on screen again, not only in print
Principle: a concept that borrows a real brand should say so where visitors
can see it (the V5 ground rule: keep the "not an official Hoylu property"
footer and the concept footnote; Stanford Web Credibility Project guideline
"Make it easy to verify the accuracy of the information on your site";
standing guidance, not re-read this run: hoylu.com could not be fetched
again, the fetch permission went unanswered, so the Gilbane quote stays
unverified, and a web search turned up no other page carrying it). Problem
shown: since the Dec 21 audit run, the closing section's footnote ("Concept
website by Laur3n · Product screenshots are placeholders. Customer names,
results and product claims need Hoylu's review and sign-off before
production.") carried .review-note, so it was display:none on screen and
appeared only in print or with "Show review notes" switched on. The commit
history shows it visible in the V3 seed and hidden from the audit commit
(1dd8947) on; no changelog entry gave a reason.
- index.html: the footnote is a plain p.concept-footnote again, same words.
  It sits after "Get more from your demo" and its button, in 12px muted
  type (#b8c0d6 on navy, 8.9:1), so it doesn't compete with any demo ask.
- styles.css: the print rule now targets .concept-footnote alone (same
  result in print). ?v=v5-113. No JS or drawing change.
- Checked at 1440x900, 390x844 and 390x640: screenshots of the closing
  section inspected; the note reads in full, centred under the demo-prep
  button, nothing clipped, footer unchanged below it. Wheel-scrolled the
  journey to the platform section and back to the top at 1440x900 and
  390x844, normal and reduced motion: chapters 0-9 activate both ways, no
  console errors, no horizontal overflow, footnote visible in all four.
  check-content passes.
- Still unverified: the Gilbane quote's link to the hoylu.com homepage.

## 2026-12-30 · Job titles and roles follow the page's sentence case
Principle: one capitalisation style throughout. The page sets job titles in
sentence case ("Senior superintendent", "Design manager"), and a stray
Title Case title reads as a pasted-in fragment rather than the page's own
voice (the V5 ground rule: sentence case; Nielsen Norman Group heuristic 4,
"Consistency and standards"; standing guidance, not re-read this run:
hoylu.com could not be fetched again, the fetch permission went unanswered,
so the Gilbane quote stays unverified). Problem shown: a scan of every
"name, title," caption found one outlier, "James Lessard, General
Superintendent," on the trade partners card, and the two FAQ answers on
adoption and pricing ended "a Customer Success Manager".
- index.html: "General superintendent" and "a customer success manager"
  (both FAQ answers). Same words, same facts; only capitalisation. Product
  and feature names (Project Insights, the Management Portal, the Project
  plan) keep their capitals. FAQ structured data rebuilt with
  `python3 scripts/hoyluv5-site.py --faq-only`. No CSS or JS change, so no
  ?v= bump; drawings unchanged.
- An axe-core scan (WCAG 2.0-2.2 A/AA plus best practice) at 1440x900 and
  390x844 found no violations before the change.
- Checked at 1440x900 and 390x844, normal and reduced motion: screenshots
  of the trade partners card and the opened pricing answer inspected (both
  read in full, nothing clipped, line breaks as before). Wheel-scrolled the
  journey to the platform section and back to the top at all four:
  chapters 0-9 activate both ways, no console errors, no horizontal
  overflow. check-content passes.
- Still unverified: the Gilbane quote's link to the hoylu.com homepage.

## 2026-12-30 · The Sweco result names its client once, not twice
Principle: cut what repeats; a fact said twice in one card reads as filler
and slows the scan of a results row (Nielsen Norman Group heuristic 8,
"Aesthetic and minimalist design"; standing guidance, not re-read this run:
hoylu.com could not be fetched again, the fetch permission went unanswered).
The same principle as the Dec 26 owners-card fix, applied to the card it
left in place. Problem shown: the "15 hours" card's body ended "Sweco checks
construction on the East Link rail project for the client, the Swedish
Transport Administration." and the source line right under it says "Sweco ·
for the Swedish Transport Administration". It was the longest results card
at every width (7 lines at 320px, 6 at 390px, 4 at 1440px) and set the
height of its row.
- index.html: the body reads "of meeting time a week saved for his team
  checking construction on the East Link rail project, Henrik Karlsson of
  Sweco estimates." Same facts as before (his estimate, his team, East
  Link), taken from the Sweco story earlier runs read on hoylu.com; the
  client stays named once, in the source line. No new claim. No CSS or JS
  change, so no ?v= bump; the copy isn't in the generator.
- Measured at 320x568, 390x844, 768x1024, 1024x768, 1440x900 and 1920x1080:
  the body is 5 lines at 320px (was 7), 4 at 390px (was 6), 2 at 768px
  (was 3) and 3 at 1440px and 1920px (was 4); the Customers section is 52px
  shorter on phones, 26-27px on desktop, unchanged at 1024px.
- Checked at 1440x900 and 390x844, normal and reduced motion: screenshots
  of the results row inspected (card reads in full, lines up with
  Swinerton's beside it on desktop, nothing clipped). Wheel-scrolled the
  journey to the platform section and back to the top at all four:
  chapters 0-9 activate both ways, no console errors, no horizontal
  overflow. check-content passes.
- Still unverified: the Gilbane quote's link to the hoylu.com homepage.

## 2026-12-30 · The platform section's heading names what it shows: sketch, plan, track
Principle: headings carry the message for people who scan, so they should
name what the section holds (Nielsen Norman Group's guidance on specific,
information-carrying headings; standing guidance, not re-read this run:
hoylu.com and /meet/ could not be fetched again, the fetch permission went
unanswered). The same principle as today's chapter 1, customer, FAQ and
solutions headings, applied to the last generic one. "One visual platform.
/ Every stage of the project." restated what the journey above had just
shown and didn't say the section is four capability tabs.
- index.html: the platform heading reads "Sketch, plan, track. / One
  workspace." It names what the tabs cover (collaborate visually; plan
  together; coordinate and understand performance, i.e. progress,
  constraints and PPC) and uses hoylu.com's own word, workspace, which the
  section's first link already points to. No new claim. No CSS or JS
  change, so no ?v= bump; drawings unchanged, not regenerated.
- Measured seven drafts at 320x568, 390x844, 768x1024, 844x390, 1024x768,
  1440x900 and 1920x1080. The new heading is two lines everywhere from
  390px up (three before at 390px) and three at 320px (four before), so
  the first capability sits a line higher on phones. Dropped "Collaborate,
  plan, coordinate / and measure in one place." (four lines on phones),
  "What you can do / in Hoylu." (too close to the solutions heading's
  "What Hoylu does for your team") and "Sketch, plan, track. / One shared
  workspace." (three lines at 390px).
- Checked at 1440x900 and 390x844, normal and reduced motion: screenshots
  of the platform section inspected (heading on two lines, tabs and
  placeholder labels unchanged, nothing clipped). Wheel-scrolled the
  journey to the platform section and back to the top at all four:
  chapters 0-9 activate both ways, no console errors, no horizontal
  overflow. check-content passes.
- Still unverified: the Gilbane quote's link to the hoylu.com homepage.

## 2026-12-30 · Short screens: the closing demo button comes before the building
Principle: the final call to action should be visible the moment a reader
arrives at it; a decorative picture shouldn't push the button below the
fold (standing CTA-placement guidance, the same reasoning as the Dec 21 and
Dec 22 closing fixes; not re-read this run: hoylu.com could not be fetched
again, the fetch permission went unanswered, and a web search for the
Gilbane quote found nothing). A problem shown by measurement: with the
closing section scrolled in under the sticky header, "Request a demo" ended
at 644px on a 360x640 Android phone, 736px on a 320x568 phone, and 542px on
sideways phones (844x390, 667x375), each past the bottom of the screen.
The building's 176px floor sat above a five-to-seven-line headline.
- styles.css: on screens up to 700px tall, the finished building (aria-
  hidden, decorative) moves below the "already planning with Hoylu" line,
  before "Get more from your demo". Taller screens keep it on top. No word,
  claim or drawing changed. styles.css ?v= bumped to v5-112.
- Re-measured at 320x568, 360x640, 375x667, 390x844, 414x896, 768x1024,
  844x390, 667x375, 1024x768, 1280x720, 1366x768, 1440x900 and 1920x1080:
  the button now ends inside the screen everywhere (554 of 568, 462 of 640,
  360 of 390); screens taller than 700px are unchanged.
- Checked: screenshots of the closing section at 360x640, 320x568, 844x390,
  390x844 and 1440x900, plus 360x640 and 1440x900 with reduced motion
  (headline and button together on short screens; building shown one
  scroll on; desktop unchanged). Wheel-scrolled the journey to the platform
  section and back at 1440x900 and 390x844, normal and reduced motion:
  chapters 0-9 activate both ways, no console errors, no horizontal
  overflow. axe-core: 0 violations at 1440x900 and 390x844 (before the
  change; CSS order only). check-content passes.
- Still unverified: the Gilbane quote's link to the hoylu.com homepage.

## 2026-12-30 · The solutions section's heading says it shows what Hoylu does for your team
Principle: headings carry the message for people who scan, so they should
name what the section holds (Nielsen Norman Group's guidance on specific,
information-carrying headings; standing guidance, not re-read this run:
hoylu.com could not be fetched again, the fetch permission went unanswered,
and a web search found no page confirming the Gilbane quote). This is the
same principle as today's chapter 1, customer and FAQ headings, applied to
the last generic one a visitor reaches from the hero's "Built for" chips.
"Every team. / One shared understanding." restated the hero and didn't say
the section is four role cards, each saying what Hoylu does for that role.
- index.html: the solutions heading reads "What Hoylu does / for your
  team." It promises only what the cards show; no new claim. No CSS or JS
  change, so no ?v= bump. scripts/hoyluv5-site.py: its comment naming the
  section updated to match (drawings unchanged, not regenerated).
- Measured five drafts at 320x568, 390x844, 768x1024, 844x390, 1024x768,
  1440x900 and 1920x1080. The new heading is two lines everywhere; on
  phones (320px and 390px) it drops from three lines to two. Dropped
  "Contractors, trades, / owners and designers." (four lines at 320px),
  "Built for every team / on the project." (three at 320px) and "Find your
  team. / See how it plans in Hoylu." (three on phones).
- Checked at 1440x900 and 390x844, normal and reduced motion: screenshots
  of the solutions section inspected (heading on two lines, cards
  unchanged, nothing clipped). Wheel-scrolled the journey to the platform
  section and back to the top at all four: chapters 0-9 activate both ways,
  no console errors, no horizontal overflow. check-content passes.
- Still unverified: the Gilbane quote's link to the hoylu.com homepage.

## 2026-12-30 · The FAQ's heading says it holds answers to your questions
Principle: headings carry the message for people who scan, so they should
name what the section holds (Nielsen Norman Group's guidance on specific,
information-carrying headings; standing guidance, not re-read this run:
hoylu.com and outside pages could not be fetched again, the fetch
permission went unanswered). The same principle informed today's chapter 1
and customer-section headings. "Good to know / before you start." didn't
say the section is nine buying questions with answers, and at 1440x900 it
ran to three lines in the narrow column.
- index.html: the FAQ heading reads "Your questions, / answered." It
  promises only what the section shows, and sits beside the existing
  "Question not on the list? Ask it in a demo" card. No new claim. No CSS
  or JS change, so no ?v= bump.
- Measured four other drafts ("Questions, answered / before your demo.",
  "Straight answers / before your demo.", "Buying questions, / answered.",
  "Before you / book a demo.") and dropped them: each ran longer than the
  old heading at one or more sizes.
- Measured old and new at 320x568, 390x844, 768x1024, 844x390, 1024x768,
  1440x900 and 1920x1080: two lines everywhere except 1920x1080 (three, as
  before); at 1440x900 it drops from three lines to two, so the resource
  links and the demo card move up about 50px.
- Checked at 1440x900 and 390x844, normal and reduced motion: screenshots
  of the FAQ inspected (heading on two lines, nothing clipped). Wheel-
  scrolled the journey to the platform section and back to the top at all
  four: chapters 0-9 activate both ways, no console errors, no horizontal
  overflow. axe-core: 0 violations at all four. check-content passes.
- Still unverified: the Gilbane quote's link to the hoylu.com homepage
  (noted in the previous entry); pages could not be fetched this run.

## 2026-12-30 · The customer section's heading says it holds published results
Principle: headings carry the message for people who scan, so they should
name what the section holds rather than make a general claim (Nielsen Norman
Group's guidance on specific, information-carrying headings; standing
guidance, not re-read this run: hoylu.com and outside pages could not be
fetched this run, the fetch permission went unanswered again). The same
principle informed this morning's chapter 1 heading. "Already planning
complex projects." said nothing a scanner could use; the section below it
is four named, linked customer results.
- index.html: the customer section's heading reads "Real projects. /
  Published results." instead of "Already planning / complex projects." It
  promises only what the section shows (results as published on hoylu.com,
  each linked to its story); no new claim. No CSS or JS change, so no ?v=
  bump.
- A longer draft ("Results from real projects. / Schedule regained. Meeting
  time saved.") was measured and dropped: it ran to three lines at 1440x900
  and four at 390x844.
- Measured old and new headings at 320x568, 360x640, 390x844, 768x1024,
  844x390, 1024x768, 1440x900 and 1920x1080: identical heights everywhere
  (two lines; three at 320px, as before).
- Checked at 1440x900 and 390x844, normal and reduced motion: screenshots of
  the customer section inspected (heading on two lines, cards unchanged,
  nothing clipped). Wheel-scrolled the journey to the platform section and
  back to the top at all four: chapters 0-9 activate both ways, no console
  errors, no horizontal overflow. check-content passes.
- Seen, not fixed: the Gilbane quote's source link points at the hoylu.com
  homepage; worth re-checking it is still quoted there once pages can be
  fetched.

## 2026-12-30 · Chapter 1's heading says what Hoylu does at pre-design
Principle: in scrollytelling, the first chapter after "Follow a project" is
where a reader decides whether to keep scrolling, and headings carry the
message for people who scan (Nielsen Norman Group's guidance on writing
specific, information-carrying headings; standing guidance, not re-read
this run: hoylu.com and outside pages could not be fetched this run, the
fetch permission went unanswered). Every other chapter heading names a
concrete moment ("Rain stops the pour. The reason goes on the task."); only
chapter 1 was a generic line that said nothing about planning or Hoylu.
- index.html: chapter 1 reads "Plan it together / from day one." instead of
  "Every great project / starts with an idea." It echoes the hero's promise
  (everyone plans together, from the first sketch). The body's closing
  "open to everyone from day one" becomes "open to everyone on the project"
  so the phrase isn't said twice. No new claim; no CSS or JS change, so no
  ?v= bump.
- Measured the heading before and after at 320x568, 360x640, 360x740,
  390x664, 390x844, 768x1024, 844x390, 1024x768 and 1440x900: two lines
  everywhere, card heights unchanged, and on a sideways phone (844x390) the
  heading drops from four lines to two (the card is 77px shorter).
- Checked at 1440x900 and 390x844, normal and reduced motion: screenshots of
  chapter 1 inspected (heading on two lines, nothing clipped). Wheel-scrolled
  the journey to the platform section and back to the top at all four:
  chapters 0-9 activate both ways, no console errors, no horizontal
  overflow. axe-core: 0 violations at both sizes. check-content passes.
- Seen, not fixed: research for new published facts (getting-started,
  pricing, story list) was blocked this run; worth retrying next run.

## 2026-12-30 · "Why switch?" answers teams already on a general whiteboard
Principle: answer the objections a buyer actually has before they reach the
demo form, in the customer's own words where possible (B2B objection
handling; the FAQ entries of 2026-12-21 and 2026-12-24 follow the same
practice). Hoylu's boards look like a general online whiteboard, so "we
already plan on one" is a likely objection, and the FAQ only spoke to
sticky-note and Excel teams.
Source read this run: hoylu.com, "Veidekke and AFRY strengthen and
streamline Oslo's government quarter"
(https://www.hoylu.com/veidekke-and-afry-strengthen-and-streamline-oslos-government-quarter/):
the team had used Miro before; project engineer Thomas Hov, Veidekke: "It's
Miro, just better"; its smart stickies hold discipline, root cause and delay
information. The story publishes no figures, so none are added.
- index.html: the question now reads "We plan on sticky notes, in Excel or
  on a general whiteboard today. Why switch?" and gains one paragraph after
  EllisDon and Veidekke Sweden: Veidekke had planned in Miro on Oslo's
  government quarter, Thomas Hov's quote, and that each sticky can carry its
  discipline, root cause and delay. The links add "Veidekke's Oslo story";
  the existing Veidekke link becomes "Veidekke's Stockholm story" so the two
  are told apart. No CSS or JS change, so no ?v= bump.
- FAQ structured data rebuilt with `python3 scripts/hoyluv5-site.py
  --faq-only`; only this question and answer changed.
- Checked at 1440x900 and 390x844, normal and reduced motion: screenshots of
  the open answer inspected (new paragraph reads in the muted colour, four
  links wrap cleanly, nothing clipped). Wheel-scrolled the journey forward
  to the platform section and back at all four: chapters 0-9 activate both
  ways, no console errors, no horizontal overflow. check-content passes.

## 2026-12-30 · Every apostrophe on the page is a typographic one
Principle: small typographic slips are part of how polished, and so how
credible, a page reads, and straight "typewriter" quotes in running text are
the classic one (Butterick's Practical Typography, "Straight and curly
quotes"; standing guidance, not re-read this run). The page already set
curly apostrophes in most of its copy ("don’t", "you’re", "Walbridge’s").
Problem shown: a scan of the page's visible text found 8 straight
apostrophes next to the curly ones, including in the integrations lede
("It doesn't replace your master schedule"), Swinerton's result
("Brodsky's"), chapter 9 ("they're done"), the FAQ's demo card and "Get
more from your demo", plus one in the look-ahead drawing's spoken label.
Research this run: hoylu.com's design-firm and getting-started pages were
read looking for a pre-design customer voice for chapter 1 (the only chapter
without proof); they publish none usable (the design-firm interview's
heading and attribution name different people), so chapter 1 is unchanged.
- index.html: the 8 visible apostrophes and the look-ahead aria-label now
  use ’. Same words. No CSS or JS change, so no ?v= bump.
- scripts/hoyluv5-site.py: the look-ahead label is written with ’ too, so a
  rebuild keeps it; rebuilt, index.html identical to the hand edit.
- Checked at 1440x900 and 390x844, normal and reduced motion: screenshots of
  the integrations lede, Swinerton's result, the FAQ card, the demo-prep
  list and chapter 9 inspected (apostrophes render, nothing reflows or
  clips). Scrolled the journey 1→9 and back to 1 at all four: every chapter
  activates both ways, no console errors, no horizontal overflow.
  check-content passes.

## 2026-12-30 · The hero says what the demo is, right under the button
Principle: a demo ask converts better when the words next to the button say
what the visitor is signing up for (the 2026-12-21 "what happens next?"
entry's source: Unbounce, "Why your SaaS demo landing page isn't
converting", mistake 4). Facts already read on hoylu.com and logged here:
hoylu.com/meet, where every demo button goes, offers "a 1:1 demo with a
Hoylu sales representative" (2026-12-26 entry), and hoylu.com labels its own
button "Request 1:1 Demo" (2026-12-24 video entry). hoylu.com could not be
fetched this run (the fetch permission prompt went unanswered), so nothing
new is claimed: no length, format or follow-up.
Problem shown: the page said what the demo is only in the closing section's
"Get more from your demo", at the end of the page, far below the first ask.
- index.html: under the hero's "Request a demo" a muted 13px line: "A
  one-to-one demo, about your own project." Nothing else changes.
- styles.css: .hero-cta-note sits in its own row of the hero actions, pulled
  up against the button. To keep the first screen as it was, the hero's
  gaps tighten by about the line's height on mid-height desktops, short
  laptops and phones (spacing only, no type sizes). ?v=v5-111 (styles.css
  only).
- Measured (top-bottom, px, before then after): 1440x900 role links 812-892
  both; 1366x768 names row 663-762 then 663-761; 1280x720 names 592-691 then
  604-702 (still in); 390x844 user count 778-820 then 796-837 (still in);
  demo button unchanged at every size; 320px phones wrap the line to two.
- Checked at 1440x900, 1366x768, 390x844 and 320x568 (screenshots
  inspected: the line reads under the button, nothing clipped), and at
  1440x900 and 390x844 with reduced motion. Scrolled the journey through
  chapters 1-9 and back to the top at both sizes: no console errors, no
  horizontal overflow. axe-core (WCAG 2.2 AA + best practice): no
  violations at 1440 and 390. check-content passes.

## 2026-12-30 · The three longest FAQ answers read in short paragraphs, direct answer first
Principle: people scan web text rather than read it, so a long answer should
lead with its point and keep one idea per paragraph (Nielsen Norman Group,
"How users read on the web" and "Concise, scannable, and objective", both
already cited in this log; general practice, not re-read this run).
hoylu.com could not be fetched this run (the fetch permission prompt went
unanswered), so no claim, quote or link is new: every word was already in
these answers.
Problem shown: three FAQ answers were single blocks of 93-133 words. At
390x844 "Will our superintendents and trade partners actually use it?" was
one paragraph of about 25 lines, and its most direct answer, Sweco's "After
thirty minutes, one hour, everybody can do it.", sat at the end, after
EllisDon and W. M. Jordan.
- index.html: "We plan on sticky notes or in Excel today. Why switch?",
  "Will our superintendents and trade partners actually use it?" and "Can we
  plan safety alongside the work?" now run in 3, 5 and 3 short paragraphs:
  the direct answer first, then one customer per paragraph, then the closing
  line with the links. In the adoption answer Sweco's learning-curve quote
  moves up to second, and its story link moves first to match. Same words
  otherwise.
- styles.css: when an answer has more than one paragraph, the first (the
  direct answer) is white and the paragraphs sit 12px apart; one-paragraph
  answers look as before. Print keeps its dark text. ?v=v5-110 (styles.css
  only).
- scripts/hoyluv5-site.py: the FAQ structured data reads answers of several
  paragraphs and joins them with a space. Rebuilt with --faq-only; compared
  with before, only the adoption answer's text changed (Sweco sentence moved
  up); all nine questions are still there.
- Checked at 1440x900 and 390x844, normal and reduced motion: opened each of
  the three answers by its link (#faq-adoption, #faq-why-switch,
  #faq-safety) and screenshotted them (inspected): lead paragraph white,
  the rest in the muted colour, links intact, nothing clipped. Wheel-scrolled
  the journey to the platform section and back: chapters 0-9 activate both
  ways, back at the top, no console errors, no horizontal overflow.
  check-content passes.

## 2026-12-30 · Phones: tabbing out of the open menu closes it, so focus never lands behind it
Principle: a focused control must not be hidden by content the page itself
put on top (WCAG 2.2 SC 2.4.11 Focus Not Obscured (Minimum)), and a
disclosure menu closes when focus leaves it (WAI-ARIA APG disclosure
navigation pattern; general practice, not re-read this run). hoylu.com could
not be fetched this run (the fetch permission prompt went unanswered), so no
copy or claim changed.
Problem shown: at 390x844, with the menu opened from mid-page, Tab ran
through the menu and the header's Demo button, then on to the hero's
"Request a demo". The menu stayed open, the page scrolled to the top under
it, and the focused button sat entirely behind the panel (elementFromPoint at
its centre was a menu link; screenshot inspected). Shift+Tab past the logo
did the same with the draft-bar picker.
- script.js: when focus moves anywhere outside the site header, an open menu
  closes. Focus on the header's Demo button or logo keeps it open; Escape, a
  tap outside and choosing a link work as before. Desktop (no menu) is
  unaffected. ?v=v5-109 (script.js only).
- Checked at 390x844, 390x844 reduced motion and 844x390: menu opened by tap
  and by Enter; Tab 1-9 stay in the menu and header, Tab 10 lands on the
  hero's "Request a demo" with the menu closed and the button visible with
  its focus ring (screenshot inspected); Shift+Tab out past the logo closes
  it; tapping "FAQ" still lands on the FAQ heading; Escape returns focus to
  Menu. Wheel-scrolled the whole page forward and back at 1440x900 and
  390x844, normal and reduced motion: chapters 0-9 activate both ways, back
  at scrollY 0, no console errors, no horizontal overflow. check-content
  passes.

## 2026-12-30 · Desktop keyboard users can reach the chapter picker, and a jump moves focus into the chapter
Principle: everything a mouse can do must work from the keyboard, in a focus
order that follows the page, and focus should land where a jump took you
(WCAG 2.2 SC 2.1.1 Keyboard, 2.4.3 Focus Order, 2.4.7 Focus Visible; general
practice, not re-read this run). hoylu.com could not be fetched this run (the
fetch permission prompt went unanswered), so no copy or claim changed.
Problem shown: the chapter picker (the nine circles on the right, desktop and
landscape tablets) was visibility:hidden until the journey was on screen.
Tabbing from the hero ("Skip the project journey" next) went straight past
it into chapter 1's links, so going forward the picker could never be
reached by keyboard, only by Shift+Tab back from inside the journey. And
choosing a circle scrolled the page but left focus on the circle, so the
next Tab went to the neighbouring circle and then back to chapter 1.
- styles.css: out of the journey the picker is only faded (opacity 0, no
  pointer events) instead of hidden, and it shows while it holds focus
  (:focus-within). Mouse users see no change: it still arrives with the
  first chapter and the hero area under it is not clickable. ?v=v5-108.
- script.js: choosing a circle (click or Enter) focuses that chapter
  (tabindex -1, no scroll, no outline since it is a jump target, not a
  control), so the next Tab continues inside it. ?v=v5-108.
- Checked at 1440x900 (also with reduced motion): Tab from "Skip the project
  journey" lands on "Pre-design" with the picker and its label showing
  (screenshot inspected); Tab to "Mark it done", Enter: chapter 5 active and
  focused, next Tab is its "Supported browsers" link (screenshot inspected).
  Mouse: picker invisible at the hero, the point under it is not the
  picker; clicking circle 8 lands on "Clear reporting" with no focus ring
  (screenshot inspected). 844x390 and 390x844 hide the picker as before and
  tab straight into the journey. Wheel-scrolled the journey forward and back
  at 1440x900, 1440x900 reduced motion, 844x390 and 390x844: no console
  errors, page width equals the viewport. axe (WCAG 2.2 AA + best practice)
  reports no violations at 1440x900 and 390x844. check-content passes.

## 2026-12-27 · Phones: the pre-design drawing says "Concept sketches"
Principle: in scrollytelling the picture must show what the words claim, and
on phones a detail too small to read is named or brought closer (TRAJECTORY.md
principle 4, "Phones first"; the same reasoning as the 2026-12-25 "Level 2
ready" / "Weather logged" entry). hoylu.com could not be fetched this run
(the fetch permission prompt went unanswered), so no copy or claim changed.
Problem shown: chapter 1 is the first picture a phone reader sees after the
hero, and its words are about sketching the first options. At 390x844 the
drawing was a faint plot with four small figures and pale sheets, and no
words: it read as people standing on an empty lot. Desktop names the sheets
"Concept sketches", but phones hid that pill (it was not a phoneLabel
chapter). Showing it with the desktop offset put it at x 13 on a 390px
phone, into the left page margin and away from the sketches.
- script.js: phoneLabel can now be an [dx, dy] array, the pill's offset on
  phones (labels keep a data-at-phone point; placeLabels uses it on
  phones). Chapter 1 gets phoneLabel [-20, -64]: "Concept sketches" sits
  just above the sheets, inside the page margin. Chapters 5 and 6 keep
  phoneLabel true, so their pills sit where they did. ?v=v5-107 (script.js
  only; no CSS or HTML text change).
- Result: the pill shows at 12px, x 90-237 at 390x844 and 375x667, 80-227 at
  360x740, 106-254 at 430x932, 98-245 at 390x664 with reduced motion,
  276-423 on a 820x1180 portrait tablet; always above the chapter words.
  Desktop 1440x900 is unchanged (x 664-823, as before); sideways phones
  (844x390) keep labels off.
- Checked: screenshots of chapter 1 at the sizes above (inspected); wheel-
  scrolled the journey to the platform section and back at 1440x900,
  390x844, 360x740, and with reduced motion at 390x664 and 1440x900, logging
  the active chapter and visible pills: chapters activate both ways, "Concept
  sketches" shows only on chapter 1, the other chapters' pills are as
  before, no console errors, page width stayed at the viewport width. axe
  (WCAG 2.2 AA + best practice) reports no violations at 1440x900 and
  390x844. check-content passes.

## 2026-12-27 · 360px Android phones: "Detailed design" names its views too
Principle: in scrollytelling the picture carries the step, so each step's
graphic has to be readable where it is read; on phones a closer, readable
crop beats a shrunken whole (The Pudding on scrollytelling; NN/g on mobile
content priority; general practice, not re-read this run). This closes the
item the previous run left open ("360x740 still hides them"); 360px wide is
the common Android width. hoylu.com was read this run (homepage and
/getting-started/) while looking for an unanswered objection; it publishes
no setup time or onboarding facts the FAQ doesn't already give, so no copy
or claim changed.
Problem shown: at 360x740 the detailed-design board was framed at 336 units
wide, so the camera scale was 360/336 = 1.07 and the six view names (8.6
units) landed at 9.2px, under the 9.5px floor: all six hidden, the chapter
read as six unnamed boxes.
- script.js: a "short" frame can carry a 6th value, the narrowest width it
  may crop to. When the screen is narrower than the frame at its zoom, the
  crop keeps the left edge and trims the right, down to that width. Only
  detailed design uses it ([21, 42, 336, 130, 1.12, 304]): on a 360px phone
  the board's right border runs off the screen edge, and every name sits
  inside. ?v=v5-106 (script.js only).
- Result: 360x740 now shows Whiteboard, Kanban and Design pull plan named,
  with Phase plan, Look-ahead and Weekly work plan under the fade above the
  words (as on 390x664); "Weekly work plan" ends at x 355. 375x667, 390x844
  and 412x780 measure the same as before; desktop doesn't use the phone
  frames.
- Checked: label measurements and screenshots at 360x740 before/after (also
  with reduced motion), 375x667, 390x844 and 412x780; desktop 1440x900
  chapter screenshot as before. Wheel-scrolled the journey to the platform
  section and back at 1440x900, 390x844, 360x740, and with reduced motion at
  390x664 and 1440x900: chapters 0-9 activate both ways, no console errors,
  page width stayed at the viewport width. check-content passes.

## 2026-12-27 · Phones: "Detailed design" names its planning views
Principle: in scrollytelling the picture carries the step, so each step's
graphic has to be readable where it is read; on phones a closer, readable
crop beats a shrunken whole (The Pudding on scrollytelling; NN/g on mobile
content priority; general practice, not re-read this run). This closes the
item the previous run left open ("Detailed design stays a board of shapes on
phones"). hoylu.com could not be fetched this run (the fetch permission
prompt went unanswered), so no copy or claim changed.
Problem shown: the chapter's point is "same tasks, every view", but on
phones all six view names (Whiteboard, Kanban, Design pull plan, Phase plan,
Look-ahead, Weekly work plan; 8.6 units) landed under the 9.5px floor and
were hidden at 390x844, 390x664, 375x667, 360x740, 412x780 and 430x932, so
the board read as six unnamed boxes.
- script.js: the detailed-design beat gets a "short" frame
  [21, 42, 336, 130] with zoom 1.12, using the crop added in the two
  previous runs: the camera closes on the board alone (no side margin), so
  the names read at about 9.6-10px. Where room is short the lower row is cut
  by the fade above the words; the title and top row always show.
  ?v=v5-105 (script.js only).
- Result: 390x844, 390x664, 375x667, 412x780 and 430x932 now show all six
  names (the lower row under the fade on the shorter screens). Not fixed:
  360x740 still hides them (the board is wider than 360px at a readable
  size). Portrait tablet 768x1024, sideways phone 844x390 and desktop
  1440x900 keep their frame (same measured label sizes as before).
- Checked: before/after label measurements and screenshots at the sizes
  above; scrolled the journey forward to the platform section and back at
  1440x900, 390x844, 390x664 with reduced motion and 360x740: every chapter
  activates both ways, no console errors, page width stayed at the viewport
  width; the schematic-design chapter (same scene) looks as before.
  check-content passes.

## 2026-12-27 · Phones: "Settle the order" and "Clear reporting" name their boards again
Principle: in scrollytelling the picture carries the step, so each step's
graphic has to be readable where it is read; on phones a closer, readable
crop beats a shrunken whole (The Pudding on scrollytelling; NN/g on mobile
content priority; general practice, not re-read this run). This extends the
previous run's "short" crop, as its entry suggested. No copy or claim
changed, so hoylu.com was not needed.
Problem shown: on the everyday 390x844 phone, not only short ones, two
chapters showed nameless boards. Their quotes leave the drawing 193-204px of
room, so the camera put the six task titles of "Settle the order together"
at 7-8px and Project Insights' PPC legend and "Why work slipped" at 7-8px,
all under the 9.5px floor (hidden). On top, the backdrop that darkens the
drawing for words over it started 96px above the fitted edge, though the
words sit under that edge: at 390x844 only the top 97px of "Settle the
order"'s 193px stayed clear. At 390x664 the tender chapter's bidders were
nameless too.
- script.js: a "short" frame can carry a zoom (5th value). When the phone
  frame would land below it, the frame is cropped to the room at that zoom,
  centred on the short frame but never above the phone frame's top. Used on
  the tender package (1.26), "Settle the order" (0.92) and Insights (1.06);
  the handover crop works as before. ?v=v5-104.
- styles.css: when the drawing is fitted above the words (--fit-h), its
  fade covers the last 30px instead of the last 28%, and the backdrop starts
  40px above the fitted edge instead of 96px. ?v=v5-104.
- Result: 390x844 names all six cards (Inspection under the fade's start),
  PPC, "Why work slipped", Weather and Materials, and the handover board
  shows all three closed issues; 390x664, 360x740 and 412x780 name the
  bidders, five or six cards and the Insights legend. Not fixed: 375x667 still
  shows "Settle the order" without names (146px of room), and "Detailed
  design" stays a board of shapes on phones (its words are 8.6 units on a
  360-unit board).
- Checked: chapter screenshots at 390x664, 390x844, 375x667, 360x740 and
  412x780 compared before/after; scrolled the journey to the platform section
  and back at 1440x900, 390x844, 390x664 (also with reduced motion) and
  360x740: every scene activates both ways, no console errors, page width
  stayed at the viewport width; desktop 1440x900 and the reduced-motion
  screenshots of chapters 7-8 look as before. check-content passes.

## 2026-12-27 · Short phones: the handover chapter names its closed issues again
Principle: in scrollytelling the picture carries the step, and on phones a
smaller, readable crop beats a shrunken whole (NN/g on mobile content
priority; The Pudding on scrollytelling; general practice, not re-read
this run). This closes the item the previous run left open ("the handover
board stays small"). hoylu.com could not be fetched this run (the fetch
permission prompt went unanswered again), so no copy or claim changed.
Problem shown: the handover chapter is the one that ends on "Request a
demo", and its card is the tallest, so on short phones the camera frames
the board into 96-130px. Its 186-unit-tall phone frame then landed at
scale 0.5-0.7 and every word fell under the 9.5px floor: at 390x664
(iPhone in Safari), 375x667 and 360x740 the chapter showed three nameless
grey bars.
- script.js: a frame can carry an optional "short" framing. When a phone's
  room for the drawing is less than the phone frame is tall, the frame is
  cropped from the bottom to that room (never under the short frame's
  height), so the scale stays about 1 and words keep their size. Only the
  handover chapter uses it ([244, 100, 112, 96]). ?v=v5-103 (script.js only).
- Result: 360x740 names "Fire alarm test" and "Commissioning"; 390x664 and
  375x667 name "Fire alarm test" with "Commissioning" under the fade above
  the words. 390x844 and taller phones, tablets and desktop keep their
  frame (same screenshots as before). Not fixed: the other chapters at
  390x664 and 375x667 still show their boards without words; the same
  "short" crop could serve them chapter by chapter.
- Checked: chapter screenshots at 390x664, 375x667, 360x740, 390x844 and
  1440x900 (handover compared before/after); scrolled the journey to the
  platform section and back at 1440x900, 390x844, 390x664 and 360x740,
  with and without reduced motion: chapters 0-9 activate both ways, no
  console errors, page width stayed at the viewport width; reduced-motion
  screenshot at 390x664 shows the handover crop. check-content passes.

## 2026-12-27 · Everyday phone screens: the journey drawing gets room again
Principle: in scrollytelling the picture carries the story, and the reader
should see the graphic change with each step (The Pudding, "How to
implement scrollytelling"; NN/g on mobile content priority: less copy
beats a shrunken picture; general practice, not re-read this run). Phones
show less page than their screen size: Chrome on a 360x800 Android leaves
about 360x740, an iPhone in Safari with its bars showing about 390x664.
Earlier runs measured mostly at 390x844. hoylu.com could not be fetched
this run (the fetch permission prompt went unanswered again), so no copy
or claim changed.
Problem shown: at those sizes the pinned chapter words were so tall that
the camera framed each chapter into 96-128px (script.js, roomFor), and the
board's words fell below the 9.5px floor and were hidden: at 360x740 the
tender chapter showed three nameless bidder cards and "Settle the order"
a strip of unlabelled bars.
- styles.css: the short-phone rules now apply up to 800px of page, not
  700px: headline and body a step smaller (body line spacing 1.4), the
  "In Hoylu" feature line gives way to the quote (it already did below
  700px), and each quote's "Read the story" follows the speaker on the same
  line instead of a line of its own. Below 700px on touch screens the room
  under the words is 40px, not 64px (Safari's toolbar sits below the page
  there, as the 600px rule already assumed). ?v=v5-102 (styles.css only).
- Drawing room measured per chapter (2-9): 360x740 96-115px before, now
  full height for chapters 2, 3, 7, 8 and 130-182px for the rest; 390x664
  96-128px, now 156-160px and full for chapter 8; 412x780 145-173px, now
  full for all; 375x667 96-126px, now 96-161px. 390x844 and taller, tablets
  and desktop are unchanged (same measurements). At 360x740 the tender
  chapter names "Tender package" and Bidders A-C again. Not fixed: at
  390x664 and 375x667 the boards are bigger but their words are still
  under the 9.5px floor, and the handover board stays small; the next step
  would be a phone-specific frame for those chapters.
- Checked: screenshots of all ten chapters at 360x740, 390x664, 375x667
  and 390x844 (touch emulation), and of chapter 3 at 1440x900. Scrolled the
  journey down and back to scrollY 0 at 1440x900, 390x844, 360x740 and
  390x664, with and without reduced motion: chapters 0-9 activate both
  ways, no console errors, page width stayed at the viewport width; a
  reduced-motion screenshot at 360x740 shows the tender chapter framed.
  check-content passes.

## 2026-12-27 · The phone menu offers the 5-minute demo video, and fits on sideways phones
Principle: a page whose only conversion is "talk to sales" loses everyone
who isn't at that stage yet; offer a lower-commitment second path (a
recorded demo or tour), visually subordinate to and below the main ask
(Storylane, "7 CRO Best Practices for SaaS Demo Pages", practice 6,
https://www.storylane.io/blog/cro-best-practices-demo-pages, read this run).
The video is the one the page already links in the platform section and
footer (hoylu.com/videos); no new claim. hoylu.com itself could not be
fetched this run (the fetch permission prompt went unanswered again).
Problem shown: the menu (1040px and narrower) listed seven links and no way
to see the product short of booking a call. Separately, on phones held
sideways the one-column menu ran off the bottom of the screen: at 844x390
and 667x375 "Pricing" and "Log in" ended below the viewport (the header is
sticky, so they could not be reached).
- index.html: a last menu item, "Not ready for a call? Watch the 5-minute
  demo", linking the same hoylu.com video as the footer. Hidden on desktop
  (the header row keeps its seven links).
- styles.css: in the menu it sits under a thin rule after "Log in", muted
  question plus a sentence-case underlined link, so it reads quieter than
  the header's Demo button and isn't mistaken for a section link; 41px tap
  target. At 480-1040px wide and 560px tall or less the menu lays out in
  three columns with the video line across the bottom; the whole panel now
  ends at y 301-332 on 568x320, 667x375, 844x390 and 932x430 (top of page,
  draft bar showing). Portrait phones keep the one-column list.
  ?v=v5-101 (styles.css only).
- Checked: screenshots of the open menu at 390x844, 568x320 and 667x375 and
  of 844x390; link positions measured at 320x640, 390x844, 1024x768 and the
  landscape sizes; hidden at 1440x900. Wheel-scrolled the journey down and
  back to scrollY 0 at 1440x900, 390x844, 1024x768, 320x640 and 844x390, and
  with reduced motion at 1440x900 and 390x844: chapters 0-9 activate both
  ways, no console errors, page width stayed at the viewport width. axe-core
  (WCAG 2.2 AA) reports no violations at 390x844 and 844x390 with the menu
  open, or at 1440x900. check-content passes.

## 2026-12-27 · Desktop: less blank navy between sections, in step with phones
Principle: long empty bands between sections read as "the page has ended"
(a false floor), and attention falls with every screen scrolled (NN/g,
"Scrolling and Attention" and "The Illusion of Completeness"; general
practice, not re-read this run). Phones got this fix on 2026-12-23; desktop
was left at the old spacing. hoylu.com could not be fetched this run (the
fetch permission prompt went unanswered again), so no copy or claim changed.
Problem shown: `.v3 .section` padding was clamp(72px, 11vh, 128px) at 961px
and wider, so the blank band between Platform, Customers, Solutions,
Integrations and FAQ measured 198-221px at 1440x900 (about a quarter of the
screen each time), 238-261px at 1920x1080 and 158-181px at 1280x720, while
phones sit at about 147px.
- styles.css: desktop section padding is now clamp(64px, 7vh, 96px). Measured
  bands: 1440x900 151px at most (128px between most sections), 1920x1080
  151-174px, 1280x720 146-151px. Phones and tablets keep their own 64px rule
  and are unchanged (390x844 measured the same, 147px). The desktop page is
  350px shorter at 1440x900 and 432px shorter at 1920x1080. A side effect:
  the header's "Integrations" link now lands with the section's P6 demo ask
  fully on screen at 1440x900 (its box ended at y 887; now y 860).
  ?v=v5-100 (styles.css only).
- Checked: screenshots at 1440x900 of every section boundary (Platform to
  Contact) and of each header-link landing: headings 95px below the header
  at 1440x900 and about 106px at 1920x1080, nothing clipped, sections still
  clearly separated. Wheel-scrolled the whole page down and back to scrollY 0
  at 1440x900, 1920x1080 and 390x844, and with reduced motion at 1440x900
  and 390x844: chapters 0-9 activate both ways, no console errors, page
  width stayed at the viewport width. axe-core reports no violations at
  1440x900 or 390x844. check-content passes.

## 2026-12-27 · Desktop: the handover picture holds still while its demo ask is read
Principle: in scrollytelling the pinned graphic should stay put until the
last step has been read; the usual fix is extra room after the final step
so the graphic doesn't let go early (common scrollama / sticky-graphic
practice; general practice, not re-read this run). hoylu.com could not be
fetched this run (the fetch permission prompt went unanswered again), so no
copy or claim changed.
Problem shown: the drawing is pinned only until the story grid ends, and
the grid ended right under the handover chapter. On desktop the drawing
started sliding up just as that chapter's "See how it would run on yours"
demo ask came on screen: the stage let go with the button at y 750
(1440x900), 640 (1280x720) and 875 (1920x1080). By the time the button
reached mid-screen the drawing was about 300px gone, with the stage rail's
lit "Client handover" (the end of the journey) and the board's title under
the header.
- styles.css: at 961px and wider, the handover chapter gets a 40vh bottom
  margin, which grows its grid row without moving its words. The picture
  now holds until the button is at about 40% of the screen (measured:
  1440x900 y 438, 1280x720 y 240, 1920x1080 y 475), then words and drawing
  scroll on together. Phones and landscape phones are unchanged.
  ?v=v5-99 (styles.css only).
- Checked: screenshots at 1440x900 and 1280x720 (and 1440x900 reduced
  motion) with the demo button at 600, 380 and 150px from the top and as
  the platform section arrives: rail and whole board stay with the ask,
  then scroll away together, and the band before "The platform" is the
  same as before. 390x844 chapter 9 inspected, unchanged. Wheel-scrolled
  the whole page down and back to scrollY 0 at 1440x900 and 390x844
  (normal and reduced motion) and 1024x768: chapters 0-9 activate both
  ways, no console errors, page width stayed at the viewport width.
  check-content passes.

## 2026-12-26 · "Settle the order together" ends on an order that holds: drywall and inspection follow plumbing
Principle: a scrollytelling chapter's last frame is what the visitor reads
and remembers, so it has to show the outcome the words promise; the motion
should end on the same picture the reduced-motion version shows (WCAG 2.3.3
Animation from Interactions, and general scrollytelling practice: the
animation explains, the settled frame states; not re-read this run).
"Linked tasks" is Hoylu's own feature name, already used in this chapter's
"In Hoylu" line. hoylu.com could not be fetched this run (the fetch
permission prompt went unanswered again), so no copy or claim changed.
Problem shown: chapter 7 says the project manager and trade leads "agree a
sequence everyone signs up to". With motion on, the manager drags plumbing
after electrical, then the board holds still, but drywall stayed where it
was in the clash: it started before plumbing, which it depends on, with
inspection sitting under it. So the settled board, the one people read,
showed a broken order. Reduced motion already showed the proper sequence
(V1's "resolved" layout), so the two versions ended differently.
- script.js: a new follow() helper slides linked cards together, frame by
  frame, re-routing the dependency lines as they go, and stops if the
  chapter changes (like glide()). After the plumbing drag, drywall and
  inspection slide right to their "resolved" spots (0.7s), and the drywall
  lead's cursor rides along on its card. The settled board now matches
  reduced motion: framing, pour slab, electrical, plumbing, drywall,
  inspection, each after the one before. ?v=v5-98 (script.js only).
- Checked: screenshots of chapter 7 at 0.6s, 2.4s and 6s after it starts,
  at 1440x900 and 390x844 (before and after the change), and 390x844 with
  reduced motion (unchanged, the settled order from the start). Left
  chapter 7 mid-drag for chapter 8 and came back at both sizes: it replays
  and settles in the same order. Wheel-scrolled the whole page down and
  back to scrollY 0 at 1440x900 and 390x844, normal and reduced motion:
  chapters 0-9 activate both ways, hero active at the top, no console
  errors, page width stayed at the viewport width. check-content passes.
  The "Trades collide here" label and the opening clash (plumbing over
  electrical for about 1.5s) are unchanged.

## 2026-12-26 · Desktop: header links jump straight to their section, not through the whole journey
Principle: an in-page link should take the visitor where they asked, at
once; long animated scrolls waste time and disorient, and motion the visitor
didn't ask for should be kept short (Nielsen Norman Group, "Anchors OK?
Re-Assessing In-Page Links", and WCAG 2.3.3 Animation from Interactions;
general practice, not re-read this run). hoylu.com could not be fetched this
run (the fetch permission prompt went unanswered again), so no copy or claim
changed.
Problem shown: desktop scrolls smoothly (styles.css §2). From the top, the
header's Platform, Customers and FAQ links glided 7,000-12,000px for about
1.5s, through the whole journey: the drawing switched chapter six to nine
times on the way. "Skip the project journey" glided through the very
journey it offers to skip (about 2s), the closing "See their results"
glided 4,400px up, and the chapter picker glided 1.3s from chapter 1 to 9.
- script.js: a new "long jumps land at once" handler. An in-page link whose
  target is more than 1.5 screens away switches the glide off for that one
  jump. The chapter picker uses the same rule, and its no-glide path now
  really jumps (scrollTo "auto" had been following the CSS glide).
  Shorter moves still glide: "Follow a project", neighbouring chapters.
  Phones already jumped; reduced motion already jumped. ?v=v5-97 (script.js
  only).
- Measured at 1440x900 (settle time, chapter switches on the way; before →
  after): Platform 1.5s, 8 → 0.1s, 1; Customers 1.6s, 9 → 0.1s, 1; FAQ 1.6s,
  6 → 0.1s, 1; See their results 1.2s → 0.1s; picker 1→9 1.3s, 8 → 0.1s, 1;
  skip the journey about 2s → at once. Follow a project (0.6s) and picker
  1→2 (0.5s) unchanged. Landing positions unchanged (header links within
  6px), reduced-motion numbers unchanged.
- Checked: screenshots inspected at 1440x900 after the FAQ jump (250ms
  after the click: heading and all nine questions shown), after the
  platform jump, and after picker jumps to chapters 9 and 8 (the handover
  and reporting drawings framed as before; chapter 9 compared against the
  old script, identical). 390x844: first screen and the menu's FAQ link
  inspected, unchanged. Wheel-scrolled the whole page down and back to
  scrollY 0 at 1440x900 and 390x844, normal and reduced motion: chapters 0-9
  activate both ways, hero active at the top, no console errors, page width
  stayed at the viewport width. check-content passes.

## 2026-12-26 · Desktop: the chapter picker arrives with the first chapter, not beside the hero's demo button
Principle: the first screen should carry one clear action. Every extra
element there competes with it, and a progress indicator before any
progress tells the visitor nothing (Nielsen Norman Group on visual
hierarchy and signal-to-noise in the first screen; general practice, not
re-read this run). hoylu.com could not be fetched this run (the fetch
permission prompt went unanswered again), so no copy or claim changed.
Problem shown: on desktop and landscape tablets (961px and wider) the
chapter picker's nine circles showed at the right edge from the first
frame. At the hero none of them is current, they have no visible names
(only on hover), and the stage rail above the drawing already lists the
five stages. So the first screen had nine empty, unexplained circles
beside the headline, the proof and the demo button.
- script.js: the picker's `is-on` now also needs a chapter other than the
  hero (`reading !== "0"`). It fades in (the existing .4s fade) as
  chapter 1 becomes active, so it reads as "the story has started", and
  still leaves when the customer stories arrive. A link that opens
  mid-story (#chapter-5) shows it straight away. Phones are unchanged
  (no picker there). ?v=v5-96 (script.js only).
- Checked: at 1440x900, 1280x720, 1024x768 and 1920x1080, normal and
  reduced motion, the picker is hidden at the top and visible from
  chapter 1 on. Wheel-scrolled the whole page down and back to scrollY 0
  at those sizes and at 390x844 and 844x390: chapters 0-9 activate both
  ways, the picker never shows while the hero is active, no console
  errors, page width stayed at the viewport width. Screenshots of the
  hero (1440x900) and chapter 1 (1440x900, reduced motion) inspected:
  the hero has no circles, and chapter 1 shows the picker with Pre-design
  current. check-content passes.

## 2026-12-26 · Desktop: the handover chapter frames the board and the building, so the closed issues read
Principle: a scroll story's picture should be framed on what the words
describe, large enough to read without zooming; small interface text in
an illustration reads as texture, not proof (Nielsen Norman Group on
scrollytelling and on legible images that carry content; general
practice, not re-read this run). This is the closing chapter, right above
the demo ask. hoylu.com could not be fetched this run (the fetch
permission prompt went unanswered again), so no copy or claim changed.
Problem shown: on desktop the handover beat used the widest frame of the
whole journey, [-150, -70, 1000, 800], about a third of it empty plaza and
sky. At 1440x900 the board's Open / In progress / Done headers rendered
at 7.9px and the three closed issues at about 8.6px; at 1024x768, 4-5px.
- script.js: the desktop framing of the handover beat is now
  [-120, -80, 810, 740]: the board (with its "One handover plan" label)
  and the finished building, with room above the label so it stays clear
  of the header on tall screens. Phone and tablet framings unchanged.
  ?v=v5-95 (script.js only).
- Measured (font size × screen scale): at 1440x900 headers 9.5px and
  issue titles 10.6px; at 1920x1080 11.8 / 13.1px; at 1024x768 6.0 / 6.7px
  (was about 4.8 / 5.4). 390x844 unchanged (12.0 / 13.4px).
- Checked: handover screenshots inspected at 1440x900 (normal and reduced
  motion), 1280x800, 1920x1080, 1024x768 and 390x844 (normal and reduced):
  the board title, all three headers, the label and the whole building
  are on screen; nothing under the header or the left fade. Tried and
  rejected tighter frames ([-90, -30, 680, 580] cut the building off at
  the right; [10, 0, 790, 640] put the board's left edge in the fade).
  Wheel-scrolled the whole page down and back to scrollY 0 at 1440x900,
  390x844, 1024x768 and 1920x1080, normal and reduced motion: chapters
  0-9 activate both ways, hero active at the top, no console errors, page
  width stayed at the viewport width. check-content passes.

## 2026-12-26 · Portrait tablets: the handover chapter shows the whole board, not two nameless grey columns
Principle: a scroll story's picture has to say what it shows on its own;
a cropped interface with no labels reads as broken, not as proof (Nielsen
Norman Group on scrollytelling and on images that carry content; general
practice, not re-read this run). Tablets matter here: the page's field
chapters are about superintendents and foremen working on tablets.
hoylu.com could not be fetched this run (the fetch permission prompt went
unanswered again), so no copy or claim changed.
Problem shown: portrait tablets use the phone layout (up to 960px wide), so
they got the phone frame for the handover beat: just the Done column. On a
768x1024 screen it filled the drawing at about 2x. The board's title and the
Open / In progress / Done headers sat above the frame, and two empty grey
columns took up the left half. The closing chapter, right above the demo
ask, showed three cards on what looked like a broken slab.
- script.js: a frame may carry an optional `tablet` framing, used in the
  phone layout when the drawing box is 560px wide or more (`TABLET_MIN_W`).
  Only the handover beat has one, [16, 32, 346, 266]: the whole board.
  ?v=v5-94 (script.js only).
- Measured (text positions in the drawing): at 600x960, 768x1024, 820x1180,
  834x1194 and 960x1280 the board title, all three column headers and the
  closed issues are on screen and visible (at 768: headers at 13px, issue
  titles at 15px). 390x844, 540x900 and 1440x900 measure exactly as before
  (compared against the old script).
- Checked: handover screenshots at 600, 768, 834 and 960 wide (and 768
  with reduced motion), 390x844 and 1440x900 inspected. Going back from
  handover to the reporting chapter at 768 reframes on Insights as before.
  Wheel-scrolled the whole page to the bottom and back to scrollY 0 at
  1440x900, 390x844 and 768x1024, normal and reduced motion: chapters 0-9
  activate both ways, hero active again at the top, no console errors, page
  width stayed 1440 / 390 / 768. check-content passes.

## 2026-12-26 · Moving from the journey into the platform section no longer stalls a frame
Principle: the same as the entry below. Long main-thread tasks (over 50ms)
drop frames and delay taps (web.dev on long tasks and Interaction to Next
Paint; general practice, not re-read this run). Keep style invalidation
narrow: no selectors ending in `*` under a state class. hoylu.com could not
be fetched this run (the fetch permission prompt went unanswered again), so
no copy or claim changed. This finishes the one whole-drawing restyle the
entry below left alone.
Problem shown: `.is-offscreen .site * { animation-play-state: paused }`
made every on/off-screen switch of the drawing restyle all ~1,890 of its
elements. A Chrome trace of a wheel scroll from the handover chapter into
the platform section and back (CPU slowed 4x, three runs at each size)
showed two such restyles per crossing, 31-89ms each, and long tasks of
52-100ms in four of the six runs, right as the platform section scrolls in.
- styles.css: the rule now names the four animated parts of the drawing,
  `:is(.dep, .signal-path, .tn-line, .rain line)`, with a comment to add any
  new one. ?v=v5-93 (styles.css only).
- Measured, same scroll: no long tasks in any run at 1440x900 or 390x844;
  no whole-drawing restyles (at 1440 one 328-element restyle of 4-17ms
  remains). Toggling the class in the page (4x CPU): median about 29ms
  before, about 7ms after.
- Checked: the rain, pulse and tender-flow animations still report
  "running" on screen in their chapter and "paused" once the drawing is off
  screen. Wheel-scrolled the whole page to the bottom and back to scrollY 0
  at 1440x900 and 390x844, normal and reduced motion: every drawing scene
  reached, hero active again at the top, no console errors, page width
  stayed 1440 / 390. Screenshots of the rain chapter and, after scrolling
  back up from the platform section, the reporting chapter inspected at
  both sizes and both motion settings; they render as before. axe-core: no
  violations at 1440 and 390 (before the change). check-content passes.

## 2026-12-26 · Chapter changes restyle a quarter of the drawing, so scrolling the journey drops fewer frames
Principle: a scroll story only holds people if it stays smooth on the
mid-range phones and tablets field teams use. Main-thread tasks over 50ms are
"long tasks" that drop frames and delay taps (web.dev on long tasks and
Interaction to Next Paint; general practice, not re-read this run). The
fix: keep style invalidation narrow (avoid selectors whose last part is
`*` under a state attribute). hoylu.com could not be fetched this run (the
fetch permission prompt went unanswered again), so no copy or claim changed.
Problem shown: a Chrome trace of 30 wheel scrolls through the journey (CPU
slowed 4x to stand in for a mid-range phone) showed every scene change
restyling all ~1,920 elements of the drawing, 33-94ms each. The cause was
three pointer-events rules ending in `#cards *`, `#sheet *` and
`.reports *` under `[data-step]`: Chrome can't tell which descendants a
`*` matches, so it restyles the whole subtree whenever data-step changes.
The drawing has had nothing to hover or click since trajectory pass 4.
- styles.css: those three rules are replaced by one inherited
  `.stage-art { pointer-events: none; }`. Nothing inside the drawing sets
  pointer-events back. ?v=v5-92 (styles.css only).
- Measured (two runs each, 4x CPU): scene changes now restyle ~500
  elements, median 22-27ms (was ~1,920 elements, median about 58ms); total
  style recalculation over the scroll 960-990ms down to 600-670ms; long
  tasks 13-14 down to 7-9 at 1440x900 and 10 down to 5-6 at 390x844. One
  whole-drawing restyle remains, when the drawing scrolls off screen
  (`.is-offscreen .site *` pauses looping motion). It runs once each way and
  was left alone.
- Checked: wheel-scrolled the whole page to the bottom and back to scrollY 0
  at 1440x900 and 390x844, normal and reduced motion: chapters 0-9 all
  activated, hero active again at the top, no console errors, page width
  stayed 1440 / 390. The reporting chapter screenshot (1440, both motion
  settings) and the phone scroll screenshots inspected; they render as
  before. Every chapter's story link is still the element under the pointer
  at its centre at both sizes. check-content passes.

## 2026-12-26 · The smallest phones see "Request a demo" in the first screen
Principle: the primary call to action belongs in the first screen on every
device (the "Phones keep the headline, chapters and demo button in reach"
entry, 2026-12-22, applied it from 360px up; WCAG 2.2 reflow, 1.4.10, asks
the page to work at 320 CSS px). hoylu.com could not be fetched this run
(the fetch permission prompt went unanswered again), so no copy or claim
changed; this is a layout fix only.
Problem shown: under 360px wide the headline kept its 35.2px floor, so "One
visual plan for" (311px at that size) broke over two lines in the 280px
column and the headline took four lines (147px); the eyebrow's .16em
tracking (318px) wrapped it to two lines as well. On a 320x640 screen the
demo button started at 661px, entirely below the first screen. 360px and up
were fine (three-line headline, button at 581px on 360x640).
- styles.css, new block at the end, only at max-width 359px and min-height
  501px: hero h1 1.9375rem (31px, three lines), hero eyebrow letter-spacing
  .04em (11px type kept, one line), hero lede 16px / 1.5. ?v=v5-91
  (styles.css only).
- Measured: 320x640 demo button 586-634px (was 661-709px), fully in the
  first screen; 320x568 it starts at 569px (was 644px), still just below.
  360x640, 375x667, 390x844 and 1440x900 measure exactly as before.
- Checked: hero screenshots at 320x640 (normal and reduced motion), 390x844
  and 1440x900 inspected. Wheel-scrolled the whole page to the bottom and
  back to scrollY 0 at 1440x900, 390x844 and 320x640, normal and reduced
  motion: hero active again at the top, no console errors, page width stayed
  1440 / 390 / 320. axe-core: no violations at 1440 and 390 (before the
  change). check-content passes.

## 2026-12-26 · Phones: the proof sits straight under the demo button, "Follow a project" after it
Principle: put the evidence next to the ask; a visitor deciding whether to
tap "Request a demo" should see the customer result without scrolling (the
"Hero proof moved up beside the demo button" entry, 2026-12-21, applied it
on desktop; Nielsen Norman Group on social proof near calls to action, not
re-read this run). hoylu.com could not be fetched this run (the fetch
permission prompt went unanswered again), so no copy or claim changed.
Problem shown: up to 700px wide the demo button fills the row, so "Follow a
project" took a 54px row of its own between the button and the Chandos
result. Measured at nine phone sizes: the Chandos result started at 744px on
a 360x740 screen (fully below the first screen), and the "130,000+ users"
line was cut off at 360x800, 390x844, 393x852 and 414x896.
- index.html: a second "Follow a project" link at the end of .hero-trust,
  under the user count; the original link gets .hero-follow.
- styles.css, new block at the end: up to 700px the original link is
  display:none and the copy shows (44px tap target); above 700px nothing
  changes (link beside the button, copy hidden), so it's never announced
  twice. ?v=v5-90 (styles.css only).
- Measured: the Chandos result moves up 54px on every phone (390x844:
  730-772px, was 784-826px; 360x740: starts at 690px, first two lines in
  the first screen); the user count now ends inside the first screen at
  360x800, 390x844, 393x852, 412x915, 414x896 and 430x932 (was 412x915 and
  430x932 only). 360x640 and 375x667 still show the button but not the proof.
- Checked: hero screenshots at 360x740 and 390x844 (normal and reduced
  motion), 390x844 scrolled to the link, 768x1024 and 1440x900 (unchanged,
  link beside the button) inspected. Wheel-scrolled the whole page to the
  bottom and back to scrollY 0 at 1440x900, 390x844 and 360x740, normal and
  reduced motion: chapters 0-9 all activated, hero active again at the top,
  no console errors, page width stayed 1440 / 390 / 360. Clicking the
  visible "Follow a project" lands on chapter 1 at every size. check-content
  passes.

## 2026-12-26 · The FAQ stops repeating the integrations list right above it
Principle: an FAQ should answer what buyers still wonder after the page, not
repeat it (NN/g, "FAQs: Still Useful After All These Years",
https://www.nngroup.com/articles/faqs-still-useful/, as applied in the
2026-12-23 entry; not re-read this run). hoylu.com could not be fetched this
run (the fetch permission prompt went unanswered), so nothing new is claimed.
Problem shown: "Can Hoylu connect to our existing tools?" listed P6 and
Microsoft Project imports, CSV, Office, Power BI and map embeds, Teams and
Webex, then said "See the integrations page for current details". The
Integrations section directly above the FAQ shows the same eight items, each
with a line on what it does, plus a demo ask for P6 and Project users and the
"All integrations" link. The 2026-12-23 pass dropped the other questions that
restate the page; this one was left behind.
- index.html: the question is removed (nine remain, buying questions first as
  before); the FAQPage JSON-LD rebuilt with `hoyluv5-site.py --faq-only`
  (nine questions). Nothing linked to #faq-integrations. No styles.css or
  script.js change, so no ?v= bump.
- Measured: FAQ section 897px to 828px at 1440x900, 1,669px to 1,570px at
  390x844; the closing demo ask arrives that much sooner.
- Checked: FAQ screenshots at 1440x900 and 390x844 inspected (list, open PPC
  answer, the "Question not on the list?" box and the closing scene below).
  Wheel-scrolled the whole page to the bottom and back to scrollY 0 at both
  sizes, normal and reduced motion: chapters 0-9 all activated, hero active
  again at the top, no console errors, page width stayed 1440 / 390.
  axe-core: no violations at either size (before the change). check-content
  passes.

## 2026-12-26 · Phones held sideways: the stage rail no longer cuts off "Client handover"
Principle: content has to fit the screen it's shown on, including a phone
turned sideways and a laptop zoomed to 200% (WCAG 2.2 success criterion
1.4.10 "Reflow", https://www.w3.org/WAI/WCAG22/Understanding/reflow.html,
not re-read this run). No copy or claim changed; hoylu.com could not be
fetched this run (the fetch permission prompt went unanswered).
Problem shown: measuring the rail above the drawing at 19 screen sizes found
it running off the right edge at every landscape size 720px wide or less
(568x320, 640x360, 667x375, 683x384, 640x400, 640x480). There the rail sits
right of the chapter words in a 330-400px space, but its five columns kept
their 88px phone width (440px), so "Client handover" read "Client h" in the
hero and in the handover chapter, the one chapter where it is the stage name.
- styles.css, new block at the end: under 961px wide and 500px tall, the
  five columns share the rail's own width (still equal, so the dots don't
  shift between chapters), the first name starts at the rail's left end and
  the last ends at its right end. Portrait phones, tablets and desktop are
  untouched. ?v=v5-89 (styles.css only).
- Measured: at 640x360 the rail now spans 243-614px (was 243-683px on a
  640px screen); "Client handover" 496-614px, "Pre-design" from 243px; at
  568x320 the rail ends at 545px. 740-932px landscape sizes, which already
  fit, now spread over the rail's width (812x375: 309-780px, was 324-764px).
- Checked: screenshots of the hero, construction and handover chapters at
  640x360, 667x375, 568x320 and 812x375 inspected: every stage name whole
  and inside the screen, clear of the chapter words. 1440x900 and 390x844
  hero screenshots (normal and reduced motion) look as before. Wheel-scrolled
  the whole page to the bottom and back to scrollY 0 at 1440x900, 390x844 and
  667x375, normal and reduced motion: no console errors, page width stayed
  1440 / 390 / 667. check-content passes.

## 2026-12-26 · The owners card stops repeating Sweco's 15 hours from the results above
Principle: cut what repeats; a figure shown twice reads as filler and pushes
the next decision further down (Nielsen Norman Group heuristic 8, "Aesthetic
and minimalist design", https://www.nngroup.com/articles/ten-usability-heuristics/,
not re-read this run). hoylu.com could not be fetched this run (both fetches
stopped on an unanswered permission prompt), so nothing new is claimed; the
quote, role and story link stay as taken from hoylu.com's Sweco story
(https://www.hoylu.com/sweco-keeps-the-east-link-project-on-track-with-hoylu/)
by earlier runs.
Problem shown: the Customers results card already says "15 hours of meeting
time a week saved for his team, Henrik Karlsson of Sweco estimates. Sweco
checks construction on the East Link rail project for the client, the
Swedish Transport Administration." One screen further down, the owners card
caption said both things again ("checking construction on a rail project for
the client, the Swedish Transport Administration. He estimates it saves his
team 15 hours of meeting time a week."). Its four-line caption made the
owners card the tallest team card and set the height of its row.
- index.html, Solutions, owners card: the caption reads "Henrik Karlsson,
  Coordinating building controller, Sweco, checking construction for the
  Swedish Transport Administration." with "Read the story" as before. The
  quote, demo button and "Hoylu for owners" link are unchanged. The figure
  stays once, in the Customers results with its source link.
- Measured: caption 139px to 80px at 1440x900 and 1024x768 (119px to 80px at
  390x844); owners and design cards 454px to 400px at desktop; Solutions
  section 54px shorter at 1440x900 and 1024x768, 39px at 390x844. No
  styles.css or script.js change, so no ?v= bump; the team copy is not in
  the generator.
- Checked: owners card screenshotted and inspected at 1440x900 and 390x844
  (normal and reduced motion); caption lines up with AFRY's beside it,
  nothing clipped. Wheel-scrolled the whole page to the bottom and back to
  scrollY 0 at both sizes, normal and reduced motion: no console errors, page
  width stayed 1440 / 390. check-content passes.

## 2026-12-26 · Customer quotes stop repeating the journey; Veidekke's Excel switch takes the slot
Principle: proof persuades through more distinct voices and companies, and
the same testimonial shown twice reads as filler; cut what repeats (Nielsen
Norman Group heuristic 8, "Aesthetic and minimalist design",
https://www.nngroup.com/articles/ten-usability-heuristics/, not re-read this
run). hoylu.com could not be fetched this run (the homepage fetch's
permission prompt went unanswered), so nothing new is claimed: the quote and
its context come from hoylu.com's "Veidekke Sweden takes on Stockholm's
largest environmental project with Hoylu"
(https://www.hoylu.com/veidekke-sweden-takes-on-stockholms-largest-environmental-project-with-hoylu/),
read and used in the FAQ by the 2026-12-24 run.
Problem shown: a quote count over the page found Scott Ashe's "The
predecessor/successor links have been very helpful..." twice, in chapter 7
(one floor, many trades) and again as the first quote under Customers (put
there by the 2026-12-25 "20-40%" entry). Meanwhile Veidekke, the one
published story about leaving Excel, Hoylu's commonest rival, only appeared
inside a closed FAQ answer.
- index.html, customers quotes: the first quote is now Niklas Nyström,
  groundwork construction manager, Veidekke Sweden: "It's a better-used
  Excel. You can follow up about things a lot easier with this one.", with
  one context line (Excel short-interval planning until the Sickla
  wastewater project's size made it unworkable) and "Read the Veidekke
  story". Chapter 7 keeps Walbridge's quote; Walbridge stays in the hero
  names, chapter 9's review and the closing list. Dropped with the card:
  "since 2020, now enterprise-wide".
- index.html, FAQ "We plan on sticky notes or in Excel today. Why switch?":
  the Nyström quote sentence is removed so it shows once; the rest of the
  answer and its Veidekke link stay. FAQ structured data rebuilt with
  `python3 scripts/hoyluv5-site.py --faq-only`.
- Every quote on the page now appears once (16 quotes, counted). No
  styles.css or script.js change, so no ?v= bump. The two quote cards are
  now the same height on desktop (168px each at 1440x900; before 210px with
  the right one half empty), the section 42px shorter at 1440x900 and 84px
  at 390x844.
- Checked: quotes and the opened FAQ answer screenshotted and inspected at
  1440x900 and 390x844, normal and reduced motion; nothing clipped, no card
  overflow. Wheel-scrolled the whole page to the bottom and back to scrollY 0
  at both sizes, normal and reduced motion: no console errors, page width
  stayed 1440 / 390 (no horizontal overflow). axe-core (before the change,
  1440x900 and 390x844 at three scroll points and with the phone menu
  open): no violations. check-content passes.

## 2026-12-26 · Integrations: the demo ask sits beside its words, and the fine print stops contradicting the list
Principle: keep repeated patterns consistent so readers recognise them (Nielsen
Norman Group, "Consistency and standards", heuristic 4,
https://www.nngroup.com/articles/consistency-and-standards/), and cut text
that repeats or conflicts with the content above it. hoylu.com pages could not
be fetched this run (fetch permission unanswered), so no new claim; the
integrations named are unchanged.
Problem shown: the P6 / Microsoft Project demo panel was meant to match the
customers panel, words on the left and button on the right (the 2026-12-22
entry). Adding "How the import works" made the actions too wide for that, so
on desktop they fell to a row of their own under the words. At 1440x900 the
panel was 191px tall with its right half empty. Below it, the fine print
("Schedules and spreadsheets come in by import; reports, maps and files are
embedded; ...") repeated the four column headings and contradicted one of
them: Microsoft Office is listed under "File imports", but the line called
files "embedded".
- styles.css: from 961px wide the panel's words take the space left beside
  the button and link, so they sit on the right again. 127px tall at
  1440x900 and 116px at 1024x768. Below 961px it stacks as before.
- index.html: the fine print reads "Integrations as listed on hoylu.com.",
  the same wording as the customers section, followed by "All integrations".
  The review note stays. ?v=v5-88 on styles.css.
- The integrations section is 64px shorter at 1440x900, 85px at 1024x768
  and 41px at 390x844.
- Checked: panel measured at 1920, 1440, 1280, 1180, 1100, 1024, 961, 960,
  768, 390 and 320px. Actions sit beside the words from 1024px up and below
  them from 961px down, with no overflow. A first try overflowed phones
  (390px page was 518px wide), so the rule only applies from 961px; it was
  fixed before pushing. Screenshots inspected at 1440x900, 1024x768 and
  390x844 (reduced motion). Wheel-scrolled the whole page forward and back
  at 1440x900, 1024x768 and 390x844 (normal and reduced motion): reached the
  bottom, back at scrollY 0, no console errors, no horizontal overflow.
  axe-core (run before the change, 1440x900 and 390x844, FAQ open): no
  violations. check-content passes.

## 2026-12-26 · Small laptops and landscape tablets see all four platform tabs
Principle: tabs only work when every tab label can be seen at once (Nielsen
Norman Group, "Tabs Used Right", https://www.nngroup.com/articles/tabs-used-right/:
show all tabs, keep labels short and scannable). The 2026-12-25 entries fixed
this for portrait tablets (701-960px) and desktops from 1180px; the width in
between was left out. hoylu.com pages could not be fetched this run (fetch
permission unanswered), so no copy or claims change; this is a measured fix.
Problem shown: at 961-1179px (iPad landscape 1024x768, iPad Air 1180x820
held just under, small laptops) the tab column was 220-247px, so
"Collaborate visually", "Coordinate execution" and "Understand performance"
each broke over two lines, tabs ran 124-152px tall, and with the section
heading at the top of the screen the list ended 858-880px down: below the
fold at 961x700, 1024x768, 1100x800 and 1179x820. The hidden tab is the one
that holds automatic PPC and Project Insights.
- styles.css: at 961-1179px the tab column is a fixed 272px with 16px names
  on one line (256px and 15px under 1040px), the same treatment as from
  1180px a step tighter. Tabs are 95-97px tall; the list now ends at 690px
  (961x700), 700px (1024x768), 715px (1100x800) and 723px (1179x820), inside
  the screen. Phones, portrait tablets and 1180px+ are unchanged. ?v=v5-87.
- Trade-off: from 961 to about 975px the panel is 36px narrower than before,
  so "Keep commitments connected" and two "See ..." links take one more line
  there; from 980px up the panel's line breaks match the old layout.
- Checked: names on one line with no overflow inside any tab at 961, 1024,
  1100 and 1179px; screenshots inspected at 1024x768 (tabs 1 and 4),
  961x700 (tab 3) and 1179x820 (tab 4), all four tabs visible with the panel
  readable; 1180x820 and 1440x900 measured identical to before. Wheel-
  scrolled the whole page forward and back at 1440x900, 1024x768 and 390x844
  (normal and reduced motion): reached the bottom, back at scrollY 0, no
  console errors, no horizontal overflow. check-content passes.

## 2026-12-26 · Phones: the stage rail names its stage at a readable size
Principle: text below about 11px is hard to read on a phone at arm's length
(Apple Human Interface Guidelines, typography: 11pt is the smallest default
size it lists); the page's own chapter eyebrows already use 11px. hoylu.com
pages could not be fetched this run (fetch permission unanswered), so no new
claim or copy; this is a measured fix.
Problem shown: a font-size sweep of every visible text node at 390x844 found
the stage rail above the drawing was the smallest text on the page: the
current stage's name (and "Pre-design" / "Client handover" in the hero) was
9px. It is the one cue that tells a phone reader where the story is.
- styles.css: on screens up to 960px wide the rail's name is 11px (letter
  spacing .04em). On screens up to 480px "Client handover" ends under its
  dot instead of centring on it, because at 11px a centred label ran 8px off
  a 320px screen and 2px off a 360px one; now it ends 24-29px inside at
  320-390px. Desktop and tablet-landscape rails are unchanged. ?v=v5-86.
- Checked: label boxes measured at 320x640, 360x740, 375x667, 390x844,
  430x932, 844x390 and 768x1024 in every stage: all inside the screen, and
  their bottom edge stays 3px above the drawing. Screenshots of the rail at
  390x844 (normal and reduced motion) and 375x667 inspected in the hero,
  construction and handover stages. Wheel-scrolled the whole page forward and
  back at 1440x900, 390x844 (normal and reduced motion) and 375x667: back at
  scrollY 0, no console errors, no horizontal overflow. axe-core: no
  violations at 1440x900 or 390x844. check-content passes.

## 2026-12-26 · The closing drawing appears as it scrolls in, not after a blank band
Principle: large empty bands mid-page read as the end of the page, so people
stop scrolling before the content below ("false floor" / illusion of
completeness, Nielsen Norman Group). Here the band sat right above the
closing demo ask.
Problem shown: the closing section only started its reveal once 35% of it
was on screen, and the section is very tall (about 1,300px on desktop,
1,600px on phones). Until then the finished-building drawing and the Hoylu
mark were invisible, so their space showed as a blank band. Measured at the
moment it appeared: 380px of the drawing's space was already on screen at
1440x900, 326px at 1280x800, 480px at 390x844 and 453px at 375x667. On
phones that is more than half the screen empty below the FAQ links.
- script.js: the closing observer watches the drawing itself and starts
  once its top edge is 12% of the screen up from the bottom (it falls back
  to the section if the drawing is hidden). The same fade and rise as
  before, nothing else changes. Now 90-120px of the drawing is on screen when
  it starts, at all four sizes. ?v=v5-85 on script.js.
- Checked: screenshots at the same scroll positions as before at 1440x900
  and 390x844 (normal and reduced motion) show the building where there
  was blank space; wheel-scrolled the whole page forward and back at
  1440x900 and 390x844 (normal and reduced motion): back at scrollY 0, no
  console errors, no horizontal overflow. Full-page screenshot sets at
  1440x900 and 390x844 (reduced motion) inspected. check-content passes.

## 2026-12-26 · Phones: the closing section's two small links get a full-size tap target
Principle: touch targets of at least 44px (Apple HIG; WCAG 2.5.5) so a
thumb hits the link it means; the page already grows every small source
link this way (the 2026-12-21 "Proof links get a full-size tap target" and
2026-12-24 "FAQ source and demo links are easy to tap" entries). hoylu.com
pages could not be fetched this run (fetch permission unanswered), so no
new claim or copy; this is a measured fix.
Problem shown: two links added to the closing section after that rule were
left out of it. Measured at 390x844 and 375x667 (touch): "How Hoylu
describes it" under "Get more from your demo" was a 19px-tall target, and
"See their results" 35px. Tapping 10px above or below the first missed it.
- styles.css: under @media (pointer: coarse) both links get the invisible
  ::after hit area the other source links use (inset -13px for the 19px
  link, -5px for the 35px one), so each is 45px tall. Nothing moves or
  changes colour; mouse and trackpad screens are unchanged. ?v=v5-84.
- Checked: elementFromPoint 10px above and below "How Hoylu describes it"
  now lands on the link at 390x844 (normal and reduced motion) and 375x667;
  "See their results" 3px outside its old box. Screenshots of the closing
  section inspected at 1440x900 and 390x844: identical layout. Wheel-scrolled
  the whole page forward and back at 1440x900, 390x844 (normal and reduced
  motion) and 375x667: back at scrollY 0, no console errors, no horizontal
  overflow. check-content passes.

## 2026-12-26 · "Get more from your demo" says who the demo is with
Principle: uncertainty about what happens after the click is a main reason
B2B visitors don't request a demo; saying plainly what the demo is (and who
runs it) next to the ask lowers that anxiety (the 2026-12-21 "Closing CTA
answers what happens next?" entry; Unbounce, "Why your SaaS demo landing
page isn't converting", https://unbounce.com/?p=148105).
Problem shown: the closing panel's hidden review note said demo format
wasn't published on hoylu.com, so the page never told visitors who they'd be
talking to. Read this run: https://www.hoylu.com/meet/ (the page every
"Request a demo" button opens) describes itself as "Schedule a 1:1 demo with
a Hoylu sales representative!" (its page description). It still states no
length or follow-up, and the pricing page (https://www.hoylu.com/plans/)
adds nothing on demos.
- index.html: under "Get more from your demo", a new lede: "It's a
  one-to-one demo with a Hoylu sales representative, so you can ask about
  your own project." with a "How Hoylu describes it ↗" link to /meet/. The
  review note now says where "one-to-one" comes from and that length and
  follow-up still need Hoylu's confirmation. No new claims elsewhere.
- styles.css: .demo-prep .prep-lede (centred, 640px max, muted body text,
  link in the soft blue). ?v=v5-83. No JS or drawing change.
- Checked: screenshots inspected of the panel at 1440x900, 768x1024 and
  390x844 (normal and reduced motion): two lines on desktop, four on phones,
  link kept on one line, nothing clipped. Wheel-scrolled the whole page
  forward and back at all four: back at scrollY 0, no console errors, no
  horizontal overflow. axe-core (WCAG 2.2 AA + best practice) reports no
  violations at 1440 and 390. check-content passes.

## 2026-12-26 · Very short phones: chapter words no longer sit on the stage rail or the drawing
Principle: text laid over a busy picture loses legibility, and on a phone
the words must win (the reason for the 2026-12-24 "words sit below the
drawing" entry and TRAJECTORY.md pass 6). hoylu.com and outside articles
could not be fetched this run (fetch permission unanswered), so this is a
measured layout fix, not a copy change.
Problem shown: when the page is about 600px tall or less (an iPhone SE in
Safari with its bars showing, roughly 375x548; small Androids such as
360x560), six chapters' pinned words were taller than the room under the
stage rail. Measured at 375x548: chapters 2, 3, 6, 7, 8 and 9 reached 34-109px
above the rail's bottom, so "Construction · when plans change" sat on the
rail's "Construction", headlines ran through the look-ahead bars and the
"Weather logged" label, and chapter 6 and 9's eyebrows went under the header.
Taller phones (390x844, 375x667, 390x664) were already clear of the rail.
- styles.css: at 600px tall or less (portrait phones only) the chapter
  eyebrow is kept for screen readers only (the rail above already names the
  stage), and the room under the words for Safari's toolbar is 40px, not
  64px (at that height the bars sit below the page). New .j-card.is-tall:
  the page colour fades in behind a card's words over its top padding.
  ?v=v5-82.
- script.js, measureLayout: a card is .is-tall (phones only) when its words
  would leave less than 72px of drawing under the rail's dots and stage name
  (measured on the small viewport, so Safari's bars sliding don't flip it).
  At 375x548 and 360x560 that is chapters 3, 6, 7, 8 and 9; at 375x667 and
  390x664 only the closing chapter 9, whose handover board showed as a faded
  sliver there anyway; none at 390x844 or on desktop and tablets. ?v=v5-30.
- Checked: screenshots inspected of every pinned chapter at 375x548 (normal
  and reduced motion) and 360x560, chapter 9 at 375x667 and 390x664: words
  start under the rail, no label or bars behind a headline, demo button and
  "Read the story" links in view. Wheel-scrolled the whole page forward and
  back at 1440x900, 768x1024, 390x844 (touch, normal and reduced motion) and
  375x548 (touch, normal and reduced motion): back at scrollY 0, no console
  errors, no horizontal overflow. check-content passes.

## 2026-12-26 · The footer offers the 5-minute demo video beside "Request a demo"
Principle: people who reach the footer have usually read the page without
finding what they wanted, and use it as a "second chance to be convinced"
(Nielsen Norman Group, "Web Page Footers 101",
https://nngroup.com/articles/footers, read this run). A visitor who got that
far and still hasn't asked for a demo is likely not ready to talk to sales.
Problem shown: the footer's "Get started" column offered only "Request a
demo", "Log in" and "Getting started" (the last two are for existing users),
so the not-yet-ready visitor had no low-commitment next step there. Hoylu's
5-minute demo video was linked once, in the platform section, 6,000px
(desktop) to 10,000px (phone) above. hoylu.com could not be fetched this run
(fetch permission unanswered), so no copy or claims change; the video link
is the same hoylu.com URL the platform section already uses.
- index.html: "Watch the 5-minute demo ↗" added under "Request a demo" in
  "Get started", so the column now has four links like the other three.
  "5-minute" is kept on one line (new .nowrap rule) so narrow footers don't
  break it as "5-" / "minute". styles.css ?v=v5-81. No JS or drawing change.
- Checked: screenshots inspected of the footer at 1440x900 (one line),
  768x1024 and 390x844 (normal and reduced motion; wraps as "Watch the /
  5-minute demo"). Wheel-scrolled the whole page forward and back at
  1440x900, 390x844 (touch, normal and reduced motion), 768x1024 and
  1280x720 (reduced motion): back at scrollY 0, no console errors, no
  horizontal overflow. axe-core (WCAG 2.1 AA + best practice) reports no
  violations at 1440 and 390. check-content passes.

## 2026-12-26 · Phones: the handover chapter's three closed issues read again
Principle: in scrollytelling the picture must show what the words claim
(the reason for TRAJECTORY.md pass 6 and the 2026-12-25 handover framing),
and this is the frame that sits right above the journey's closing demo ask.
Problem shown: the 2026-12-25 entry framed the Done column so "Fire alarm
test", "Commissioning" and "Lift inspection" read at 390x844 with 200px of
room. Re-measured this run, the final card is now taller (two rows of
links under the demo ask), the room is 166px, the cards land at 0.89x and
all three titles fall under the 9.5px floor (script.js, MIN_TEXT_PX), so
"Deliver what you planned" sat under three blank white cards, the last one
in the fade. hoylu.com could not be fetched this run (fetch permission
unanswered), so no copy or claims change.
- styles.css: on portrait phones (600px wide or less, over 500px tall) the
  last chapter drops "See the platform ↓" under its demo button. The
  platform section is the next thing on the page and the header menu
  reaches it; the demo button stays. The card's 64px bottom room for
  Safari's toolbar is kept. Tablets and desktop keep the link (checked at
  768x1024 and 1440x900). Room 166 → 214px at 390x844. ?v=v5-80.
- script.js, CHAPTERS[6] beat 2 phone frame [244, 98, 112, 186] →
  [244, 102, 112, 186]: the first card starts ~8px under the stage rail
  instead of 11px of empty drawing, so the third card sits higher in the
  fade. Desktop frame unchanged. ?v=v5-29.
- Measured: at 390x844 the three titles are visible (were 0 of 3), cards at
  y 108-250 under the rail's 99; 430x932 and 412x915 unchanged in effect
  (titles visible, cards 4-6px lower). 375x667, 390x664 and 360x740 still
  show the cards as shapes (room 96-115px), as before.
- Checked: screenshots inspected of chapter 9 at 390x844 (normal and
  reduced motion, and scrolling back up from the platform), 430x932,
  360x740, 768x1024 and 1440x900. Wheel-scrolled the whole page forward and
  back at 1440x900, 390x844 (touch), both with reduced motion, and 768x1024:
  chapters 0-9 activate both ways, back at scrollY 0, no console errors, no
  horizontal overflow. check-content passes.

## 2026-12-26 · Phones: the platform section stops repeating the same board three times
Principle: a long mobile page costs attention with every screen, so each
screen should add something new; repeated material is the kind of filler
readers skim past (Nielsen Norman Group, "Scrolling and Attention",
https://www.nngroup.com/articles/scrolling-and-attention/, and "Tabs, Used
Right" already cited on 2026-12-22; known references, not fetched this run).
Problem shown: at 700px and narrower the four platform panels stack (since
2026-12-22), and panels 02, 03 and 04 each drew the same "Level 2 ·
Look-ahead" board under the P6 milestones, one after another. Screenshots at
390x844 showed the board three times in a row; 04 shows it in full with the
Insights panel beside it, and 02's and 03's differences (lock and link marks)
are a few pixels at phone size. The section was 3,393px tall, four screens,
between the journey's demo ask and the customer results. hoylu.com could not
be fetched this run (fetch permission unanswered), so no copy or claims change.
- styles.css: when the panels are stacked (.showcase-grid.is-stacked), panels
  02 and 03 hide their illustration and keep their kicker, heading, text and
  "See ... ↑" link, which jumps to the journey chapter that draws that moment
  (chapter 4 and chapter 7). Panel 01 (the workspace) and 04 (board plus
  Insights) keep theirs, so "The pictures above are illustrations" stays true.
  Phone platform section 3,393 → 2,658px (735px, nearly a screen less before
  the customer results). Desktop and tablet tabs (701px and wider) unchanged:
  every tab still shows its picture. styles.css ?v=v5-79. No HTML text or JS
  change.
- Checked: screenshots inspected of the stacked platform at 390x844 (four
  frames through the section; 02 and 03 read as clean text panels with their
  dividers) and 1440x900 with tab 3 chosen (picture shown as before); tabs 2
  and 3 clicked at 1440, each picture 478px tall; resized 1440 → 390 → 1440
  and the tab panels came back with tab 3 selected. Wheel-scrolled the whole
  page forward and back at 1440x900, 390x844 (touch), both with reduced
  motion, plus 700x900 (stacked) and 760x1000 (tabs): chapters 0-9 activate
  both ways, back at scrollY 0, no console errors, no horizontal overflow.
  check-content passes.

## 2026-12-26 · Small phones: the header's Demo and Menu buttons stay inside the page margin
Principle: on a compact screen, content and controls share one consistent
side margin (Material Design 3, "Layout basics": compact windows use 16dp
margins, https://m3.material.io/foundations/layout/applying-layout/compact,
from general practice, not fetched this run), and the header's Demo button
is the one demo ask that is always on screen. Problem shown: below 360px
wide (iPhone SE 1st gen, small Androids, zoomed-in phones) logo + Demo +
Menu needed 328px at the existing 14px gaps. Measured: at 320px Menu ended
at x=312, 12px into the 20px page margin (8px from the screen edge against
the logo's 20px); at 340px it touched the screen edge; at 341px it ran 7px
into the margin. 360px and wider already fitted. hoylu.com could not be
fetched this run (fetch permission unanswered), so no copy or claims change.
A search for a published pre-design or handover customer story was repeated
and again found nothing to quote, so chapters 1 and 9 stay as they are.
- styles.css: at 359px and narrower the header gap is 10px (was 14), the
  Demo button's side padding 12px (was 14) and Menu's 10px (was 12). Demo
  91px wide (was 95), Menu 70px / 85px with its caret (was 74 / 89); tap
  targets stay 44px tall. Now Menu ends at x=300 (320px), 320 (340px), 321
  (341px), 339 (359px): each exactly or within 20px of the edge, matching
  the logo. 360px and wider are unchanged (measured identical at 360, 375,
  390 and 414px). styles.css ?v=v5-78. No HTML text or JS change.
- Checked: measured header positions at 320, 340, 341, 350, 359, 360, 375,
  390 and 414px. Screenshots inspected: 320x568 hero header before and
  after and with the menu open (all seven links readable, panel full
  width), 390x844 and 1440x900 hero (unchanged). Scrolled the whole page
  forward and back at 1440x900, 390x844 and 320x568 (touch), plus 390x844
  and 1440x900 with reduced motion: chapters 0-9 activate both ways, back at
  scrollY 0, no console errors, no horizontal overflow. axe-core 4 found no
  violations at 1440x900 or 390x844. check-content passes.
- Noticed, not changed: at 320px the stage rail's "Client handover" label
  sits close to the right edge; it is fully visible, so left for now.

## 2026-12-25 · Desktop platform tabs keep each capability's name on one line
Principle: the four platform tabs are the page's list of what Hoylu does,
and tab labels work when they read at a glance (Nielsen Norman Group, "Tabs
Used Right": "Tab labels should usually be 1-2 words" and "Short labels are
more scannable", https://www.nngroup.com/articles/tabs-used-right/). The
labels are already two words; the layout was splitting them. Problem shown:
at every desktop width from 1180 to 1920px the tab column left the names
~173px, so "Collaborate / visually" (needs 180px), "Coordinate / execution"
(199px) and "Understand / performance" (235px) each broke over two lines;
only "Plan together" stayed whole. hoylu.com could not be fetched this run
(fetch permission unanswered), so no copy or claims change.
- styles.css: from 1180px the tab column is a fixed 294px (was ~245px),
  tab names drop a step to 17px with 14px side padding and a 10px gap, and
  the name keeps to one line (its one-line summary still wraps). Longest
  name 222px in 234px. The panel beside it is ~45px narrower (816 → 767px at
  1440); its illustration and copy were checked readable. Tabs are 102px
  tall each instead of 104-152px, so the list is tidier and shorter.
  961-1179px (where the column stays 220px) and tablets and phones are
  unchanged. styles.css ?v=v5-77. No HTML text or JS change.
- Checked: measured names on one line, no overflow, at 1180, 1280, 1440 and
  1920px (961 and 1024 unchanged, as intended). Screenshots inspected of the
  platform section at 1440x900 (tab 1), 1180x760 (tab 4), 1920x1080 (tab 1)
  and 1440x900 with reduced motion (tab 3); arrow keys still move between
  tabs. Phone platform at 390x844 inspected, panel heights identical to
  before. Scrolled the whole page forward and back at 1440x900 and 390x844
  (touch), with and without reduced motion: chapters 0-9 activate both
  ways, back at scrollY 0 with the hero active, no console errors, no
  horizontal overflow. check-content passes.
- Considered, not shipped: on phones in a real browser viewport (390x664,
  360x660) the hero's Chandos result sits just below the first screen; the
  fixes found (hiding "Follow a project", shrinking the drawing further)
  only brought its first line into view, so not clearly better.

## 2026-12-25 · Narrow desktops and landscape tablets keep the hero's proof and names in the first screen
Principle: what sits in the first screen gets most of the attention, so the
demo button, its proof and the customer names belong there together (Nielsen
Norman Group, "Scrolling and Attention": content above the fold gets the
majority of viewing time, https://www.nngroup.com/articles/scrolling-and-attention/),
and the page's earlier laptop and mid-height fixes (2026-12-25) already did
this for 1180px and wider. Problem shown: between 961 and 1179px wide (small
laptops, landscape iPads, a snapped half-screen window) the words column was
only 380-420px, so "Follow a project" dropped under the demo button, the
eyebrow took two lines and, measured at 1024x700 and 1100x760, the six
customer names ran past the bottom edge (672-799px and 651-778px).
hoylu.com could not be fetched this run (fetch permission unanswered), so no
copy or claims change.
- styles.css: at 961-1179px the journey grid splits evenly (1fr / 1fr), and
  a new --art-start property (default .38, here .47) moves the drawing, its
  labels and the stage rail right to match, so nothing overlaps the wider
  words. The rail's five stages share its width with two-line labels
  ("Client handover" was cut at the screen edge otherwise), and the drawing's
  labels drop a size and sit 6px higher so "One handover plan" no longer
  covers the handover board's title. styles.css ?v=v5-76. No HTML text or JS
  change.
- Now: words column 433px at 961, 464 at 1024, 500 at 1100; button and
  "Follow a project" on one line; names end at 691px (1024x700) and 735px
  (1024x768), inside the first screen. Unchanged: 1180px and wider (hero
  measured identical at 1180x760 and 1440x900), phones and tablets in portrait.
- Checked: screenshots inspected of the hero and every chapter at 1024x768,
  961x700 and 1100x760 (no text under the drawing, rail or labels; rail fully
  on screen), the 1024x768 hero with reduced motion, and chapter screens at
  1440x900 and 390x844 (unchanged). Scrolled the journey forward and back at
  1440x900, 390x844 (touch) and 1024x768, with and without reduced motion:
  chapters 0-9 activate both ways, back at scrollY 0 with the hero active, no
  console errors, no horizontal overflow. check-content passes.

## 2026-12-25 · A quiet demo ask halfway through the journey, right after Swinerton's result
Principle: on a long page, repeat the main ask between sections so a reader
can act where they are convinced, not only at the end (Unbounce, "Where's
the best place to put your CTA?": "Use multiple CTAs on a long page to chunk
it up into mini sections", as long as they "have the same core purpose",
https://unbounce.com/conversion-rate-optimization/landing-page-cta-placement/),
and place it after proof, once the reader has reached certainty (Smart
Insights, "Where is the 'best' place to put your CTA?",
https://www.smartinsights.com/conversion-optimisation/landing-page-optimisation/where-is-the-best-place-to-put-your-cta/;
SaaSHero, "A CTA placed immediately after ... testimonials uses the trust
peak", https://www.saashero.net/strategy/b2b-saas-landing-cta-practices/).
Problem shown: the nine journey chapters carried story links but no demo
ask until the end of chapter 9; from Swinerton's result in chapter 6 (the
look-ahead and variance moment most buyers recognise) a reader had three
more chapters to scroll, or the small header button, to act on it.
hoylu.com could not be fetched this run (fetch permission unanswered), so
no claims change; the link goes to the same hoylu.com/meet page as every
other demo ask.
- index.html: chapter 6 ("Rain stops the pour") ends with one text link,
  "Bring your look-ahead to a demo ↗ (opens in a new tab)", after the
  Swinerton quote. A text link, not a button: the button-weight ask stays at
  the end of the journey, and the wording follows the page's other
  contextual asks ("Bring your current plan to a demo").
- styles.css: .j-ask (44px tap target; on 375px phones it wraps as
  "Bring your look- / ahead to a demo ↗" with the arrow after the last
  word). styles.css ?v=v5-75. No JS change.
- Checked: screenshots inspected of chapter 6 at 1440x900, 390x844 and
  375x667 (link fully visible and opaque while chapter 6 is the active one,
  nothing clipped), and 390x844 with reduced motion. Scrolled the journey
  forward and back at 1440x900 and 390x844 (touch), with and without
  reduced motion: chapters 0-9 activate both ways, back at scrollY 0, no
  console errors, no horizontal overflow. check-content passes.

## 2026-12-25 · Mid-height desktop screens see all four "Built for" links in the first screen
Principle: the hero should let each visitor pick their role in the first
screen (the 2026-12-21 entry's sources: Exit Five, "Help each persona
self-select"; Aeroleads, "Help visitors self-select"). Problem shown: when
the six customer names moved up (2026-12-24), the "Built for" role links
were pushed down across the bottom edge of the first screen at desktop
heights between about 820 and 980px: measured at 1440x900 they ran from
872 to 952px, so the second row (Owners, Design teams) was below the fold
and the first row cut through. The same happens on 1680x1050 and 1920x1080
monitors once the browser's tabs and address bar leave ~920-980px. The
2026-12-25 laptop step only covers 820px and shorter. hoylu.com could not be
fetched this run (fetch permission unanswered), so no copy or claims change.
- styles.css: a desktop-only step (min-width 961px, height 821-980px) that
  tightens spacing only, no type size changes: hero top padding 40 to 24,
  and the gaps under the eyebrow, headline, lede, buttons, proof and names.
  styles.css ?v=v5-74. No HTML text or JS change.
- Now (role links, top-bottom): 814-894px at 1440x900, 1440x960, 1920x950
  and 1920x980; 813-893 at 1680x920. Untouched: 1920x1000 and taller
  (872-952, already in), 1440x820 and 1366x768 (785-865), phones.
  Still below the fold, as before: 1024-wide screens, where the buttons wrap.
- Checked: hero screenshots inspected at 1440x900 and 1920x950 (all four
  links and the names row read, nothing clipped) and the phone hero at
  390x844 (unchanged). Wheel-scrolled the journey forward and back at
  1440x900 and 390x844 (touch), with and without reduced motion: chapters
  0-9 activate both ways, back at scrollY 0, no console errors, no
  horizontal overflow. axe-core (WCAG 2.2 AA + best practice) reports no
  violations at 1440x900 or 390x844. check-content passes.

## 2026-12-25 · Each "Read the story" link says whose story it opens
Principle: a link's name should say where it goes, because screen-reader
users often move through a page by its list of links, out of context (WCAG
2.2, success criterion 2.4.4 Link purpose (in context) and 2.4.9 Link
purpose (link only); W3C technique C7, "Using CSS to hide a portion of the
link text", https://www.w3.org/WAI/WCAG22/Techniques/css/C7). Problem shown:
ten links on the page were all named "Read the story (opens in a new tab)"
while opening eight different customer stories (journey chapters 2, 3, 4, 6,
7 and 8, and the four team cards). In a links list they could not be told
apart; on a page whose proof is its named customers, that hid the names.
Cited from the W3C pages as standing guidance; hoylu.com could not be
fetched this run (fetch permission unanswered), so no copy or claims change.
- index.html: each "Read the story" link gains hidden text naming the
  customer, after the visible words so the visible label still starts the
  name (WCAG 2.5.3): "Read the story from AF Gruppen / AFRY / Chandos
  Construction / Swinerton / Walbridge / DAVIS Construction / Piquette &
  Howard Electric / Sweco (opens in a new tab)". Nothing changes on screen.
  No CSS or JS change, so no ?v= bump.
- Checked: in Chrome, every link on the page that shares a visible name now
  shares its destination too (the two AFRY and two DAVIS links each open the
  same story); Playwright's role query reads the ten new names. Screenshots
  inspected: chapter 2 at 1440x900 and the trade-partners card at 390x844
  look as before. Wheel-scrolled the journey forward and back at 1440x900,
  390x844 and 390x844 with reduced motion: chapters 0-9 all activate both
  ways, no console errors, no horizontal overflow. check-content passes.

## 2026-12-25 · Phones: "Why work slipped" names its bars, and the Insights card says "Example data"
Principle: in scrollytelling the picture has to show what the words claim
(TRAJECTORY.md principle 4, "Phones first"), and a made-up figure has to be
labelled where it appears, not only in the paragraph beside it (the page's
own rule: no invented statistics). Problem shown, at 390x844 (screenshot
zoomed 2x): chapter 8, "Daily planning becomes clear reporting", showed
"Why work slipped" over three bars with no names, and "78%" with no "PPC"
under it. Phones hide drawing words that land under 9.5px (script.js,
sizeWords, pass 6); the bar names were drawn at 8.5 and "PPC" at 6.5, while
the heading above them was 9, so only the heading survived. The chapter's
point, that the reasons work slipped (weather, from chapter 6) roll up into
the report, was missing from the picture. The 78% also carried no hint that
it was made up, on any screen. hoylu.com could not be fetched this run
(fetch permission unanswered), so this changes no copy or claims.
- scripts/hoyluv5-site.py, simplify_insights: the bar names (Weather,
  Materials, Crew) and "PPC" go up to the legend's size (9); the bars move
  right 8 units, keeping the same proportions, to make room for "Materials";
  the Insights header gains "Example data", right-aligned. The same card
  appears in the journey drawing and the platform section's "Understand
  performance" illustration, so both change. Re-ran the script.
- No CSS or JS change, so no ?v= bump.
- Checked (screenshots inspected): chapter 8 at 390x844, also with reduced
  motion: "Example data", "78% PPC" and the three bar names read; "Crew" is
  softened by the drawing's existing fade over the words. 1440x900 chapter 8
  settled: the labels sit clear of the bars and the card edge. The platform
  "Understand performance" panel at 1440x900 and 390x844 reads the same way.
  At 375x667 the drawing is framed smaller, so every word on that card stays
  hidden, as before (the paragraph still says "Figures shown are example
  data"). Wheel-scrolled the journey forward and back at 1440x900, 390x844
  (with and without reduced motion) and 375x667: chapters 0-9 all activate
  both ways, no console errors, no horizontal overflow. check-content passes.

## 2026-12-25 · Phones: "Level 2 ready" and "Weather logged" show in the drawing
Principle: in scrollytelling the picture must show what the words claim, and
on phones a detail that can't be read at 390x844 is cut or brought closer
(TRAJECTORY.md principle 4, "Phones first"). Problem shown: chapters 4-6
share one wide site frame on phones (pass 8, calmer camera), so in "Mark it
done" and "Rain stops the pour" the one change is a few pixels: at 390x844
the drawing showed the same small building three times, and nothing in it
said "Level 2 ready" or "weather". Desktop names each change with a label,
but phones hid every label (styles.css §10). hoylu.com could not be fetched
this run (fetch permission unanswered), so this is a picture fix with no new
copy or claims.
- script.js: a phoneLabel flag on the two scenes that share the wide frame
  (scenes 3 and 4, chapters 5 and 6). Their existing labels also show on
  phones; every other phone chapter stays label-free because its frame is
  already close on its subject. On phones the pill keeps clear of the right
  edge only (there is no chapter picker there) and stays above the fade over
  the words (72% of the room above them). ?v=v5-28.
- styles.css §10: on phones the label layer matches the drawing box under
  the rail, shows only those two pills, at 12px. Landscape phones (height
  500px or less) keep labels off, as before. ?v=v5-73.
- Pass 8's shared frame is unchanged: the camera still holds still across
  chapters 4-6; only the label changes.
- Checked (screenshots inspected): chapters 4-7 at 390x844, and chapters 5
  and 6 at 375x667, 360x740, 430x932, 820x1180 and 390x844 with reduced
  motion: "Level 2 ready" sits on the Level 2 band beside the tablet,
  "Weather logged" beside the foreman's phone, both readable and above the
  words; chapters 4 and 7 show no label. 844x390 landscape: labels stay
  hidden. 1440x900: chapters 1-9 look as before. Wheel-scrolled the journey
  forward and back at 1440x900, 390x844 (with and without reduced motion),
  375x667, 360x740, 430x932, 820x1180 and 844x390: every scene activates
  both ways, no console errors, no horizontal overflow. axe-core: no
  violations at 1440x900 and 390x844. check-content passes.

## 2026-12-25 · Walbridge's quote has a name, and says what it replaced
Principle: a testimonial is believed when it is traceable to a real person
and says something specific. "Make every quote traceable to a real person who
could be contacted... Full name, role, company" (pravinkumar.co, "Believable
testimonial section, B2B website 2026"); "Testimonials should include full
credibility markers to be effective: full name (first and last), professional
title" (genesysgrowth.com, "Designing testimonial sections"). Problem shown:
the Walbridge quote was the only one on the page credited to a bare job title
("Project director"), in both chapter 7 and the customers section. Source:
hoylu.com's "Walbridge sets Scout Motors up for successful production using
Hoylu" (walbridge-sets-scout-motors-up-for-successful-production-using-hoylu/)
attributes the line to Ashe, names him as "Scott Ashe, project director at
Walbridge", and continues the quote: "It just makes it so much easier,
because with sticky notes if there's something pushed, you weren't sure what
else it impacted."
- index.html, chapter 7 caption: "Scott Ashe, Project director, Walbridge ·
  Scout Motors campus" (the quote stays short there to keep the phone
  drawing's room).
- index.html, customers section: the Walbridge card names Scott Ashe and
  carries the full published quote, so it shows the sticky-note problem the
  linked tasks solve, the same switch the FAQ's "why switch?" answer covers.
  No CSS or JS change, so no ?v= bump.
- Checked (screenshots inspected): chapter 7 settled and the customers quotes
  at 1440x900 and 390x844: names read, the longer quote wraps cleanly beside
  Gilbane's on desktop and stacks on phones. Wheel-scrolled the journey
  forward and back at 1440x900 and 390x844, with and without reduced motion:
  chapters 0-9 all activate both ways, no console errors, no horizontal
  overflow. check-content passes.

## 2026-12-25 · Phones: the tender chapter names all three bidders
Principle: in scrollytelling the picture must show what the words claim, and
on phones each chapter is framed on its one subject, close enough to read
(TRAJECTORY.md pass 6). Problem shown: the schematic-design chapter says
"the owner can share the tender package with approved bidders", but at
390x844 the phone frame [22, 280, 330, 140] drew the 7.6-unit bidder titles
at about 9px, under the 9.5px floor (script.js, MIN_TEXT_PX), so they were
hidden: the picture read "Tender package" fanning out to three blank cards,
with the package's left edge touching the screen edge and Bidder C in the
fade above the words. Measured in the browser: the package and bidders span
drawing x 24-258, y 302-410. hoylu.com could not be fetched this run
(permission requests went unanswered), so this is a framing fix with no new
copy or claims.
- script.js, CHAPTERS[2] phone camera: [22, 280, 330, 140] becomes
  [12, 292, 258, 170], fitted to the package and its bidders with a margin,
  and tall enough that the cluster sits above the fade (the fade starts at
  72% of the drawing box). Bidder titles now land at about 11px at 390 wide
  and 12px at 430. Desktop frame and beat 2 (detailed design) unchanged.
  ?v=v5-27.
- Checked (screenshots inspected): chapter 2 at 390x844 (normal and reduced
  motion) and 430x932: "Tender package", "Bidder A", "Bidder B" and "Bidder
  C" all read, the package clears the left edge. 375x667 and 360x740 (short
  phones, where the words take most of the screen) still show the bidders as
  shapes, as before. 1440x900 unchanged. Wheel-scrolled the journey forward
  and back at 1440x900 and 390x844 (with and without reduced motion): every
  scene activates both ways, no console errors, no horizontal overflow.
  check-content passes. Also looked at 961-1180px desktop widths, where a
  label pill's box touches the text column's box by 1-11px but no glyphs
  overlap; left as is.

## 2026-12-25 · Phones: the handover drawing shows the three closed issues, not a small faded board
Principle: in scrollytelling the picture must show what the words claim, and
on phones it has to read in the room the text leaves it (the reason for
TRAJECTORY.md pass 6, which framed each phone chapter on its one subject).
Problem shown: today's Walbridge fact made the last chapter's card taller
(fact + demo ask + two links), so the phone camera's room above the pinned
card (script.js, roomFor) fell from the full 249px to 142px at 390x844, and
from 148px to 96px at 375x667 (measured with and without the fact). The
handover frame was still the wide desktop-style view of board and building,
so "Deliver what you planned" sat under a small, mostly faded board whose
issue titles were hidden as too small, right where the page asks for a
demo. hoylu.com could not be fetched this run (permission requests went
unanswered), so this is a layout fix with no new copy or claims.
- script.js, CHAPTERS[6] beat 2: the phone frame goes from the whole scene
  [0, 0, 720, 600] to the issue board's Done column [244, 98, 112, 186],
  with the three cards in the frame's top part, clear of the fade. Desktop
  frame unchanged. ?v=v5-26.
- styles.css: the handover chapter's "In Hoylu" line was already hidden on
  short phones (to make room for the ask); it is now hidden on every phone
  up to 960px tall, which gives the drawing 200px at 390x844. Portrait
  tablets and desktop keep it. ?v=v5-72.
- Checked (screenshots inspected): chapter 9 at 390x844 (normal and reduced
  motion), 430x932, 375x667 and 360x740, and at 1440x900. At 390x844 and
  430x932, "Fire alarm test", "Commissioning" and "Lift inspection" read on
  their green done stripes above the card, and the demo button stays on
  screen with the Walbridge fact. On 375x667 and 360x740 the room is still
  the 96-101px minimum, so the cards show as shapes (as before). Desktop
  looks as it did. Wheel-scrolled the journey forward and back at 1440x900
  and 390x844 (with and without reduced motion), 375x667 and 844x390: every
  chapter activates both ways, chapter 8's Insights frame comes back on the
  way up, no console errors, no horizontal overflow. check-content passes.

## 2026-12-25 · The tender label no longer hides "Bidder A"
Principle: in scrollytelling, the picture has to show what the words claim,
and a label must never cover the thing it names (the rule behind pass 4 of
TRAJECTORY.md: one label per chapter, naming the one thing that changed). Problem shown: in the schematic-design
chapter ("the owner can share the tender package with approved bidders"),
the desktop pill "Tender: one package, every bidder" was pinned 18 drawing
units above the package's corner, which put it squarely on the first
bidder card's header. At 1440x900 (settled, normal and reduced motion) the
picture read "Tender package → ?, Bidder B, Bidder C": the one-package-to-
every-bidder story lost its first bidder. No new claims; no hoylu.com fetch
needed for a layout fix.
- script.js, CHAPTERS[2] labels: the tender pill's offset goes from
  [40, -18] to [65, 119], so it sits as a caption centred under the package
  and its three bidders, in empty space, instead of on top of them. Phones
  and short landscape screens show no pills (unchanged). ?v=v5-25.
- Checked (screenshots inspected): chapter 2 settled at 1440x900 (normal and
  reduced motion), 1280x720 and 1920x1080: "Bidder A" reads, the pill sits
  below the cluster, clear of the board above, the base plane and the
  chapter picker, and isn't clamped back onto the cards. 844x390 and 390x844
  show no pill, as before. Wheel-scrolled the journey forward and back at
  1440x900 and 390x844, with and without reduced motion: every chapter
  activates both ways, no console errors, no horizontal overflow.
  check-content passes.

## 2026-12-25 · The handover chapter ends on a delivered result, right above the demo ask
Principle: put proof next to the ask. The journey's last chapter, "Deliver
what you planned.", is where the page makes its main in-story demo request,
but it was the only construction-to-handover chapter with no evidence: it
promised delivery and asked for a demo on the promise alone. B2B conversion
guidance is consistent that a concrete, attributable outcome placed beside
the CTA does more than one further up the page. Source: hoylu.com's
"Digital From the Beginning: Pull Planning the Walbridge Way"
(hoylu.com/digital-from-the-beginning-planning-the-walbridge-way/, Nov 2022,
LCI Congress 2022 recap): "Walbridge reviewed the use of Hoylu on the data
center project highlighting the following success metrics: $0 liquidated
damages accrued · 3 weeks ahead during slab placement · All major
construction milestones met." This is the first time that article is used
on the page (Walbridge's Scout Motors story is a different source).
- index.html, chapter 9: a fact line in the existing j-proof-note style (a
  fact, not a quote, like the field chapter's browsers note): "Walbridge's
  review of a data center project planned in Hoylu: all major construction
  milestones met, and $0 in liquidated damages." with "Read Walbridge's
  review" linking the article. Worded as Walbridge's review, as the page
  frames it, not as a claim that Hoylu caused the result; the article names
  no project, owner or location, so neither does the line. The "3 weeks
  ahead during slab placement" figure is left out: it is about the
  structure phase, not handover. No styles.css or script.js change (?v=
  unchanged).
- Checked: the chapter with the line in view at 1440x900, 1280x720, 390x844
  (normal and reduced motion), 375x667 and 844x390 (screenshots inspected):
  the line reads in full, sits between the "In Hoylu" line and the demo ask,
  and the demo button stays on screen with it at every size. Scrolled the
  journey forward and back at each size: chapter 9 still activates, no
  console errors, no horizontal overflow. check-content passes.

## 2026-12-25 · Scrolling no longer makes the browser lay the page out twice a frame
Principle: scrollytelling only persuades if it scrolls smoothly, and Google's
guidance on avoiding layout thrashing (web.dev, "Avoid large, complex layouts
and layout thrashing") is to never read layout right after writing styles in
the same frame. hoylu.com still could not be fetched this run (the permission
requests went unanswered), so this is a behaviour fix with no copy or claims
change. Problem shown: a Chrome trace of 60 scroll steps through the journey
found the header's "which section am I in" check (aria-current on the menu)
measuring the header and all five sections with getBoundingClientRect on
every scroll frame, in an animation frame that ran right after the journey
had written its card fades and chapter classes. That forced a second style
and layout pass mid-frame: about 85ms of forced style recalculation in the
trace (each one ~5ms on this machine, so ~20ms on a phone 4x slower, a whole
frame's budget) at exactly the chapter changes where the drawing animates.
- script.js: the check measures the sections' page positions once, and again
  only on resize or when the page's height changes (ResizeObserver on body:
  FAQ answers, platform tabs, late fonts). On scroll it works from scrollY
  alone, read in the scroll event (which fires before the journey's
  animation-frame writes), so it never reads styles the journey has just
  changed. The probe line, the sticky header's height and which link is
  marked are unchanged. ?v=v5-24.
- Measured (same trace, 390x844 and 1440x900, three runs): forced style and
  layout work inside scripts during scrolling fell from about 145ms to about
  65ms, and the check no longer appears in the JS profile (it was 135ms of
  getBoundingClientRect). Overall frame times under 4x CPU throttling were
  within run-to-run noise, so this removes wasted work rather than visibly
  changing smoothness on a fast machine; the remaining scroll cost is the
  drawing's own paint and style work.
- Checked: compared the new marking with the old algorithm at every 0.7-screen
  step down and back up the page (after opening every FAQ answer too), at
  1440x900 and 390x844, normal and reduced motion: 248 checks, 0 differences,
  all five links marked in turn, none in the hero and journey. Loading
  /hoyluv5/#faq-security marks FAQ; tapping Customers in the desktop menu and
  the phone menu marks Customers (screenshots inspected). No console errors,
  no horizontal overflow. check-content passes.

## 2026-12-25 · A shared link previews the page it opens
Principle: message match. When a champion pastes the V5 link into Teams,
Slack, LinkedIn or an email, the preview card is the first impression of the
page, and Open Graph's og:image is what those apps show (ogp.me); a preview
that promises one thing and opens another costs trust before the first
scroll. Problem shown: og.jpg was never updated after V5 was seeded. It still
showed the old "Visual Construction Collaboration" headline (title case,
against the page's sentence case), the old "connect your master schedule"
lede, and the busier drawing from before the trajectory passes (two cranes,
track loader, excavator, a hover label), none of which is on the page; the
meta description also still used the old "connects people, plans and
progress" line. hoylu.com could not be fetched this run (permission requests
went unanswered), so no new claims: the preview uses only what the hero
already shows.
- og.jpg: re-rendered from the live hero at 1200x630: eyebrow, "One visual
  plan for everyone who builds it.", Request a demo and the Chandos proof
  line (already linked to its hoylu.com story on the page), beside the hero
  drawing; type enlarged so it still reads at a 500px-wide preview; a
  "Website concept by Laur3n · not an official Hoylu page" note bottom right
  so the image can't pass as an official asset once it leaves the page.
- index.html: og:image now og.jpg?v=v5-2 (so apps that cached the old card
  fetch the new one), og:image:alt describes the new image, and the meta
  description uses the hero's lede. No visible content, styles.css or
  script.js change (?v= unchanged).
- scripts/hoyluv5-site.py: new --og mode renders og.jpg from the page (local
  server + Playwright), so the preview can be rebuilt whenever the hero
  changes. A normal run still leaves index.html byte-identical.
- Checked: og.jpg inspected at full size and scaled to 500px wide. Wheel-
  scrolled the whole page forward and back at 1440x900 and 390x844, normal
  and reduced motion: chapters 0-9 activate, back at scrollY 0 with the hero
  active, no console errors, no horizontal overflow; 390x844 reduced-motion
  hero screenshot unchanged. check-content passes.

## 2026-12-25 · Every FAQ answer has its own link
Principle: the FAQ answers the buying objections (master schedule, adoption,
pricing, security, integrations), and those answers travel: a champion
forwards the security answer to IT, a sales rep sends the pricing answer to
a prospect. An answer that can only be reached as "scroll to the FAQ and
open the seventh question" is lost in that hand-off; one that has its own
address opens straight to the right words. No outside page could be read
this run (the hoylu.com fetch went unanswered again), so this is a
behaviour change with no copy or claims change. Problem shown: the ten FAQ
questions had no ids, so no link could point at one, and visiting
/hoyluv5/#faq only showed ten closed questions.
- index.html: each question gets an id (#faq-master-schedule,
  #faq-why-switch, #faq-adoption, #faq-field, #faq-safety, #faq-pricing,
  #faq-security, #faq-integrations, #faq-lean, #faq-ppc). Wording unchanged;
  the FAQPage JSON-LD is rebuilt and identical.
- script.js: a link or address ending in one of those ids opens that answer
  (on load and on in-page hash changes) and marks it with a blue bar beside
  the question; opening a question puts its id in the address bar
  (history.replaceState: no extra history entry, no jump) so it can be
  copied and shared; closing it puts #faq back. ?v=v5-23.
- styles.css: the linked answer lands 24px below the header (as the team
  cards do) and its question carries the bar until another is toggled.
  ?v=v5-71.
- scripts/hoyluv5-site.py: the FAQ schema reader accepts details with an id.
- Checked: /hoyluv5/#faq-security loaded at 1440x900, 390x844 and 390x844
  with reduced motion: the answer is open, its question 23px (desktop) and
  39px (phone) below the header, screenshots inspected; opening pricing
  changed the address to #faq-pricing and closing it to #faq with no new
  history entries; an in-page link to #faq-field opened that answer. Wheel-
  scrolled the whole page forward and back at 1440x900 and 390x844, normal
  and reduced motion: chapters 0-9 activate, back at scrollY 0 with the hero
  active, no console errors, no horizontal overflow; chapter 4 (desktop) and
  9 (phone) screenshots unchanged. check-content passes.

## 2026-12-25 · Phones: who said each journey quote is as readable as the quote cards
Principle: a testimonial earns trust through its attribution (the person's
name, role and company, and a way to check it), so that line should not be
the smallest live text on the page; and type for the same job should be one
size (the quote cards and team cards already set attributions at 13px on
phones). Problem shown: a measured audit of every text size on the page at
390x844 found the journey's quote attributions ("Shawn Mongold, Senior
superintendent, DAVIS Construction") and their "Read the story" / "Supported
browsers" links at 12px, below the 13px used for the same kind of line in
Customers and Solutions; on desktop they are already 13px. hoylu.com and its
/meet/ and /success-stories/ pages could not be fetched this run (permission
requests went unanswered), so no copy or claims change.
- styles.css: on phones (960px and narrower, taller than 500px) the journey
  attributions and their source links go from 12px to 13px (line-height 1.45),
  the same as the quote and team cards. Desktop unchanged. ?v=v5-70.
  No index.html content or script.js change.
- Checked: screenshots of chapters 4, 5 and 8 at 390x844 (chapter 4 also
  with reduced motion) and chapter 4 at 1440x900; chapters 3 and 7 at
  360x740 and 320x568. Measured each chapter's last proof line at 320x568,
  360x740, 375x667, 390x844, 414x896 and 768x1024 against the old version:
  it moves down 2-3px, or 21px where chapter 7's attribution now wraps to a
  second line (375x667, 360x740); with the chapter scrolled into place the
  whole card, link included, still fits under the drawing at 360x740 and up
  (at 320x568 the words still scroll over the drawing as they did before).
  Wheel-scrolled the whole page forward and back at 1440x900 and 390x844,
  normal and reduced motion: chapters 0-9 activate, back at scrollY 0 with
  the hero active, no console errors, no horizontal overflow. axe-core: no
  violations at 1440 or 390. check-content passes.

## 2026-12-25 · Portrait tablets see all four platform tabs, not three and a half
Principle: tabs only work when every tab label can be seen; NN/g's tab
guidelines (nngroup.com/articles/tabs-used-right/) ask designers to show all
tabs at once rather than hiding some off the edge, and a sideways strip with
no scrollbar gives no sign there is more. Problem shown: between 701 and
960px wide (portrait iPads at 768, 810, 820 and 834px) the platform tabs ran
in one row 871px wide inside a 720-786px column, with the scrollbar hidden,
so the fourth capability read "Underst" and was cut off at the edge: the one
that holds automatic PPC and Project Insights. Phones (stacked panels) and
desktop (vertical tabs) were not affected. hoylu.com could not be fetched
this run (permission requests went unanswered), so no copy or claims change.
- styles.css: at 701-960px the four tabs sit in four equal columns and their
  labels wrap to two lines, so all four are visible with no sideways
  scrolling. The selected tab keeps its green underline. ?v=v5-69. No
  index.html content or script.js change.
- Checked: tab row measured at 701, 768, 820, 834, 900 and 960px: it fits its
  column at every width (was 871px wide in a 653-912px column); screenshots
  at 701x1024, 834x1024 and 820x1180, the last with "Understand performance"
  tapped (panel shows, underline moves); ArrowLeft still moves focus and
  selection to "Coordinate execution". Desktop platform screenshot at
  1440x900 and the stacked phone layout at 390x844 unchanged. Wheel-scrolled
  the whole page forward and back at 1440x900 and 390x844 (normal and
  reduced motion) and 820x1180: chapters 0-9 activate, back at scrollY 0 with
  the hero active, no console errors, no horizontal overflow.
  check-content passes.

## 2026-12-25 · The phone menu reads as a layer you can close
Principle: a disclosure menu should show its state and its way out; the
GOV.UK Design System's header and service navigation give the menu button a
chevron that flips with aria-expanded, and keep the button's name stable
("Menu") so screen readers hear the state, not a new label. Problem shown:
at 1040px and narrower, the open menu looked the same as the closed one apart
from the panel (the button still read "Menu" with no cue), the page below
stayed at full strength, and a tap "outside" landed on whatever sat under
it: in a 390x844 test the tap that closed the menu also hit a journey
figcaption. hoylu.com could not be fetched this run (permission requests
went unanswered), so no copy or claims change.
- styles.css: the Menu button gets a caret that points down when closed and
  up when open, plus a light blue fill while open; the page below the open
  panel dims (fades in, no motion under reduced motion; turned off in
  Windows contrast themes so the page isn't blanked). At 400px and below
  the button's padding is trimmed and under 341px the caret is dropped, so
  the header stays on one line at 320px. ?v=v5-68.
- script.js: a tap on the dimmed area closes the menu without reaching the
  page underneath. Escape, a chosen link and the button still close it as
  before. ?v=v5-22.
- Checked: screenshots of the open menu at 390x844 (normal and reduced
  motion) and 820x1180; tap on the dimmed page closes it (aria-expanded
  false) with the scroll position kept; a menu link still lands FAQ's
  heading under the header; Escape closes it. Header widths at 320, 360,
  601, 700 and 1040px: no overflow (320 overflowed by 17px on the first try,
  fixed by the padding trim). Scrolled the whole page forward and back at
  1440x900 and 390x844 (touch), normal and reduced motion: back at scrollY 0,
  no console errors, no horizontal overflow; desktop header unchanged
  (button hidden above 1040px). axe-core: no violations at 1440 or 390.
  check-content passes.

## 2026-12-25 · Customer results lead with Swinerton's 20-40%, not "Since 2020"
Principle: a results row persuades through specific, measured outcomes;
B2B proof works best as "hard numbers" with a link to the full story
(Inkbot Design's social-proof guidance, cited in the 2026-12-21 entry), and
the 2026-12-25 Sweco entry noted the row still had a card that was a fact
about tenure, not a result. Problem shown: the page's biggest published
figure, Swinerton's 20 to 40 percent schedule improvement, sat in a quote
below the result cards, while the third card's headline figure was
"Since 2020" (Walbridge's start date). hoylu.com could not be fetched this
run (the success-stories fetch went unanswered), so nothing new is claimed:
both pieces are moved, not rewritten, from what earlier runs read on
hoylu.com (Swinerton story, 2026-12-21; Walbridge story and its project
director's quote, already in chapter 7).
- index.html: the third result card is now "20–40%": schedule improvement on
  every one of six to eight hospital MEP retrofit projects planned in
  Hoylu, worded as Brian Brodsky's high-level estimate, "Swinerton ·
  healthcare division", with the Swinerton story link. The quote beside
  Gilbane's is now Walbridge's project director ("The predecessor/successor
  links have been very helpful."), and its context line keeps every
  Walbridge fact the card had (since 2020, enterprise-wide, Scout Motors,
  owner and trades, linked tasks), with the Walbridge story link. Walbridge
  stays in the hero names and the closing list.
- No styles.css or script.js change, so no ?v= bump.
- Checked: results and quotes screenshotted at 1440x900, 390x844 and
  390x844 reduced motion: all four figures on one line (47px tall at 1440,
  33px on the phone), quotes read in full, nothing clipped. Scrolled the
  whole page forward and back at 1440x900 and 390x844 (touch), normal and
  reduced motion: back at scrollY 0 with the hero active, no console errors,
  no horizontal overflow. check-content passes.
- Looked at, not changed: Lighthouse (mobile, local) flags a ~99ms forced
  reflow at script.js's first scrollHeight read, but the journey measures
  layout synchronously at start-up too, so moving one read would only move
  the cost; left alone.

## 2026-12-25 · The FAQ offers a next step when the question isn't listed
Principle: an FAQ should never be a dead end; NN/g's "FAQs Still Deliver
Great Value" (nngroup.com/articles/faqs-deliver-value/, read this run) warns
that visitors judge whether there is "an endless loop of unhelpful
documentation and no contact information" and asks for "a great place for
people to interact with you when they need help". Problem shown: with the
ten questions closed, the FAQ section had no way forward for a buyer whose
question wasn't there, only help-centre, stories, videos and blog links; on
desktop the left column sat empty under those links. hoylu.com could not be
fetched this run (the Walbridge story fetch was refused), so no new claims
are made.
- index.html: a small card after the questions, "Question not on the list?
  Ask it in a demo, about a project you're planning now.", with an outlined
  "Request a demo" button (hoylu.com/meet/, same destination as every demo
  ask; its screen-reader text adds "to ask your question"). Ghost style so
  the closing section's filled button stays the main ask.
- styles.css: desktop places it in the left column under the resource links,
  beside the questions; at 960px and below it follows the questions, before
  the resource links. ?v=v5-67. No script.js change, FAQ JSON-LD unchanged.
- Checked: screenshots at 1440x900 and 390x844 (and 390x844 reduced
  motion): card 375x166 at 1440, full width (342px) on the phone, button
  44px tall, nothing clipped. Wheel scroll through the whole page forward
  and back at 1440x900, 1024x768 and 390x844 (touch), normal and reduced
  motion: chapters 1-9 activate, back at scrollY 0, no console errors, no
  horizontal overflow. check-content passes. Print layout not re-checked.

## 2026-12-25 · Customer results add an owner-side figure: Sweco's 15 hours a week
Principle: a results section persuades each buyer most when it carries a
measured outcome from someone in their own role (similarity; Cialdini,
"Influence"), and B2B proof rows work best as specific figures rather than
facts about tenure. Problem shown: the Customers results row had three
cards, all from general contractors, and only one of them (Chandos, 2
months) is an outcome; owners and developers, one of the page's four named
audiences, had no result there. hoylu.com could not be fetched this run
(fetch permission prompts went unanswered), so the new card reuses only the
Sweco result the owners card already states and links to, as read on
hoylu.com on 2026-12-23 (hoylu.com/sweco-keeps-the-east-link-project-on-
track-with-hoylu/): Henrik Karlsson's estimate that it saves his team 15
hours of meeting time a week, checking construction on the East Link rail
project for the client, the Swedish Transport Administration.
- index.html: a fourth result card, "15 hours", worded as his estimate,
  with "Sweco · for the Swedish Transport Administration" and a "Read the
  Sweco story" link. The three existing cards are unchanged.
- styles.css: the results grid goes from three columns to two on desktop
  (one column at 960px and below, as before), so the four big figures each
  stay on one line ("20+ pull plans" would wrap in four columns).
  styles.css ?v=v5-66. No script.js change.
- Checked: the results screenshotted at 1440x900 and 390x844 (also 390x844
  with reduced motion): two rows of two, every figure on one line (47px tall
  at 1440, 42px at 1280, 33px on the phone), nothing clipped. Wheel scroll
  through the whole page forward and back at 1440x900 and 390x844 (touch),
  normal and reduced motion: chapters 0-9 all activate, back at scrollY 0
  with the hero active, no console errors, no horizontal overflow.
  check-content passes.
- Looked at, not changed: chapter 7's settled picture (flagged in the
  previous entry) now shows "Electrical · L2" in full at 1440x900 and
  390x844, so there is nothing to fix there. Lighthouse (mobile, local
  server) still flags the late meta charset, as on 2026-12-24; the live
  site's headers couldn't be checked from here, so it is left for a run
  that can show a real problem.

## 2026-12-25 · "Why switch?" speaks to sticky-note teams, not only Excel teams
Principle: an FAQ should name the objection in the words of the biggest
group of buyers; Hoylu's own paid landing pages lead with paper and sticky
notes, not spreadsheets ("Tired of falling behind schedule ... due to
paper-based pull planning?", "Digital planning replaces the big room
experience", a G2 review headed "Hoylu is a great replacement for sticky
notes"; go.hoylu.com/pull-planning-software and
go.hoylu.com/construction-planning-software, read this run). The page's
switching question only spoke to Excel users, so teams pull planning on a
wall had no answer of their own. hoylu.com's customer story pages could not
be fetched this run (robots.txt unreachable), so the new sentence reuses
only the EllisDon claim the customers section already states and links to
(hoylu.com/how-hoylu-digitized-construction-planning-for-ellisdon/).
- index.html: the FAQ question is now "We plan on sticky notes or in Excel
  today. Why switch?" (same place, the FAQ stays at ten questions). The
  answer opens with EllisDon moving its pull planning off sticky-note walls
  on the Royal Columbian Hospital redevelopment, one pull plan per floor in
  Hoylu, before the Veidekke Excel story, which is unchanged. Links: an
  "EllisDon's story" source link is added, and "Bring your spreadsheet to a
  demo" becomes "Bring your current plan to a demo" so it fits both groups.
- FAQ JSON-LD rebuilt with `python3 scripts/hoyluv5-site.py --faq-only`.
  No styles.css or script.js change, so no ?v= bump.
- Checked: the opened answer screenshotted at 1440x900 and 390x844 (reads
  in full, links wrap cleanly). Full-page scroll forward and back at both
  sizes, normal and reduced motion: no console errors, no horizontal
  overflow. axe-core (run before the change) reports no violations at
  either size. check-content passes.

## 2026-12-25 · The "Coordinate execution" picture shows both clashing trades by name
Principle: a product picture standing in for a screenshot has to be readable
on its own, because in the platform section it isn't animated or explained
step by step the way the journey is; if the point is "two trades collide",
a visitor needs to read both trades (known practice for product imagery on
B2B SaaS pages, not fetched this run). hoylu.com could not be fetched this
run (fetch permission prompts went unanswered), so this change adds no Hoylu
claims and no copy changes beyond the picture's own alt text. Problem shown:
in the platform section's 03 "Coordinate execution" illustration, the
plumbing card sat on top of the electrical card (it reused chapter 7's
"conflict" layout, 12px right and 10px down of electrical), so only
"E...l" of "Electrical · L2" showed, at 1440x900 and on the 390x844 phone
alike, and the coral clash links ran under both cards.
- scripts/hoyluv5-site.py: a V5-only card layout, SHOT_CLASH, for this one
  picture: plumbing keeps its own row and starts 12px after electrical, so
  their days still overlap and both cards keep the coral clash outline and
  links to drywall. cards() and deps() accept a layout dict as well as a V1
  layout name; V1's LAYOUTS (which the journey's chapter 7 uses) is not
  touched. Alt text now says electrical and plumbing are booked on Level 2
  in the same days, and the links to drywall show the clash.
- index.html regenerated: only the ui-coordinate drawing changed (three
  card/link coordinates and the aria-label). No styles.css or script.js
  change, so no ?v= bump.
- Checked: the illustration screenshotted before and after at 1440x900 (tab
  03 selected) and 390x844 (all four capabilities stacked): every task name
  now reads in full. Full-page wheel scroll forward and back at 1440x900 and
  390x844 (touch), normal and reduced motion: no console errors, no
  horizontal overflow, back at scrollY 0. Chapter 7 screenshotted at
  390x844: unchanged. check-content passes.
- Seen, not changed: chapter 7's settled picture in the journey also hides
  the electrical card under plumbing; there the overlap is the story's
  point ("where their commitments collide"), so it is left for a run that
  can weigh it against TRAJECTORY.md.

## 2026-12-25 · Laptop screens see the proof and the six customer names with the demo button
Principle: the first screen should carry the primary call to action and the
proof beside it; most laptop browsers are far shorter than 900px once the
tabs, address bar and taskbar take their share (a 1366x768 screen leaves a
page about 650px tall, 1536x864 at 125% about 730px), so a hero tuned at
1440x900 loses its proof there (first-screen / above-the-fold practice for
B2B SaaS heroes; known practice, not fetched this run). hoylu.com could not
be fetched this run either (fetch permission prompts went unanswered), so
this change adds no Hoylu claims and no copy changes. Problem shown, measured
with the draft bar: the hero's names row ended at 845px at 1366x768 and
848px at 1536x730, so it was cut in half at the bottom of the screen, and at
1366x657 the "130,000+ users" line (ending at 692px) was cut too. The
2026-12-24 entry put the names in the first screen at 1440x900 and 1920x1080
only.
- styles.css: two desktop-only steps (min-width 961px). At 820px tall or
  less the hero's top padding, eyebrow, headline (44 to 40px), lede (21 to
  18px), button and proof gaps tighten. At 760px or less a second step takes
  the headline to 36px and the lede to 17px. Phones, tablets in portrait and
  screens taller than 820px are untouched (1440x900 and 1920x950 measure the
  same as before). styles.css ?v=v5-65. No script.js change.
- Now (bottom of the names row): 762px at 1366x768 and 1440x820, 691px at
  1536x730 and 1280x720 (all in the first screen). At 1366x657 and 1280x600
  the user count is in (549px) and the first row of names shows; without the
  concept's 48px draft bar, which the real site wouldn't have, the names fit
  at 657px too.
- Checked: hero screenshots before and after at 1440x900, 1440x820,
  1366x768, 1536x730, 1366x657, 1280x720, 1280x600 and 1920x950, and the
  phone hero at 390x844. Full-page wheel scroll forward and back at
  1440x900, 1366x768, 1536x730 and 390x844 (touch), normal and reduced
  motion: no console errors, no horizontal overflow (scrollWidth equals the
  window width), back at scrollY 0. check-content passes.

## 2026-12-24 · The six named customers sit in the first screen, under the proof
Principle: social proof does the most work next to the primary call to action
and inside the first screen; a "who uses it" row below the fold is seen by
fewer visitors (B2B SaaS hero practice; known practice, not fetched this run).
hoylu.com could not be fetched this run (fetch permission prompts went
unanswered), so this change adds no Hoylu claims: it only reorders what the
hero already says. Problem shown: the hero's left column stacked the Chandos
result and user count, then "Built for" role chips, the planning-methods line,
and only then "Read how they plan with Hoylu" with the six named customers.
Measured, the names row started at 897px at 1440x900 and 912px at 1920x1080,
so it was below the fold at both, while the chips and methods (which repeat
the lede and the journey) were above it. The 2026-12-21 entry that put the
chips first was written when this row was six empty logo boxes; since
2026-12-22 it names real customers with links to their stories.
- index.html: the hero-logos block moves up to sit straight after the
  hero-trust proof, before the role chips and planning methods. No copy,
  links or labels change.
- styles.css: the names row gets the 22px gap the chips had (18px on
  phones), and the methods line, now last before the "Skip the project
  journey" link, drops its bottom margin, so the hero's total height and the
  skip link's position are unchanged (1042px at 1440x900 before and after).
  Comments updated. styles.css ?v=v5-64. No script.js change.
- Now: names row 723-850px at 1440x900 and 737-864px at 1920x1080 (in the
  first screen); chips start at 873 / 887px. At 1280x720 neither row was or
  is in the first screen.
- Checked: hero screenshots at 1440x900, 1280x720, 1920x1080, 390x844 (normal
  and reduced motion), 320x640, 844x390 and 768x1024, positions measured at
  each. Full-page wheel scroll forward and back at 1440x900 and 390x844
  (touch), normal and reduced motion: no console errors, no horizontal
  overflow (scrollWidth 1440 / 390), back at scrollY 0. axe-core (WCAG 2.2 AA
  + best practice, all FAQ answers open, each platform tab) reports no
  violations at either size. check-content passes.
- Also found, not shipped: Lighthouse flags the meta charset as too late
  (byte 2216, after the opening comment; the spec wants the first 1024
  bytes). Chrome still reads the page as UTF-8 over plain HTTP and file://,
  so there is no visible problem to fix yet.

## 2026-12-24 · Phones: the stage rail above the drawing holds still
Principle: in scrollytelling, the progress cue should be the steadiest thing
on screen; motion that doesn't carry meaning competes with the story, and
content that jumps sideways counts against Cumulative Layout Shift (Core Web
Vitals: CLS "good" is 0.1 or less; known practice, not fetched this run).
hoylu.com could not be fetched this run (permission prompts unanswered), so
this change adds no Hoylu claims. Problem shown: on phones the rail shows
five dots with only the current stage named, and each stage's width followed
its name, so every stage change re-centred the row: measured at 390x844 the
first dot moved 39 → 85 → 67 → 71 → 77px and the row's width 310 → 218 →
254 → 246 → 235px. Chrome's layout-shift log named the rail's list as a
source while scrolling.
- styles.css (max-width 960px, portrait and landscape phones): each stage is
  one equal column (min(17vw, 88px)) and its name is centred under its dot,
  spilling evenly past the column (flex centring), so only the lit dot and
  the name change. Desktop is untouched. styles.css ?v=v5-63.
- Also tried, not shipped: caching the header scroll spy's section edges
  instead of calling getBoundingClientRect each frame. A trace showed it
  only moved the chapter-change style recalculation to another point in the
  frame (total style time 425 → 402ms over 40 wheel steps, long tasks at 4x
  CPU throttle unchanged), so it wasn't clearly better.
- Checked: dot centres identical across all six rail states at 390x844,
  320x640, 844x390 and 768x1024; every stage name inside the screen (390:
  33-374px; 320: 22-315px); rail crops screenshotted in every state at 390,
  320 and 844x390. Full-page wheel scroll forward and back at 1440x900 and
  390x844 (touch), normal and reduced motion: no console errors, no
  horizontal overflow (scrollWidth 1440 / 390), back at scrollY 0. Phone
  CLS over that scroll 0.109 → 0.064 (reduced motion 0.098 → 0.060);
  desktop 0 before and after. Phone hero, schematic design and construction
  chapters and the 1440 hero screenshotted. check-content passes.

## 2026-12-24 · The header reaches the integrations section, and "Resources" says FAQ
Principle: a navigation label should name what it leads to, and the
questions buyers check first (here "does it work with our P6 schedule?")
should be one click from the header (B2B SaaS navigation and information
scent; known practice, not fetched this run; hoylu.com could not be fetched
this run either, so this change adds no Hoylu claims). Problem shown: the
"Keep your master schedule. Plan the work around it." section (P6,
Microsoft Project, CSV, Power BI, Teams, Webex) had no header link, so the
page's main objection answer couldn't be reached from the menu, and the
header's "Resources" led to the FAQ while the footer's "Resources" list held
the real resources (stories, videos, blog, help centre); the 2026-12-22
"where am I" entry already noted that "Resources" didn't say it meant the
FAQ.
- index.html: header nav adds "Integrations" (#integrations) after
  Solutions, in page order, and renames "Resources" to "FAQ". The scroll
  spy picks the new link up without code changes (its comment updated).
  Adding a seventh link only fits because "FAQ" is shorter: measured at
  1041px (narrowest full nav) the logo-to-nav gap is 35px and at 1181-1440px
  30-33px, with every link still 44px tall; before the rename the new link
  squeezed "Log in" to 45px wide. styles.css ?v=v5-62 (comment only),
  script.js ?v=v5-21 (comment only).
- Checked: header screenshots at 1041, 1100, 1180, 1181, 1280 and 1440, and
  the phone menu at 390x844 (seven 44px rows, nothing clipped). Clicking
  Integrations and FAQ at 1440x900 and 1280x720 lands each section top at
  68px under the 69px header with that link marked; at 390 the menu closes
  and both land at 84px with the link marked. Full-page wheel scroll
  forward and back at 1440x900 and 390x844 (touch), normal and reduced
  motion: no console errors, no horizontal overflow (scrollWidth 1440 /
  390), back at scrollY 0. axe-core (WCAG 2.2 AA + best practice) reports
  no violations at either size. check-content passes.

## 2026-12-24 · The PPC answer says why teams trust the numbers, with Skanska's voice
Principle: an FAQ answer should carry proof and a next step, and the doubt a
lean buyer brings to a PPC tool is whether the score is fair, not what PPC
stands for (B2B objection handling; known practice, not fetched this run).
Problem shown: "How does Hoylu measure planning reliability?" was the only
FAQ answer left with no source link, no customer voice and no demo link; it
defined PPC and stopped. Sources, read this run:
https://www.hoylu.com/4-reasons-why-objective-performance-data-has-more-impact-on-your-team/
(Hoylu automatically calculates PPC, variance reasons and planned versus
actual crew size; Roar Fosse, chief advisor, operational excellence at
Skanska: "People seem to trust that this tool just counts for us." followed
directly by "It's not like a meeting facilitator who kind of feels if
somebody's doing a good or bad job.") and
https://www.hoylu.com/hoylu-for-general-contractors/ ("automatically
calculated KPIs like PPC and variance reasons"). Project Insights' own help
article wasn't read, so no chart or export features are named.
- index.html: the answer adds planned versus actual crew size, "so nobody
  tallies the numbers by hand", and the Fosse quote, then "Skanska on
  objective planning data" (the blog post), the existing journey link and
  "See your own PPC in a demo" (hoylu.com/meet/) in span.faq-more. FAQPage
  JSON-LD rebuilt with --faq-only. No styles.css or script.js change, so no
  ?v= bump.
- Checked: 1440x900 and 390x844 (390 with touch), normal and reduced
  motion: wheel scroll through the whole page and back to the top (scrollY
  0), no console errors, no horizontal overflow (scrollWidth 1440 / 390);
  the answer opened and screenshotted at both sizes (nothing clipped; on
  touch the three links are 44px tall on their own rows; on desktop they
  wrap inline between words like the other FAQ links). check-content passes.

## 2026-12-24 · The methods FAQ answers "is Hoylu built for lean construction?"
Principle: buyers recognise a tool by the name of the practice they already
run, and an FAQ should answer in the buyer's words (B2B objection handling;
known practice, not fetched this run). Problem shown: the page listed pull
planning, look-ahead, weekly work plans, takt and PPC, but the word "lean"
appeared only once, inside a quote, and the methods answer had no source
link and no next step. hoylu.com's own pages lead with lean. Sources, read
this run: https://www.hoylu.com/hoylu-for-general-contractors/ ("Hoylu for
construction was built with the principles of Lean construction deeply
engrained in our product vision and roadmap"; "Lean construction methods
like pull planning, lookahead planning, weekly work planning, takt
planning"; its FAQ "Is Hoylu the best digital tool for Lean construction?")
and https://www.hoylu.com/hoylu-for-construction/ ("general construction
planning, Lean, Pull Planning, Flowcharts, Kanban"). "Last Planner System"
is not named on those pages, so the answer doesn't name it; the page's
"best digital tool" claim isn't repeated either.
- index.html: "What planning methods does Hoylu support?" becomes "Is Hoylu
  built for lean construction planning?", opening "Yes. Hoylu says it was
  built with the principles of lean construction in its product vision",
  keeping the methods list, and ending with "Hoylu on lean construction"
  (the GC page) and "Bring your lean routine to a demo" (hoylu.com/meet/)
  in span.faq-more. FAQPage JSON-LD rebuilt with --faq-only. No styles.css
  or script.js change, so no ?v= bump.
- Checked: 1440x900 and 390x844 (390 with touch), normal and reduced
  motion: wheel scroll through the whole page and back to the top (scrollY
  0), no console errors, no horizontal overflow (scrollWidth 1440 / 390);
  the answer opened and screenshotted at both sizes (nothing clipped; on
  touch both links are 44px tall on their own rows; on desktop the first
  link wraps between words like the other inline FAQ links).
  check-content passes.

## 2026-12-24 · FAQ answers "can we plan safety alongside the work?"
Principle: a general contractor's superintendents and safety leads weigh any
planning tool against safety, and an FAQ should answer the questions buyers
bring that the page doesn't (objection handling near the decision; known
B2B practice, not fetched this run). Problem shown: the word "safety" did not
appear anywhere on the page, although hoylu.com titles a customer story "How
DAVIS Construction uses Hoylu to enhance scheduling, safety, and
collaboration". Source, read this run:
https://www.hoylu.com/james-g-davis-davis-construction-corporation/ (its
"Hoylu value" list: "Reduced risk through a new risk lookahead system";
Shawn Mongold, senior superintendent, on the project risk lookahead board
for high-hazard activities three, six and nine weeks out, tied to
coordination meetings and that week's safety inspections, with a screenshot
uploaded for the safety department). The quote's two halves were checked to
run on with no words between. Searches for handover or pre-design proof
(hoylu.com stories, /projects/) found nothing usable, so those chapters
stay without a quote.
- index.html: new FAQ "Can we plan safety alongside the work?" after the
  tablet question, quoting Mongold, ending with "Hoylu doesn't replace your
  safety program" so it isn't sold as a safety system, then "DAVIS
  Construction's story" and "Ask about safety planning in a demo"
  (hoylu.com/meet/) links in span.faq-more. FAQPage JSON-LD rebuilt with
  --faq-only. No styles.css or script.js change, so no ?v= bump.
- Checked: 1440x900 and 390x844 (390 with touch), normal and reduced motion:
  wheel scroll through the whole page and back to the top (scrollY 0), no
  console errors, no horizontal overflow (scrollWidth 1440 / 390); the new
  answer opened and screenshotted at both sizes (nothing clipped; on touch
  both links are 44px tall on their own rows). check-content passes. A first
  link label, "Plan your high-risk work in a demo", broke at its hyphen on
  desktop, so it was shortened.

## 2026-12-24 · FAQ source and demo links are easy to tap on phones
Principle: the links that end each FAQ answer are where a sceptical buyer
checks a claim ("W. M. Jordan's story", "Enterprise security FAQ") or takes
the next step ("Bring your spreadsheet to a demo"), so they need a full-size
touch target (WCAG 2.2 2.5.5 target size, 44 by 44 CSS px; Apple HIG 44pt
minimum; known references, not fetched this run). Problem shown: measured
with touch emulation at 390x844, all 14 links in the eight linked answers
were 19px tall, and a tap 10px above or below missed every one; the Dec 21
fix covered the journey and team proof links but not these. Up to four ran
together on one or two lines split only by " · ". No new Hoylu facts:
hoylu.com fetches (/success-stories/, /getting-started/) were not answered
while unattended, so this run changed layout only; same links, same words.
- index.html: each linked answer's trailing links are wrapped in
  span.faq-more, and the " · " separators in span.faq-sep (aria-hidden).
  FAQPage JSON-LD rebuilt with --faq-only: unchanged.
- styles.css (pointer: coarse only): the links sit on their own wrapping row
  under the answer, each 44px tall with 20px between neighbours; the dots
  are hidden. Mouse and trackpad layouts are unchanged. ?v=v5-61. No
  script.js change.
- Checked: touch emulation at 390x844, every FAQ link is 44px tall, a tap
  10px above and below lands on it, no two links' boxes overlap; opened
  answers screenshotted at 390 (links on their own rows, nothing clipped)
  and 1440 (inline as before). 1440x900 and 390x844, normal and reduced
  motion (and 390 with touch): wheel scroll through the page and back to
  the top (scrollY 0), no console errors, no horizontal overflow. axe: 0
  violations at both sizes. check-content passes.
- Seen, not fixed: the footer's "Show review notes" checkbox is 13x13px on
  phones; it's a reviewer control, not a buyer path.

## 2026-12-24 · "Get more from your demo" ends with a demo button
Principle: every reading block should end with the next step, so a reader
who has just resolved their last hesitation can act where they are instead
of scrolling back (the same pattern this page already follows on the team
cards and the pricing, integration and Excel FAQ answers; the long-standing
CRO practice of placing the call to action after the content that answers
the objection; known references, not fetched this run). Problem shown: the
closing section's demo-prep list (bring a live project, your schedule, who
plans with you) came after the closing demo button and ended with no action,
then the footer. At 390x844 the closing button is about 780px above the end
of the list, fully off screen by the time the list is read. No new Hoylu
facts: hoylu.com fetches (/meet/, /success-stories/) were not answered while
unattended, so this run changed only layout and wording already on the page.
- Now: under the third prep item, a centred ghost "Request a demo" button
  (hoylu.com/meet/, new tab; screen readers hear "Request a demo with your
  project (opens in a new tab)"). Ghost style, like the team-card demo
  buttons, so it doesn't compete with the solid closing button above it.
- styles.css: .demo-prep .prep-cta (24px above, centred) and its button at
  13px / .12em, the team-card button size. ?v=v5-60. No script.js change.
- Checked: 1440x900 and 390x844, normal and reduced motion: wheel scroll
  through the whole page (chapters 0-9 all activate) and back to the top
  (hero active, scrollY 0), no console errors, no horizontal overflow; the
  demo-prep block screenshotted at both sizes (button centred under the
  three columns at 1440, under the stacked list at 390, nothing clipped).
  check-content passes.

## 2026-12-24 · The trade-adoption answer says the trades do less work, not more
Principle: the hidden objection behind "will our trade partners actually
use it?" is "will it be extra work for them?", and a peer's own number
answers that better than a promise. Source: hoylu.com's customer story "W. M.
Jordan Company drives successful corporate Lean practices with Hoylu"
(https://www.hoylu.com/w-m-jordan-drives-successful-lean-practices/, read
this run): Erik Mills, senior project manager: "For the trade partners, it's
cut their workload immensely by 80 percent", because they no longer re-enter
new data each week and refine the existing plan instead; Josh Nelms (Lean
coach) says two trade contractors now use Hoylu exclusively. The page used
only the second fact. The story states no baseline for the 80 percent, so
the page gives it as Mills's own words, not as a measured result.
- Now (FAQ "Will our superintendents and trade partners actually use it?"
  and its FAQPage JSON-LD, rebuilt with --faq-only): "At W. M. Jordan, two
  trade contractors now use Hoylu exclusively, and the trades no longer
  re-enter their plan every week; they refine the one already there. Senior
  project manager Erik Mills: “For the trade partners, it's cut their
  workload immensely by 80 percent…”" (the quote is cut mid-sentence, hence
  the ellipsis). The existing "W. M. Jordan's story" link stays the source.
- index.html only; no styles.css or script.js change, no ?v= bump.
- Checked: 1440x900 and 390x844, normal and reduced motion: wheel scroll
  through the page (chapters 0-9 activate) and back to the top (hero
  active), no console errors, no horizontal overflow; the opened answer
  screenshotted at both sizes, reads fully, nothing clipped. check-content
  passes.
- Also looked at this run: no hoylu.com story covers handover, closeout or
  commissioning (searched; general-contractor, AF Gruppen, Skanska and W. M.
  Jordan pages read), so the handover chapter stays without a quote.

## 2026-12-24 · Screen readers hear the hero's planning methods as a named list
Principle: a label has to reach the reader to do its job. ARIA does not
allow a name on a plain paragraph, so browsers drop it (WAI-ARIA 1.2,
"paragraph" role: naming prohibited; known reference, not fetched this run).
Problem shown: the hero's methods line was `<p aria-label="Planning
methods">` with its dots hidden from assistive tech. In Chrome's
accessibility tree it came out as one unnamed paragraph, "Pull planning
Look-ahead Weekly work plans Takt Project Insights", a run-on phrase with
no "Planning methods" label. axe does not flag this, so earlier checks
passed. No new Hoylu facts: hoylu.com fetches (home, /pricing/, /meet/)
again went unanswered while unattended, so this run fixed something that
needed no new claims.
- Now: a list, `<ul role="list" aria-label="Planning methods">` with five
  items. The accessibility tree reads: list "Planning methods", then
  listitem Pull planning, Look-ahead, Weekly work plans, Takt, Project
  Insights. role="list" keeps the list for Safari/VoiceOver, which drops it
  when list-style is none.
- Looks the same: items are inline and CSS draws the dots (not read out,
  `content: " ·" / ""`). Screenshots before and after at 1440, 390 and 320
  match, except that a method name no longer splits across lines: at 320px
  "Weekly / work plans" used to break mid-name, and now the whole name moves
  to the next line (the line grows from two rows to three, +22px, below the
  demo button).
- styles.css only (.hero-methods list reset, li inline/nowrap, ::after
  dots); ?v=v5-59. No script.js change.
- Checked: 1440x900 and 390x844, normal and reduced motion: wheel scroll
  through the whole page (chapters 0-9 all activate) and back to the top,
  no console errors, no horizontal overflow, axe reports no violations; hero
  screenshotted at both sizes in both modes. check-content passes.
- Also looked at this run, no change needed: no horizontal overflow at
  360, 412, 768, 1024, 1280, 1366, 1920 or 2560 wide; no layout shift
  on load (CLS 0 at 1440 and 390 on a throttled connection, LCP is the
  headline).

## 2026-12-24 · The closing demo ask names the customers already planning with Hoylu
Principle: social proof works hardest at the moment of decision, so the last
call to action should carry it too (the long-standing CRO practice of
placing trust signals next to the CTA, e.g. Baymard / CXL guidance on
"proof near the ask"; known references, not fetched this run). On this page
every demo ask from the hero to the integrations has proof beside it, but
the closing one, the page's final decision point, had none: headline, lede,
buttons, then demo prep. No new Hoylu facts: hoylu.com fetches (/meet/ and
the homepage) went unanswered while unattended, so the line only repeats the
six customers the hero already names, each linked there to its published
story on hoylu.com.
- Now: under "Request a demo" / "Compare plans and pricing": "Contractors
  and designers already planning with Hoylu include Chandos Construction,
  EllisDon, Walbridge, Swinerton, DAVIS Construction and AFRY." with "See
  their results ↑", an in-page link to the customers section (lands with
  the "Customers" heading under the header). Placed after the buttons, so
  the demo button stays above the fold (1440x900: button bottom 804px;
  390x844: 779px, both unchanged).
- styles.css: .close-proof (muted 15px, 58ch) and its link (blue-soft,
  underlined, 6px padding so the tap target is 35px tall on phones).
  ?v=v5-58. No script.js change.
- Checked: 1440x900 and 390x844, normal and reduced motion: wheel scroll to
  the bottom and back to the top, no console errors, no horizontal
  overflow; closing section screenshotted at both sizes (the line wraps to
  three lines at 1440 and four at 390, link kept whole), the link clicked
  and the landing screenshotted. check-content passes.
- Looked at and left alone: at 320-390px the hero's customer tiles fade as
  they pass under the pinned drawing; at 390 they are gone before reaching
  it, at 320 a faded edge overlaps briefly. Not clearly a problem.

## 2026-12-24 · The platform section offers Hoylu's 5-minute demo video
Principle: B2B buyers who aren't ready to talk to sales still want to see the
real product, and a low-commitment step beside the demo button keeps them
moving instead of leaving. The platform section is where that doubt is
sharpest: its four pictures are labelled illustrations, and it was the only
major section with no next step. hoylu.com already publishes the step: its
"Hoylu for Construction" page pairs "Request 1:1 Demo" with "Watch 5-minute
demo" (https://www.hoylu.com/videos/?wchannelid=v6x0n6nzic&wmediaid=wpt8b5avso),
read this run at https://www.hoylu.com/pull-planning/ (canonical
https://www.hoylu.com/hoylu-for-construction/).
- Now: a closing row under the platform tabs: "Want to see the real product
  first? The pictures above are illustrations. Watch Hoylu's 5-minute demo,
  then walk through your own project live." with "Request a demo" (primary)
  and "Watch the 5-minute demo" (secondary, hoylu.com's video link).
  Reuses the existing .proof-cta style, so no styles.css or script.js change
  and no ?v= bump.
- Checked: 1440x900, 390x844 and 390x844 with reduced motion: wheel scroll
  through the whole page and back to the top, no console errors, no
  horizontal overflow; the new row screenshotted at 1440 (button and link
  sit side by side under the text) and 390 (stacked, readable, full tap
  targets). check-content passes.

## 2026-12-24 · FAQ answers "we plan in Excel today, why switch?"
Principle: the strongest competitor in most B2B deals is the status quo, and
for short-interval and look-ahead planning that is usually a spreadsheet.
Naming that objection in the buyer's own words, then answering with a peer
who made the move, does more than a feature list. The FAQ already answered
the other status-quo question (the P6 / Microsoft Project master schedule)
but not this one. Source: hoylu.com's customer story "Veidekke Sweden takes
on Stockholm's largest environmental project with Hoylu"
(https://www.hoylu.com/veidekke-sweden-takes-on-stockholms-largest-environmental-project-with-hoylu/,
read this run): Veidekke's short-interval planning "is typically conducted
in Excel", the Sickla project's size made normal methods "unworkable", Hoylu
calculates PPC and variance reasons automatically and many people plan at
once; quote from Niklas Nyström, groundwork construction manager. CSV import
is on hoylu.com's integrations page (already cited in the FAQ). The last
run had noted this story for a later run.
- Now: a second FAQ question, "We plan in Excel today. Why switch?", right
  after the master-schedule answer. It links to Veidekke's story and ends
  with a demo ask ("Bring your spreadsheet to a demo", hoylu.com/meet/). No
  numbers: the story publishes none.
- FAQPage JSON-LD rebuilt with `python3 scripts/hoyluv5-site.py --faq-only`.
  No styles.css or script.js change, so no ?v= bump.
- Checked: 1440x900, 390x844 and 390x844 with reduced motion: wheel scroll
  forward (chapters 0-9 activate) and back to the top, the new answer opened
  and screenshotted (reads fully, links wrap cleanly), no console errors, no
  horizontal overflow. check-content passes.

## 2026-12-24 · The hero's user count adds "25% of the ENR Top 100"
Principle: in B2B, authority proof that a buyer's peers already use the
product lowers perceived risk most when it sits beside the first call to
action; for North American general contractors, the ENR Top 100 is the
peer list they measure themselves against. A bare user count says "popular";
"a quarter of the ENR Top 100" says "contractors like you". Source:
hoylu.com's own press release "Hoylu aligns its platform around a new
vision" (October 20, 2026), first body paragraph: "More than 130,000 users
rely on Hoylu to plan complex projects ... including 25 percent of the ENR
Top 100" (https://www.hoylu.com/hoylu-aligns-its-platform-around-a-new-vision-for-connected-construction-planning-and-collaboration/,
read this run). hoylu.com's homepage (also read) still leads with "Hear from
our 130,000+ users" and doesn't mention ENR.
- Now: "130,000+ users plan with Hoylu, including 25% of the ENR Top 100"
  (was "..., from general contractors to trade partners", which the "Built
  for" row right below already says). The line links to that press release,
  which states both figures, instead of the About page. "ENR" carries an
  abbr title (Engineering News-Record); "ENR Top 100" and the arrow don't
  split across lines.
- styles.css: .hero-scale abbr has no dotted underline. ?v=v5-57. No
  script.js change.
- Checked: 1440x900 and 390x844, normal and reduced motion: the line wraps
  as "...including 25% of the / ENR Top 100 ↗" on both, wheel scroll forward
  (chapters 0-9 activate) and back (9-0) to the top, no console errors, no
  horizontal overflow. axe-core (WCAG 2.2 AA + best practice) reports no
  violations at either size. check-content passes.
- Noted for a later run: the same release says Hoylu sits alongside
  Procore; the Veidekke Sweden story (Excel short-interval planning, "It's
  a better-used Excel") could answer a "we plan in Excel" objection.

## 2026-12-24 · Printing or saving as PDF gives a readable handout
Principle: B2B purchases are made by a buying group, and the person who finds
the page usually has to pass it on to colleagues who never visit it; a page
that prints or saves to PDF cleanly is how it travels. References: Gartner's
B2B buying journey research (buying groups, "buyer enablement") and the
long-standing print-stylesheet practice (MDN "Printing", @media print; known
references, not fetched this run: hoylu.com/meet and /pricing fetches were
refused while unattended, so no Hoylu facts were researched and no words or
claims changed).
Problem shown: Chrome's print to PDF (A4) gave 17 pages: "Skip to content"
printed at the foot of every page, the headline's second line was missing
(gradient-clipped text has no background in print), the logo's white
letters vanished, most chapters took a page each and were clipped at the
left edge (the phone card layout applied at paper width), headings and
quotes printed in near-white, three of the four platform panels and all
eight FAQ answers were left out, and the review checkbox printed.
- Now (styles.css, last block, @media print only; screens are unchanged):
  dark text on white with links and second heading lines in brand blue; the
  logo on a navy plate; one column of chapters with no scroll tracks, pinned
  cards or drawings; every platform panel (placeholder screenshots left out);
  each "Request a demo" prints with its address (hoylu.com/meet/) written
  out; the concept footnote prints, so a handout can't pass for an official
  Hoylu page; draft bar, menus, chapter dots, review switch and Back button
  hidden; cards, quotes and answers kept whole across page breaks.
- script.js: on beforeprint, closed FAQ answers open for the print and close
  again on afterprint.
- styles.css ?v=v5-56, script.js ?v=v5-20.
- Checked: Chrome print to PDF (A4) now 14 pages, every page rendered and
  inspected: whole headline, logo readable, no clipped text, FAQ answers and
  all four platform panels present, no "Skip to content" or review switch,
  concept note and "Not an official Hoylu property" present. Screen at
  1440x900, 390x844 and 390x844 with reduced motion: wheel scroll forward
  (chapters 0-9 all activate) and back (all again) to the top, hero and
  platform screenshots unchanged, FAQ answers still closed after printing,
  no console errors, no horizontal overflow. check-content passes.

## 2026-12-24 · Windows contrast themes keep the logo and the "you are here" markers
Principle: a page must still make sense when the viewer's operating system
replaces its colours. Windows contrast themes (CSS forced-colors mode) repaint
text, borders and backgrounds in a handful of system colours and drop box
shadows and gradients; WCAG 2.2 SC 1.4.1 (Use of Color) and 1.4.11 (Non-text
Contrast) ask that state is not carried by colour alone. References: MDN
"forced-colors" and "forced-color-adjust", WCAG 2.2 understanding docs for
1.4.1 and 1.4.11 (known references; no page could be fetched this run:
hoylu.com and other fetches were refused while unattended, so no Hoylu facts
were researched and no words or claims changed).
Problem shown: rendered in Chrome with forced colours (light and dark
themes), the HOYLU letters of the header logo vanished on the light theme
(they are white inside an image), and every "where am I" marker became
invisible or ambiguous: the chapter picker's current and already-read
chapters, the lifecycle rail's current phase, the selected platform tab and
the header link for the section on screen all looked identical to their
neighbours.
- Now (styles.css, last block, @media (forced-colors: active) only; normal
  viewing is unchanged): the logo sits on a small brand-navy plate; the
  current chapter dot and phase dot fill with the theme's Highlight colour,
  read chapters fill with the text colour, and the current phase is
  underlined; the selected platform tab is filled with Highlight; the header
  link for the section on screen is underlined.
- styles.css ?v=v5-55. No script.js change.
- Checked: Chrome with forced colours at 1440x900 (light and dark themes),
  390x844 and 844x390: hero, the "rain stops the pour" chapter and the
  platform (second tab selected on desktop) screenshotted and inspected: the
  logo reads, the current chapter/phase/tab/header link are distinct. Normal
  mode at 1440x900, 390x844 and 390x844 with reduced motion: wheel scroll
  through the whole page forward (chapters 0-9 all activate) and back to the
  top, hero screenshot unchanged, no console errors, no horizontal overflow.
  axe-core 4 (run before the change, at 1440x900 and 390x844) reported no
  violations. check-content passes.

## 2026-12-24 · "Will they actually use it?" says how long it takes to learn
Principle: answer the buyer's biggest objection with a specific, attributed
fact. In construction software the doubt behind a demo request is rarely
"does it work?" but "will superintendents and trades take it up, and how
much training does that cost?" The FAQ answered who adopts it (EllisDon, W. M.
Jordan) but never how long it takes to learn.
Source, read this run: hoylu.com, "Sweco keeps the East Link project on
track with Hoylu" (hoylu.com/sweco-keeps-the-east-link-project-on-track-with-hoylu/),
where Henrik Karlsson says "We haven't spent a lot of time training people.
After thirty minutes, one hour, everybody can do it." Also read, not used:
the Veidekke Sickla story (no published result) and Hoylu for Construction.
Searched for a published handover or pre-design customer story to give
chapters 1 and 9 proof; hoylu.com has none, so those chapters stay as they are.
- Now: the "Will our superintendents and trade partners actually use it?"
  answer adds Karlsson's two sentences, quoted verbatim, and a "Sweco's
  story" link beside the EllisDon and W. M. Jordan links. The FAQPage
  JSON-LD was rebuilt with --faq-only, so it matches. Karlsson is already
  introduced in the owners card, so no new name or claim enters the page.
- No styles.css or script.js change, so no ?v= bump.
- Checked: in Chrome at 1440x900, 390x844 and 390x844 with reduced motion,
  the answer opened and screenshotted: readable, links wrap cleanly, no
  overlap. Wheel scroll through the whole page forward (steps 0-9 all
  activate) and back to the top in all three; no console errors, no
  horizontal overflow. check-content passes.

## 2026-12-24 · A "Back to the platform" button after the platform's jump-up links
Principle: an in-page jump can disorient, so give people a way back to where
they were. NN/g, "Anchors OK? Re-Assessing In-Page Links" (Amy Schade,
nngroup.com/articles/in-page-links/, read this run): in-page links "do not
meet users' mental model for a link", small screens lose context easily,
and Back should return users to their previous spot. hoylu.com could not be
fetched this run (permission not granted while unattended), so no Hoylu
facts were researched and no words or claims changed.
Problem shown: three platform panels end with a link up into the journey
("See the trades plan it together ↑", "See linked tasks settle the order ↑",
"See PPC calculated from the plan ↑"). Measured in Chrome, following one
lands a visitor 2,000-3,400px above the platform section, two to five
chapters up, with no visible way back except the browser's Back button
or scrolling down through the story again, away from the proof and demo
ask that follow the platform.
- Now: following one of those links shows a small fixed "Back to the
  platform ↓" button (script.js, BACK TO THE PLATFORM). It returns to the
  panel the visitor came from, with that tab still selected on desktop and
  focus on the link they used, and disappears once the platform section is
  back on screen, however they get there. Desktop and phones held sideways:
  bottom right, below the chapter dots. Portrait phones: top right, under
  the lifecycle rail, because each chapter's words are pinned to the bottom
  there; it overlaps the top corner of the drawing while it shows.
  Browser Back still works as before.
- styles.css ?v=v5-54, script.js ?v=v5-19.
- Checked: in Chrome at 1440x900, 390x844, 375x667, 844x390 and 390x844
  with reduced motion, each of the three links followed: the button shows;
  clicking it lands back on the right panel with the link focused and on
  screen (and the same tab selected on desktop); after scrolling back down
  by hand it hides. Screenshots inspected with the button showing (all five
  sizes) and after returning (1440x900, 390x844): button readable, chapter
  words and quote links not covered. Wheel scroll through the whole page
  forward and back at 1440x900 and 390x844 (with and without reduced
  motion): steps 0-9 all activate, back at the top, button hidden, no
  console errors, no horizontal overflow. check-content passes.

## 2026-12-24 · On short phones, every chapter's words sit below the drawing, not on it
Principle: text has to be readable where people actually read it. WCAG 2.2
1.4.3 "Contrast (minimum)": words over a busy drawing have no reliable
contrast. Also the open item from the 2026-12-21 run ("Seen, not fixed: on a
375×667 phone, the pinned chapter 4 card's small label sits just over the
look-ahead board's bottom row"). hoylu.com could not be fetched this run, so
this is a change that needs no new Hoylu facts; no words or claims changed.
Problem shown: on phones each chapter's words sit in a card pinned to the
bottom of the screen, and a card with a customer quote is taller than the
space under the drawing. Measured in Chrome with the chapter settled, the
headline started this far up inside the drawing: at 390×664 (an iPhone 14
in Safari with its bars showing) chapters 2, 3, 7, 8 and 9 by 57-125px; at
375×667 and 360×640 by 40-155px. "Turn ideas into" ran over the tender
board, "Daily planning" over the 78% PPC ring, and even at 390×844 chapters
3, 7, 8 and 9 put the eyebrow on the board's bottom row.
- Now (phones only): script.js works out how much of the drawing is left
  above each chapter's pinned words (roomFor) and the camera frames the
  chapter's subject in that part, so the board or building sits just above
  the eyebrow instead of under the headline. Below it the drawing fades
  into the page (styles.css, --fit-h / --fit-cut), so the words sit on the
  page colour. Measured against the small viewport, so Safari's bars
  sliding never re-frame; chapters 4-6, which share one frame, share the
  smallest room, so the camera still holds still across them. Chapters
  that fit (all of them on a 412×915 phone, chapter 1 everywhere) and
  desktop are unchanged.
- Short phones (700px tall or less) also drop the "In Hoylu: ..." line in
  chapters 2 and 8, as chapters 3-7 already did, so the quote has room.
  On those screens the drawing in quote chapters is smaller (about 100-150px
  tall); the trade-off is a smaller picture for readable words and proof.
- styles.css ?v=v5-53, script.js ?v=v5-18.
- Checked: every chapter screenshotted settled at 375×667 and 390×844
  before and after, and at 390×664 after (before was measured, not
  screenshotted): headlines, quotes and links clear of the drawing at all
  three. Chapters 2 and 8 at 390×664 with reduced motion:
  same. The chapter 7 → 8 handover screenshotted frame by frame at 390×664:
  no flash. Chapter 8 at 1440×900: unchanged (no --fit-h on desktop).
  Wheel scroll through the whole page forward and back at 1440×900, 390×844
  (with and without reduced motion), 375×667 and 844×390: steps 0-9 all
  activate, back at the top with the hero active and the fit cleared, no
  console errors, no horizontal overflow. check-content passes.

## 2026-12-24 · "Master schedule · P6" is readable above the look-ahead board
Principle: the drawing should show the page's main promise, not fade it out.
The page's positioning is "keep your master schedule, plan the work around
it" (section#integrations, the closing headline, the first FAQ answer), and
in chapters 7 and 8 the drawing makes that point with a "Master schedule ·
P6" line above the Level 2 look-ahead. No outside source: this fixes a
rendering problem measured on the page (hoylu.com pages could not be
fetched this run, so no new claim was researched). Problem shown: the oval soft edge on the drawing
(styles.css, .stage-art mask) covered the board's top-left corner. Measured
in Chrome with the chapter settled: the label sat where the oval's fade is
0-20% opaque, so at 1280x720 it read "aster schedule · P6" in dim grey and
at 1440x900 "Master" was half gone. The CSS comment above the rule said the
wider oval was there so the master schedule line wouldn't be faded; it
didn't do that.
- Now: in those two scenes (stage scenes 5 and 6, chapters 7 and 8), the
  drawing fades only a thin band at each edge (two linear fades intersected:
  12% left, 10% right, 6% top, 12% bottom) instead of an oval. The label
  sits 18-19% in from the left and 9-19% down at 1024-1920px wide, so it is
  fully visible; the building and crane still fade into the page at the
  right and bottom. Handover (scene 6, beat 2) and every other chapter keep
  their oval. Phones in portrait are unaffected (they clip with an overlay,
  not a mask). No words changed; no claims added.
- styles.css only (?v=v5-52); script.js and the drawings unchanged.
- Checked: chapters 7 and 8 screenshotted at 1024x768, 1280x720, 1440x900,
  1920x1080 and 844x390: "Master schedule · P6" fully readable at desktop
  sizes, nothing newly hard-edged; at 844x390 the board is too small to read
  either way. Chapter 7 at 1440x900 and 390x844 with reduced motion: label
  readable on desktop, phone unchanged. Wheel scroll through the whole page
  forward and back at 1440x900, 390x844 (with and without reduced motion)
  and 844x390: steps 0-9 all activate, back at the top with the hero
  active, no console errors, no horizontal overflow. axe reported no
  violations before the change. check-content passes.

## 2026-12-24 · The FAQ's structured data matches the questions on the page
Principle: structured data has to describe what visitors can actually read.
Google's FAQPage guidelines require all FAQ content in the markup to be
visible on the page (developers.google.com/search/docs/appearance/
structured-data/faqpage, found by web search this run; the page itself could
not be fetched, so this is paraphrased), and answer engines quote the markup
as the page's answer. Problem shown: the 2026-12-23 run cut the visible FAQ
from 11 questions to 8 but left the JSON-LD at 11, so the markup still
answered "What is Hoylu?", "Who is Hoylu designed for?" and "Can different
teams use different planning views?", which the page no longer shows, and
carried the old wording of the methods answer.
- Now: the FAQPage JSON-LD holds exactly the 8 visible questions, in page
  order, each answer being the visible text without its links and review
  notes (it no longer ends in stray link text such as "See plans on
  hoylu.com"). No words on the page changed; no claims added.
- To stop it drifting again, scripts/hoyluv5-site.py now rebuilds the JSON-LD
  from section#faq on every run, and `python3 scripts/hoyluv5-site.py
  --faq-only` does just that step (noted in index.html's editing comment). A
  full run leaves the page byte-for-byte as --faq-only does, so the drawings
  are untouched.
- index.html and the script only; styles.css and script.js unchanged (no ?v
  bump).
- Checked: in Chrome at 1440x900 and 390x844, with and without reduced
  motion, the parsed JSON-LD questions equal the visible summaries (8 of 8,
  same order); wheel scroll through the whole page forward and back: steps
  0-9 all activate, back at the top with the hero active, no console errors,
  no horizontal overflow. Screenshots of the hero and the FAQ with an answer
  open inspected at both sizes: unchanged and readable. check-content passes.

## 2026-12-24 · The detailed-design chapter quotes AFRY's design manager
Principle: a named person's own words persuade more than a vendor headline
(attributed testimonials beat unattributed claims; Cialdini, "Influence";
NN/g on credible social proof), and proof belongs beside the claim it
backs. After the 2026-12-24 Swinerton change, chapter 3 was the last
journey chapter whose proof only restated a hoylu.com story headline.
Source: hoylu.com, "AFRY improves design phase planning accuracy and
schedule visualization with Hoylu" (hoylu.com/afry-improves-design-phase-
planning-accuracy-and-schedule-visualization-with-hoylu/), found by web
search and read this run.
- Before: a note restating the story's headline under "Make the vision
  buildable."
- Now: a quote from Aleksander Svien, Design manager, AFRY, verbatim: "When
  we do the backwards planning, we see that we need so much more time than
  we thought in advance." It backs the chapter's claim that each discipline
  pull-plans its deliverables and sees what depends on what. Same j-proof
  style as chapters 2, 4, 6, 7 and 8, with a "Read the story" link. The
  story publishes no quantified result, so none is added; his other quote
  stays on the design-team card and isn't repeated. The story names no
  project, so the caption says "design-phase planning, Oslo" (where the
  story places his team).
- styles.css comment only (?v=v5-51): p.j-proof-note now serves only the
  field chapter's supported-browsers fact. script.js unchanged.
- Checked: wheel scroll through the whole page forward and back at 1440x900,
  390x844, 844x390 and 375x667, plus 1440x900 and 390x844 with reduced
  motion: steps 0-9 all activate, back at the top with the hero active, no
  console errors, no horizontal overflow. Chapter 3 active: the quote sits
  inside the card (proof bottom 784/900, 814/844, 637/667; sideways it
  scrolls into view with the card, 136-290/390). Screenshots at 1440x900,
  390x844 and 844x390 inspected: quote, name and link readable, drawing
  uncovered. check-content passes.

## 2026-12-24 · The "rain stops the pour" chapter quotes the project manager behind the result
Principle: a named person's own words persuade more than a vendor headline
(attributed testimonials beat unattributed claims; Cialdini, "Influence";
NN/g on credible social proof), and proof belongs beside the claim it
backs. Chapter 6 was the last construction chapter whose proof was only
Hoylu's story headline: the 2026-12-23 run couldn't fetch hoylu.com, so it
restated the title. Source: hoylu.com, "Swinerton's healthcare division sees
schedule gains and improved variance management with Hoylu"
(hoylu.com/swinertons-healthcare-division-sees-schedule-gains-and-improved-
variance-management-with-hoylu/), found by web search and read this run.
- Before: a note restating the story's headline under "Rain stops the pour.
  The reason goes on the task."
- Now: a quote from Brian Brodsky, Senior project manager, Swinerton, on his
  hospital MEP retrofits, verbatim: "If a task doesn't happen, it forces you
  to evaluate all the next steps…" (the ellipsis marks where his sentence
  goes on). It matches the chapter's claim that the team sees the dependent
  work and agrees the next move. Same j-proof style as chapters 2, 4, 7 and
  8, with a "Read the story" link. His 20-40% figure stays in Customers and
  isn't repeated; nothing invented.
- styles.css comment only (?v=v5-50); script.js unchanged.
- Checked: wheel scroll through the whole page forward and back at 1440x900,
  390x844, 844x390 and 375x667, with and without reduced motion: steps 0-9
  all activate, back at the top with the hero active, no console errors, no
  horizontal overflow. Chapter 6 active: the quote sits inside the card and
  on screen at every size (proof bottom 601/900, 733/844, 604/667; sideways
  it scrolls into view with the card). Screenshots at 1440x900, 390x844 and
  844x390 inspected: quote, name and link readable, drawing uncovered.
  check-content passes.

## 2026-12-24 · The schematic-design chapter carries a contractor's tender story
Principle: proof works best at the moment of the claim it supports (place
testimonials beside the matching feature or objection; NN/g and Baymard
guidance on contextual social proof), and the early design chapters were
the only stretch of the journey with no customer voice. Source: hoylu.com,
"AF Gruppen preserves Viking history for future generations with Hoylu"
(hoylu.com/af-gruppen-preserves-viking-history-for-future-generations-with-
hoylu/), found by web search and read this run; not previously used on the
page.
- Before: chapter 2 (schematic design) said the owner can share the tender
  package with bidders, with nothing to show a real team doing that; chapters
  3-8 each had a story or quote.
- Now: chapter 2 quotes Maria Bagdasaryan, BIM and VDC coordinator, AF
  Gruppen, on the Viking Age Museum in Oslo, verbatim: "When we gave the
  tender to Statsbygg, we used it to visualize our plan for the design
  phase." The caption links the story. No figure was added: the story
  publishes no quantified result.
- index.html only; styles.css and script.js unchanged (no ?v bump).
- Checked: wheel scroll through the whole page forward and back at 1440x900,
  390x844 and 844x390, with and without reduced motion: steps 0-9 all
  activate, back at the top with the hero active, no console errors, no
  horizontal overflow. Screenshots of chapter 2 at 1440x900, 390x844 and
  844x390 inspected: the quote and story link sit fully on screen and
  readable, the drawing is not covered. check-content passes.

## 2026-12-23 · The owners card quotes the owner's side, with a published result
Principle: a testimonial persuades most when it comes from someone in the
reader's role (similarity; Cialdini, "Influence"), and a specific, attributed
figure is more credible than a general claim. Source: hoylu.com, "Sweco
keeps the East Link project on track with Hoylu" (hoylu.com/sweco-keeps-the-
east-link-project-on-track-with-hoylu/), found by web search and read this
run; not previously used on the page.
- Before: three of the four team cards had a customer's own words; the
  owners and developers card only had a line about Walbridge's Scout Motors
  project, told from the contractor's side (that story still appears in
  Customers and the journey).
- Now: the owners card quotes Henrik Karlsson, Coordinating building
  controller, Sweco, who checks construction for the client, the Swedish
  Transport Administration: "We save a lot of time by using it." The caption
  adds the story's own result, worded as his estimate as the story states
  it (15 hours of meeting time a week), and links the story. Quote and
  figure are verbatim from hoylu.com; nothing invented.
- index.html only; styles.css and script.js unchanged (no ?v bump).
- Checked: wheel scroll through the whole page forward and back at 1440x900
  and 390x844, with and without reduced motion: steps 0-9 all activate, back
  at the top with the hero active, no console errors, no horizontal overflow.
  Screenshots of the Solutions section (1440x900) and the owners card
  (390x844) inspected: the owners and design quotes and demo buttons still
  line up row by row on desktop, nothing clipped. check-content passes.

## 2026-12-23 · Trade partners hear from a trade contractor
Principle: social proof persuades most when it comes from people like the
reader (similarity; Cialdini, "Influence"), and a testimonial should sit
beside the objection it answers. Source: hoylu.com, "How a New England
Electric & Crane Contractor Uses Hoylu" (hoylu.com/how-a-new-england-
electric-crane-contractor-uses-hoylu/, April 2023), found by web search and
read this run; not previously used on the page.
- Before: the trade-partner card in Solutions quoted a general contractor
  (W. M. Jordan's superintendent and Lean coach) about its trade contractors,
  so the card aimed at trades had no trade voice. The FAQ "Will our
  superintendents and trade partners actually use it?" only had evidence
  about superintendents (EllisDon).
- Now: the trade-partner card quotes James Lessard, General Superintendent,
  Piquette & Howard Electric, verbatim: "They are excited to see how Hoylu
  works and the benefits it creates for project schedule and coordination."
  The caption gives the context the letter states ("they" are the GCs and
  clients he invites into Hoylu) and links the story. W. M. Jordan's point
  moves to where it answers the question: the FAQ adoption answer (and its
  FAQPage JSON-LD) now adds "W. M. Jordan's Lean coach says two of its trade
  contractors now use Hoylu exclusively", with a link to that story. No
  quote, figure or company was invented; nothing was removed from the page.
- index.html only; styles.css and script.js unchanged (no ?v bump).
- Checked: wheel scroll through the whole page forward and back at 1440x900
  and 390x844, with and without reduced motion: steps 0-9 all activate, back
  at the top with the hero active, no console errors, no horizontal overflow.
  Screenshots of the trade card (1440x900, 390x844) and the opened FAQ answer
  (both sizes) inspected: row alignment kept on desktop, "W. M. Jordan" no
  longer splits across lines (no-break spaces), nothing clipped.
  check-content passes.

## 2026-12-23 · The footer reads as a menu, with the demo link standing out
Principle: alignment and visual hierarchy. Lists scan fastest from one left
edge, and the next step should look different from reference links (NN/g,
"Using Grids in Interface Designs" and "Visual Hierarchy in UX",
nngroup.com, paraphrased). This run had no web access (hoylu.com fetches
were not approved), so no claims were added or changed.
- Before: footer link columns were centred, so every link started at a new
  x position. The links were flex boxes, which collapsed the space before
  the ↗ ("Integrations↗"); on phones "General contractors" and "Design and
  design-build" wrapped with the arrow stranded at the box's right edge,
  away from the text (measured at 390x844). "Request a demo" looked like
  every reference link.
- Now: columns, headings and the concept note align left; each arrow keeps
  a space and stays on the last word's line (no-break space, footer only);
  link tap targets stay 36px tall per line (56px when wrapped). The footer
  "Request a demo" is semibold in Hoylu soft blue (#8ea5fc, 6.4:1 on the
  footer background). Same links, same order, same wording.
- styles.css ?v=v5-49, index.html footer only; script.js unchanged.
- Checked: footer screenshots at 1440x900, 768x1024 and 390x844 inspected;
  wheel scroll through the whole page forward and back at 1440x900 and
  390x844, with and without reduced motion: steps 0-9 all activate, back at
  the top with the hero active, no console errors, no horizontal overflow.
  check-content passes.

## 2026-12-23 · Phones scroll through less empty space between sections
Principle: on a phone, every blank screen-fifth is a scroll the reader has
to make before the next heading, and long empty bands read as "the page has
ended" (NN/g, "Scrolling and Attention", nngroup.com/articles/scrolling-and-
attention/, paraphrased: attention falls off with each screen scrolled).
This run had no web access (hoylu.com fetches were not approved), so no
claims were added or changed.
- Before: styles.css §1 sets sections to 64px top and bottom at 960px and
  narrower, but the later V3 rule `.v3 .section` (11vh, min 72px) has higher
  specificity and always won. Measured at 390x844: 93px padding, so 186px of
  empty dark background between Customers, Solutions, Integrations and FAQ
  (22% of the screen each time).
- Now: a phone/tablet override restores the intended 64px: 128px between
  those sections (measured), 64px above Platform; page 288px shorter at
  390x844. Desktop (961px and up) unchanged: still 99px / 198px at 1440x900.
- styles.css only, ?v=v5-48; script.js unchanged.
- Checked: wheel scroll through the whole page forward and back at 1440x900
  and 390x844, with and without reduced motion: steps 0-9 all activate, back
  at the top with the hero active, no console errors, no horizontal overflow.
  Phone screenshots of each section's start (Platform through Contact)
  inspected: headings clear of the header, nothing clipped. check-content
  passes.

## 2026-12-23 · Side-by-side team cards line up row by row
Principle: alignment. Content placed on shared lines is grouped and compared
faster; misaligned starts make the eye hunt for each item (NN/g, "Using
Grids in Interface Designs", nngroup.com/articles/using-grids-in-interface-
designs/, paraphrased: this run had no web access, as hoylu.com fetches were
not approved, so no claims were added or changed).
- Before: at desktop widths (961px and up) the Solutions section shows the
  four team cards two per row, each card's text centred against its drawing.
  Because the cards' texts differ in length, the team names, quotes and
  "Request a demo" buttons started at different heights. Measured at
  1440x900: GC and trade-partner headings and quotes 19px apart; owner and
  design-team headings and demo buttons 26px apart.
- Now: each pair of cards shares four row tracks (CSS subgrid), so team
  name, description, quote and demo button start on the same line across the
  row (measured: identical tops at 1440, 1024 and 961px wide). Drawings stay
  centred beside the text. Phones and tablets, which stack the cards, are
  unchanged; browsers without subgrid keep the old layout.
- styles.css only, ?v=v5-47; index.html (version bump) and script.js
  otherwise unchanged.
- Checked: wheel scroll through the whole page forward and back at 1440x900
  and 390x844, with and without reduced motion: steps 0-9 all activate, back
  at the top with the hero active, no console errors, no horizontal overflow.
  Screenshots of Solutions at 1440x900, 1024x768 and 390x844 inspected:
  cards aligned, nothing clipped; the hero "Owners" chip still lands on the
  owner card with its focus outline. axe-core reports no violations.
  check-content passes.

## 2026-12-23 · Platform links show the capability, not an unrelated team page
Principle: information scent. A link should say where it goes and match the
content around it. NN/g, "Information Scent: How Users Decide Where to Go
Next" (nngroup.com/articles/information-scent/), paraphrased: this run had no
web access (hoylu.com fetches were not approved), so no claims were added or
changed.
- Before: in the platform section, capability 02 "Plan together" linked to
  "Hoylu for general contractors", 03 "Coordinate execution" to "Hoylu for
  trade partners" and 04 "Understand performance" (PPC) to "Hoylu for
  owners". The link labels had nothing to do with the capability above them,
  and the same three team pages are linked again in Solutions directly below
  and in the footer.
- Now: each link shows that capability in the journey above, the way the FAQ's
  PPC answer already does: 02 "See the trades plan it together ↑" (chapter 4),
  03 "See linked tasks settle the order ↑" (chapter 7), 04 "See PPC calculated
  from the plan ↑" (chapter 8). Distinct link text, so screen-reader link
  lists stay unambiguous. 01 keeps its hoylu.com workspaces link. Team pages
  stay linked from the Solutions cards and footer.
- index.html only; styles.css and script.js unchanged (no ?v bump).
- Checked: wheel scroll through the whole page forward and back at 1440×900
  and 390×844, with and without reduced motion: steps 0-9 all activate, back
  at the top with the hero active, no console errors, no horizontal overflow.
  Clicking each new link (desktop: after selecting its tab) at both sizes and
  both motion settings lands with the target chapter active and its heading,
  copy and quote on screen (screenshots inspected). check-content passes.

## 2026-12-23 · The reporting chapter carries a superintendent's word on PPC
Principle: put proof where the doubt is (as in the 2026-12-21 "customer proof
inside the journey" entry). Chapter 8 makes the page's biggest product claim,
that PPC and variance reasons are calculated from the plan, and was the only
construction chapter with no customer voice beside it. Source: DAVIS
Construction's story on hoylu.com (hoylu.com/james-g-davis-davis-construction-
corporation/), fetched this run; the quote is verbatim from Shawn Mongold,
Senior superintendent, the same speaker and story already cited on the GC
team card. No result, statistic or logo added.
- Now: under chapter 8's "In Hoylu" line, "Hoylu tracks your percent plan
  complete (PPC) perfectly, which is a metric that we track." with the
  speaker and a "Read the story" link, in the same j-proof style as chapters
  4 and 7. The "Figures shown are example data" note stays.
- styles.css comment only, ?v=v5-46; script.js unchanged.
- Checked: wheel scroll through the whole page forward and back at 1440×900
  and 390×844, with and without reduced motion: steps 0-9 all activate, back
  at the top with the hero active, no console errors, no horizontal overflow.
  Screenshots of chapter 8 at 1440×900, 390×844 and 844×390 (phone sideways):
  the quote, name and link are fully on screen and readable, nothing clipped.
  check-content passes.

## 2026-12-23 · The FAQ drops the questions the page already answers
Principle: an FAQ earns its place by answering what buyers still wonder after
the page, not by repeating it. NN/g's FAQ guidance ("FAQs: Still Useful After
All These Years", nngroup.com/articles/faqs-still-useful/) advises real
questions and no duplicated content; paraphrased, as this run had no web
access (hoylu.com and nngroup.com fetches were not approved). No claims added:
every remaining sentence was already on the page.
- Before: 11 questions. The last two, "What is Hoylu?" and "Who is Hoylu
  designed for?", restate the hero lede and the Solutions cards that sit
  directly above, and "Can different teams use different planning views?"
  half-repeated "What planning methods does Hoylu support?". They pushed the
  closing demo ask further down: the FAQ section was 967px tall at 1440×900
  and 1,554px at 390×844.
- Now: 8 questions, buying questions first as before. The methods answer
  carries the views sentence ("the same work can appear in each of these
  views…"); the PPC answer links back to chapter 8 ("See it in the project
  journey ↑") so the definition meets the picture. The FAQ is 757px desktop
  (−210px) and 1,316px phone (−238px); the closing scene starts that much
  sooner.
- index.html only; styles.css and script.js unchanged (no ?v bump).
- Checked: wheel scroll through the whole page forward and back at 1440×900
  and 390×844, with and without reduced motion: steps 0-9 all activate, back
  at the top with the hero active, no console errors, no horizontal overflow.
  Clicking the new link at both sizes, both motion settings, lands with
  chapter 8 active and its card fully visible (screenshots inspected). The
  opened methods and PPC answers read cleanly on both screens. axe-core
  reports no violations at either size. check-content passes.

## 2026-12-23 · The journey's "In Hoylu" lines no longer look like links
Principle: as in the previous entry, text that can't be clicked shouldn't
wear the link colour. NN/g, "Beyond Blue Links: Making Clickable Elements
Recognizable" (nngroup.com/articles/clickable-elements/): "Static items
should not have the same color as hyperlinks". The hero fix left the same
problem in all nine journey chapters. No words or claims changed (hoylu.com
could not be fetched this run, and wasn't needed).
- Before: each chapter's feature line ("In Hoylu: pull planning · phase
  planning · look-ahead …") was bold (600) periwinkle #8f9cc9, sitting
  directly above the quote's underlined "Read the story" link (#8ea5fc) in
  chapters 3-7 and above the demo ask in chapter 9. On phones especially, the
  two blues read as two links; tapping the feature line did nothing.
- Now: the same quiet grey and weight as the hero's methods line (--muted
  #b8c0d6, 8.9:1 on navy, weight 500, no letter-spacing); chapters you're not
  reading keep the dimmer --text-dim. The only blue left in a chapter is the
  real link, so "Read the story" and the demo button stand out.
- styles.css ?v=v5-45; index.html words and script.js unchanged.
- Checked: wheel scroll through the whole page forward and back at 1440×900
  and 390×844, with and without reduced motion: no console errors, no
  horizontal overflow, every drawing scene (0-6) activates, back at the top
  with the hero active. Screenshots: 1440×900 chapter 4 and 390×844 chapter
  7, feature line grey under the body copy, quote link the only blue text,
  nothing clipped. check-content passes.

## 2026-12-23 · The hero's methods line no longer looks like a link
Principle: text that can't be clicked shouldn't wear the link style. NN/g,
"Beyond Blue Links: Making Clickable Elements Recognizable" (nngroup.com/
articles/clickable-elements/): "Static items should not have the same color
as hyperlinks" and "Don't use blue text (or underline text) for nonclickable
items"; also "Never show text in your chosen link colors unless it's a link"
(nngroup.com/articles/guidelines-for-visualizing-links). No words or claims
changed, so hoylu.com was not needed.
- Before: "Pull planning · Look-ahead · Weekly work plans · Takt · Project
  Insights" sat in the hero in the exact link style ("Follow a project ↓",
  the story links): blue #8ea5fc, bold, spaced capitals. It sits between the
  role chips and the customer name tiles, all real links, so a visitor could
  tap it and get nothing. Measured: computed color, weight and caps matched
  the hero's text link.
- Now: plain body text in the muted grey the lede family uses (#b8c0d6,
  8.9:1 on navy), weight 500, sentence case, 14px (13px on phones, was 12px
  caps), dots in the "Built for" label grey. It still names the methods, but
  reads as description, so the eye goes to the chips and the demo button.
- styles.css ?v=v5-44; script.js and index.html words unchanged.
- Checked: wheel scroll through the whole page forward and back at 1440×900
  and 390×844, with and without reduced motion: no console errors, no
  horizontal overflow, every drawing scene (0-6) activates, back at the top
  with the hero active. Screenshots: 1440×900 first screen (methods line on
  two quiet lines under the chips, nothing clipped) and 390×844 scrolled to
  the line (above the customer name tiles, readable). check-content passes.

## 2026-12-23 · On phones, Tab shows the focused story link at full strength
Principle: WCAG 2.2 success criterion 2.4.11, Focus Not Obscured (minimum)
(w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum), and 1.4.3
contrast: a focused link has to be visible, not faded into the background.
The previous run logged this as "also noted"; measuring it showed it was
worse than noted. hoylu.com was not needed: no words or claims changed.
- Measured before (390×844, Tab through the page and Shift+Tab back, focus
  read 600ms after each key so every transition had settled): Tab to
  chapter 7's "Read the story" left its card at opacity 0, the focused link
  invisible. Shift+Tab left chapter 7's card at 78%; read 150ms after the
  key, Shift+Tab showed the links in chapters 3-7 ("Read the story" and
  "Supported browsers") at 17-88% opacity.
- Cause: the phone focus handler read each card's fade before the browser
  scrolled the focused link into view, so it acted on stale values; and its
  target (the chapter's top) still leaves chapter 7's card rising, because
  that chapter's track is shorter than the screen.
- Now: script.js checks two frames after focus moves, recomputes the fades
  for where the page actually is, scrolls to where the card is pinned to the
  screen's bottom (the chapter's top, or earlier when its track is shorter
  than the screen), and skips the card's .35s fade-in so it lands at full
  strength. Same walks after: no focused link below 100% opacity or off
  screen at 150ms or 600ms, with and without reduced motion. Desktop is
  untouched (the handler is phone-only).
- script.js ?v=v5-17; styles.css unchanged.
- Checked: wheel scroll through the whole page forward and back at 1440×900
  and 390×844, with and without reduced motion: no console errors, no
  horizontal overflow, every drawing scene (0-6) activates, back at the top
  with the hero. Tab walk at 1440×900: no focused element off screen beyond
  the header's own links. Screenshots: 390×844 after Tab into chapter 7 and
  after Shift+Tab into chapter 6, both cards fully shown with the link's
  focus ring; the 1440×900 first screen unchanged. check-content passes.

## 2026-12-23 · Tab brings the focused link on screen at once
Principle: a keyboard user must see where focus is the moment it moves.
WCAG 2.2 success criterion 2.4.11, Focus Not Obscured (minimum), asks that a
focused component is not entirely hidden (w3.org/WAI/WCAG22/Understanding/
focus-not-obscured-minimum). The previous run logged it as "also noted": with
the page's smooth scrolling, the browser glided ~1s to each Tab stop, so the
focused link sat below the fold or above the header meanwhile. hoylu.com
could not be fetched this run (permission prompts unanswered), so no words
or claims changed.
- Measured before (1440×900, Tab through the whole page then Shift+Tab back,
  186 stops, focus position read 60ms after each key): 34 stops had the
  focused element off screen, among them every journey "Read the story"
  link, the journey's closing demo button, both "Request a demo" buttons
  after the proof and integrations, and the closing demo button (1,359px down
  on a 900px screen).
- Now: script.js switches scroll-behavior to auto while Tab or Shift+Tab is
  pressed and restores it two frames later, so the browser's focus scroll is
  instant. Clicks, header links and the chapter picker still glide. The same
  walk: 4 stops flagged, and all 4 are the same in the old version after it
  settles (three customer-story links and a team link that land with their
  top exactly on the header's bottom edge, fully visible). Phones already
  scrolled instantly, so 390×844 is unchanged.
- script.js ?v=v5-16; styles.css unchanged.
- Checked: Tab and Shift+Tab walks at 1440×900 and 390×844, with and without
  reduced motion: no console errors, no horizontal overflow. Wheel scroll
  through the whole page forward and back at both sizes and both motion
  settings: every drawing scene (0-6) activates, back at the top with the
  hero. Screenshots: the 1440 hero-chapter "Read the story" link shown with
  its focus ring 80ms after Tab; the 390×844 first screen unchanged.
  check-content passes.
- Also noted (not changed): on 390×844 a Tab to chapter 7's "Read the story"
  leaves its card at ~66-86% opacity (same in the old version); the phone
  focus handler could scroll that card fully into view.

## 2026-12-23 · Pricing and integration answers end with a demo ask
Principle: a FAQ answer is where a buyer's objection gets settled, so the
answers to the buying questions should point to the next step, not just to
more reading. Source: DataDab, "B2B FAQ Do's and Don'ts" (datadab.com/blog/
the-process-of-writing-faqs-for-b2b-businesses/): "After common pricing
questions, link to a demo sign-up or trial registration" and "For
integration questions, mention contacting sales for a custom demo", with
"relevant, unobtrusive placement following natural question/answer flow";
Genesys Growth, "Designing B2B FAQ pages" (genesysgrowth.com/blog/
designing-faq-pages): "Include relevant calls-to-action within answers".
hoylu.com and hoylu.com/meet could not be fetched this run (permission
prompts unanswered), so no Hoylu claims changed.
- Before: "How is Hoylu priced?" ended with "See plans on hoylu.com" and
  "Can Hoylu connect to our existing tools?" with "All integrations"; neither
  offered a conversation, though they are the two questions a buyer asks
  just before booking one.
- Now: each answer keeps its hoylu.com link and adds a second, in the same
  " · " style the security and adoption answers use: "Ask about your project
  in a demo" and "Ask about your tools in a demo", both to hoylu.com/meet
  (new tab, announced to screen readers). Plain text links, not buttons, so
  the FAQ stays calm and the closing button stays the main ask. The other
  answers are unchanged; the FAQ structured data is unchanged.
- styles.css and script.js unchanged (no ?v= bump).
- Checked: axe-core (WCAG 2.0-2.2 A/AA and best practice) reports no
  violations at 1440×900 and 390×844 before and after. Wheel scroll through
  the whole page forward and back at 1440×900 and 390×844, with and without
  reduced motion: no console errors, no horizontal overflow, all ten journey
  states activate, back at the top. Screenshots of both answers opened at
  1440×900 and 390×844: the new links wrap cleanly and are readable.
  check-content passes.
- Also noted (not changed): a keyboard Tab through the journey at 1440×900
  briefly leaves the focused link below the fold while the smooth scroll
  runs (~1s); after it settles every focused link was on screen.

## 2026-12-23 · Big screens keep the headline at three lines, not four
Principle: a headline is read as a phrase, and the first screen should
show the offer, the demo button, the proof and "Built for" together (the
Dec 21 "Built for in the first screen" entry). Every earlier run checked
1440×900, but nobody measured how heading line breaks change as screens
grow. hoylu.com could not be fetched this run (permission prompts
unanswered), so no copy or claims changed.
- Measured before: the hero and chapter headings grew with the window
  (3.5vw, up to 59px), but the text column stops growing at about 430px
  from ~1260px wide. So bigger screens got more lines, not bigger words:
  at 1440 and 1920 the hero read "One visual / plan for / everyone who /
  builds it." (4 lines; 3 at 1280), and at 1920 chapters 6 and 7 took
  5 lines. At 1536×864 the planning-methods line ended below the fold
  (956px) and at 1440×900 "Built for" sat at the very bottom.
- Now: hero h1 and chapter h2s are capped at 2.75rem (44px), the size at
  which the column stops growing. From 1280 to 1920 every heading breaks
  the same way: hero 3 lines, chapters 2/2/2/2/3/3/4/3/2. The first screen
  moves up by ~73px (1440: demo button 591→518px, "Built for" and the
  methods line fully on screen; 1536×864: methods line ends at 869px, was
  956px, so only its last 5px fall below the fold).
- Below ~1257px wide nothing changes: screenshots at 390×844, 1024×768,
  844×390, 768×1024 and 1240×800 (reduced motion, whole page) match the
  previous version byte for byte.
- styles.css ?v=v5-43; script.js unchanged.
- Checked: wheel scroll through the whole page forward and back at
  1440×900, 1920×1080, 1366×768 and 390×844, with and without reduced
  motion: no console errors, no horizontal overflow, all ten journey states
  activate, back at the top with the hero active. Settled chapters 2, 6, 7
  and 8 end on screen at all three desktop sizes (lowest: chapter 7 at
  696px of 1080). Screenshots of the 1440 hero and the 1920 chapter 7 are
  readable. check-content passes.

## 2026-12-23 · Phones held sideways can read every chapter
Principle: nothing clipped or unreadable, on the screens the field audience
actually uses. Every earlier run checked portrait phones, portrait tablets
and desktop; none checked a phone turned sideways, which is how a foreman
shows a plan to the person next to them. hoylu.com could not be fetched this
run (permission prompts unanswered), so no words or claims changed.
- Measured before: at 844×390 (iPhone, landscape) the page used the portrait
  phone layout, a 200px drawing on top and each chapter's words pinned in
  the ~120px left below it. Every chapter's card ran past the bottom of the
  screen (chapter 7: card 83-493px on a 390px screen, the Walbridge quote and
  its link never visible), and the first screen showed the drawing with the
  headline cut in half and the demo button off screen (h1 at 310px).
- Now: screens up to 960px wide and no more than 500px tall get the
  side-by-side journey the desktop uses: the words scroll on the left, the
  drawing stays pinned on the right. The phone journey and hero rules ask for
  min-height: 501px, the matching desktop rules also match landscape phones,
  and script.js isPhone uses the same query. A new block at the end of
  styles.css scales it down (headline clamp(1.75rem, 4.4vw, 2.4rem), 15px body,
  drawing as tall as the screen under the header) and hides the side dots and
  the drawing's labels (a label near the top ran into the stage rail). The
  sections after the journey keep their phone layout.
- Portrait phones, tablets and desktop are unchanged: screenshots at 390×844,
  375×667, 768×1024 and 1440×900 (reduced motion, 8 scroll positions each)
  match the previous version pixel for pixel, apart from a 1×3px
  anti-aliasing difference in one 375×667 frame.
- styles.css ?v=v5-42, script.js ?v=v5-15.
- Checked: 844×390, 932×430, 667×375 and 740×360, wheel scroll through the
  journey forward and back, with and without reduced motion (740×360 reduced
  only): every chapter's top and bottom come on screen while it is the active
  chapter, all ten states activate in order, no console errors, no
  horizontal overflow, back at the top with the hero active. Screenshots of
  the hero and chapters 3, 4, 7, 8 and 9 are readable; the sections after the
  journey at 667×375 match their phone layout. Same walk at 1440×900 and
  390×844 (both motion settings): unchanged. check-content passes.

## 2026-12-23 · The field chapter answers "do our crews need an app?"
Principle: answer the objection where it arises (the Dec 21 entry "Customer
proof inside the journey, where the doubt is"). Chapter 5 ("Mark it done")
is the one moment the story puts Hoylu in a crew's hands, "on a tablet", yet
the answer to "what do they have to install?" sat only in the FAQ, eight
sections further down. Source: the tablet FAQ entry added on Dec 23, from
Hoylu's support Feature FAQ (Chrome, Edge and Safari; iOS and Android phones
and tablets; nothing to install to get started). hoylu.com and its support
site could not be fetched this run (permission prompts unanswered), so the
note restates that sourced FAQ answer and adds nothing new.
- Now: under chapter 5, a note in the chapter 3/6 style: "Nothing to install
  to get started: crews open the same plan in Chrome, Edge or Safari on the
  iOS and Android tablets and phones they already carry." with "Supported
  browsers ↗" (new tab, same support link as the FAQ).
- On short phones (≤700px tall) chapter 5 hides its "In Hoylu:" line, as
  chapters 3, 4, 6 and 7 do, so the note fits the pinned card.
- styles.css ?v=v5-41; script.js unchanged.
- Checked: chapter 5 settled at 1440×900 (card 237-732px), 390×844 (card
  336-844px, link ends 768px), 375×667 (link ends 633px) and 768×1024 (link
  ends 898px), with and without reduced motion: note and link fully on screen
  and readable in screenshots. Wheel scroll through the whole page forward
  and back at all four sizes, both motion settings: no console errors, no
  horizontal overflow, back at the top with the hero active. check-content
  passes.

## 2026-12-23 · Portrait tablets get a drawing that fills the screen
Principle: the field audience this page courts (superintendents, foremen,
trade leads) carries iPads, per the Dec 23 tablet FAQ entry (Hoylu runs in
the browser on iOS and Android tablets). A design that wastes a third of
their screen reads as unfinished. Every earlier run checked 1440×900 and
390×844 (one checked 1024×768, which uses the desktop layout), but none
checked portrait tablets. hoylu.com could not be fetched this run
(permission prompts unanswered), so no copy or claims changed.
- Measured before: 600-960px wide screens get the phone layout, including
  the phone's short drawing (--art-h 34svh, kept short so the hero fits a
  phone's first screen). At 768×1024 the pinned drawing was 310px tall and
  each settled chapter's words ended at 708-811px, leaving ≈316px of empty
  navy under every chapter (820×1180: the same, larger).
- Now: on screens 600-960px wide and at least 880px tall, the drawing is
  clamp(300px, 44svh, 560px), 413px at 768×1024 and 481px at 820×1180.
  The building and boards are visibly larger and the empty band shrinks to
  ≈75-215px. Phones, landscape phones, short windows, desktop and iPad
  landscape/Pro (wider than 960px) are unchanged.
- The first screen still holds the headline, demo button and Chandos proof:
  at 768×1024 the button ends at 874px and the proof at 943px (744×1133:
  922 and 991).
- styles.css ?v=v5-40; script.js unchanged.
- Checked: chapters 1-9 settled at 768×1024 and 820×1180, with and without
  reduced motion. Every card is fully on screen (lowest: chapter 7's
  Walbridge link at 949px of 1024), and the chapter 3, 4, 7 and 9
  screenshots are readable. Wheel scroll through the whole page forward and
  back at 1440×900, 390×844, 768×1024 and 744×1133, with and without
  reduced motion: no console errors, no horizontal overflow, back at the
  top with the hero intact. check-content passes.
- Also audited this run, nothing to fix: axe-core 0 violations at 1440 and
  390; keyboard Tab through the page brings every focused link on screen
  (the journey links arrive after the smooth scroll); load CLS 0, LCP is the
  h1 (≈0.2s locally); journey scroll at 4× CPU throttle p50 16.7ms frames.

## 2026-12-23 · The detailed-design chapter carries AFRY's result
Principle: proof placed where the doubt arises (the Dec 21 entry "Customer
proof inside the journey, where the doubt is"; SaaS Hero, "Landing page
social proof: the B2B SaaS playbook"). Construction chapters 4, 6 and 7 now
carry customer proof, but the three design chapters (1-3), where architects,
design-build teams and owners decide whether Hoylu is for them, carried none.
Source: the published headline of hoylu.com's AFRY story, "AFRY improves
design phase planning accuracy and schedule visualization with Hoylu", read
on Dec 21 for the design-team card; that run noted the story publishes no
numbers. hoylu.com could not be fetched this run (permission prompt
unanswered), so the line restates that headline and adds nothing else. The
card's AFRY quote is not repeated.
- Now: under chapter 3 ("Make the vision buildable", design pull planning),
  a note in the same style as chapter 6's Swinerton note: "AFRY improves
  design-phase planning accuracy and schedule visualization with Hoylu." and
  "Read the story ↗" (new tab).
- On short phones (≤700px tall) chapter 3 hides its "In Hoylu:" line, as
  chapters 4, 6 and 7 do, so the note fits the pinned card.
- styles.css ?v=v5-39; script.js unchanged.
- Checked: chapter 3 settled at 1440×900 (card 346-884px), 390×844 (card
  324-832px) and 375×667 (card 223-628px): note and link fully on screen and
  readable. Wheel scroll through the whole page forward and back at 1440×900
  and 390×844, with and without reduced motion: no console errors, no
  horizontal overflow, back at the top with the hero intact. check-content
  passes.

## 2026-12-23 · Secondary links and team-card demo buttons are easier to read
Principle: all-caps text needs a readable size and only modest extra
spacing. Butterick's Practical Typography: "Use 5–12% extra space with caps"
(practicaltypography.com/letterspacing.html, found by search this run).
A font-size audit at 390×844 and 1440×900 found the page's 21 uppercase
text links ("Read the Chandos story", "How the import works", "Compare plans
and pricing", "Hoylu for general contractors"…) at 12px with 16% tracking,
and the four team-card "Request a demo" buttons at 11px, the header's
compact size, smaller than every other demo button (13px). hoylu.com
(/meet, /pricing, homepage) could not be fetched this run (permission
prompts unanswered), so no copy or claims changed.
- Text links: 13px, tracking .12em (was 12px, .16em), so they're bigger but
  barely wider. Still uppercase and tracked, as on hoylu.com.
- Team-card demo buttons: 13px, .12em, matching the other demo buttons.
  The header button keeps 11px.
- Team-card text links wrap as text: "Hoylu for general contractors" is
  ~8px wider than its card column at 1440px and 1024px. It already wrapped
  at 1024px before, with the arrow stuck far right. Now the arrow follows
  the last word and the two lines are balanced. A one-line link keeps its
  44px tap target.
- styles.css ?v=v5-38; script.js unchanged.
- Checked: every visible text link at 360, 390, 1024 and 1440px wide: no
  overflow; only that one team-card link takes two lines (at 1024/1440).
  Team cards, the integrations demo ask, customer results and the closing
  buttons at 1440×900 and 390×844 look right. Wheel scroll through the
  whole page forward and back at both sizes, with and without reduced
  motion: no console errors, no horizontal overflow, back at the top with
  the hero intact. check-content passes.

## 2026-12-23 · The master-schedule answer matches Hoylu's P6 / Microsoft Project page
Principle: answer the biggest objection accurately, where it's raised. "Do
we have to give up P6?" is the question this page answers in the
integrations section, the first FAQ item and the demo-prep list, but its
wording came from the general integrations overview ("view it in Hoylu
through an alignment"; Microsoft Project only by way of Excel or CSV).
Source, read this run: hoylu.com/p6-integration ("Align your P6 / Microsoft
Project master schedule with real-time field execution"): import once,
selective import of the activities the field needs, automatic plan
creation, "updates from the field won't overwrite their contractual
roadmap", FAQ "Do superintendents need P6 licenses? No". Cross-checked
against hoylu.com/integrations, which still calls P6 a view.
- Integrations: P6 now reads "Import the master schedule once, choosing the
  activities the field needs. They become tasks the trades plan around."
  Microsoft Project: "Import it the same way. The schedule stays your source
  of truth: field updates don't overwrite its logic or baselines."
- The P6 demo ask gains a second link, "How the import works ↗", to the
  P6 page (kept short so it fits one line on a 390px phone).
- FAQ "Does Hoylu replace our master schedule?" now says the schedule stays
  the contractual source of truth, schedulers import it once choosing the
  activities the field needs, field updates don't overwrite its logic or
  baselines, and superintendents don't need P6 licenses, with a link to the
  P6 page. FAQPage structured data and the "existing tools" answer updated
  to match.
- Not claimed: two-way sync. The P6 page says field updates "sync back",
  the integrations overview says view only, so the visible fine print drops
  the old "not two-way schedule syncs" line and a review note asks Hoylu to
  confirm sync scope. The P6 page's "30%+" and "2x" figures are footnoted
  as estimates, not customer results, so they're left out.
- Copy only; styles.css and script.js unchanged (no ?v= bump).
- Checked: integrations section, its demo ask and the opened FAQ answer at
  1440×900 and 390×844 (readable, links fit, no clipping); wheel scroll
  through the whole page forward and back at both sizes, with and without
  reduced motion: no console errors, no horizontal overflow, back at the top
  with the hero intact. check-content passes.

## 2026-12-23 · Desktop platform tabs preview what's inside each one
Principle: content behind an unselected tab is easy to miss, so a tab label
should tell the reader what they'd find there (Nielsen Norman Group's tabs
guidance, "Tabs, Used Right"; the article and hoylu.com could not be fetched
this run, permission prompts unanswered, so nothing new is claimed). Phones
already stack all four capabilities (Dec 22); desktop and tablet visitors
still saw only "Plan together", "Coordinate execution" and "Understand
performance" as bare verbs, with pull plans, linked tasks and PPC hidden
until clicked.
- Now each vertical tab (wider than 960px) carries one short line drawn
  from its own panel copy: "Drawings, notes and decisions in one
  workspace", "Pull plans, look-aheads and weekly work plans", "Linked
  tasks, progress and constraints", "Automatic PPC and Project Insights".
  The line is aria-hidden so tab names stay short for screen readers (the
  visible label still starts the accessible name), and it's hidden at 960px
  and below, where the tabs run in a row.
- styles.css ?v=v5-37; script.js unchanged.
- Checked: platform section at 1440×900, 1280×720, 1024×768 (tab column
  fits beside the panel, no overflow), 900×800 (row tabs, preview hidden)
  and 390×844 (stacked panels unchanged); arrow-key tab switching still
  works. Keyboard walk at 1440×900: every focused control visible with an
  outline, none under the sticky header. Wheel scroll through the whole page
  forward and back at 1440×900 and 390×844, with and without reduced motion:
  no console errors, no horizontal overflow, back at the top with the hero
  intact. check-content passes.

## 2026-12-23 · FAQ answers "can the field team use it on a tablet or phone?"
Principle: objection handling at the point of decision (the Dec 21 FAQ
entries on adoption and security). The journey shows a framing lead marking
work done on a tablet (chapter 5) and trades reporting from the field
(chapter 4), but nothing said which devices Hoylu runs on, a standard
question from construction buyers whose supers and foremen live on phones
and iPads. Sources, both read this run: hoylu.com/app-downloads ("For
instant access, use Hoylu on any web browser. Use across all your devices
including Mac, iOS, Android, and Chromebook!", plus the Microsoft Teams app)
and the support Feature FAQ ("Currently, Hoylu supports Chrome, Edge, and
Safari browsers."). hoylu.com/meet still couldn't be fetched (permission
prompt unanswered), so demo length and format stay unstated.
- Now: a third FAQ question, right after "Will our superintendents and trade
  partners actually use it?": "Can our field team use it on a tablet or
  phone?" The answer says it runs in Chrome, Edge and Safari on iOS and
  Android phones and tablets, Mac, Windows and Chromebook, with nothing to
  install to get started and workspaces also opening inside Microsoft
  Teams, and links both sources. It claims no native mobile app, offline
  mode or pen support, since neither page mentions them.
- The same question and answer is added to the page's FAQPage structured
  data. Copy only; styles.css and script.js unchanged (no ?v= bump).
- Also tried this run: an axe-core audit (WCAG 2.1 AA plus best practice) at
  1440×900 and 390×844. It reported low contrast on the hero's "Built for",
  methods row and customer names only when run mid fade-in; run after the
  hero settles, it found no violations, so nothing to fix there.
- Checked: the new answer opened at 1440×900 and 390×844 (inside the
  column, readable, both links wrap cleanly); wheel scroll through the whole
  page forward and back at both sizes, with and without reduced motion: no
  console errors, no horizontal overflow, back at the top with the hero
  intact. check-content passes.

## 2026-12-23 · The "rain stops the pour" chapter carries Swinerton's result
Principle: proof placed where the doubt arises (the Dec 21 entry "Customer
proof inside the journey, where the doubt is", which put quotes in chapters
4 and 7). Chapter 6, where the plan breaks and the buyer wonders whether
Hoylu helps when things go wrong, had none. Source: the published headline of
hoylu.com's Swinerton story, "Swinerton's healthcare division sees schedule
gains and improved variance management with Hoylu", which V1, V2 and V4
already linked from this same chapter. hoylu.com could not be fetched this run
(permission prompt unanswered), so the line restates that headline and adds
nothing else.
- Now: under chapter 6's text, a note with the same left rule as the other
  journey proof: "Swinerton's healthcare division sees schedule gains and
  improved variance management with Hoylu." and "Read the story ↗" (opens
  the story in a new tab). It's styled as a note, not a quote, because it's
  Hoylu's headline, not a customer's words.
- On short phones (≤700px tall) chapter 6 hides its "In Hoylu:" line, as
  chapters 4 and 7 already do, so the card keeps its room. On touch screens
  the link gets the same 44px invisible hit area as the other proof links.
  styles.css ?v=v5-36; script.js unchanged.
- Checked: chapter 6 settled at 1440×900, 390×844 and 375×667 (card bottoms
  728/900, 823/844, 651/667; nothing clipped, note readable); stepped scroll
  through the whole page forward and back at 1440×900 and 390×844 with and
  without reduced motion, and at 375×667: no console errors, no horizontal
  overflow, hero intact on the way back. check-content passes.

## 2026-12-23 · The closing lede says what Hoylu does, not "move forward with confidence"
Principle: Nielsen Norman Group, "Concise, SCANNABLE, and Objective: How to
Write for the Web" (nngroup.com/articles/concise-scannable-and-objective-how-to-write-for-the-web):
readers trust and act on plain, objective statements over promotional
language. hoylu.com could not be fetched this run (permission prompt
unanswered), so the new line only restates what this page already says
(look-ahead and weekly work plans, one board, the master schedule stays).
- Before: the sentence under the page's last headline, right above its last
  demo button, was "Bring your teams together, coordinate the work and move
  your project forward with confidence.", which could describe any software
  and didn't follow on from the headline about the master schedule.
- Now: "Your trades plan the look-ahead and weekly commitments on one board,
  around your schedule." It answers the headline (the schedule says where
  you're going; this is how the field gets there) in the buyer's terms.
  Copy only; styles.css and script.js unchanged.
- Kept the button above the fold (the Dec 21 and Dec 22 closing entries):
  measured with the closing section under the header, the lede stays 2
  lines on desktop and 3 on phones; demo button bottom 847 of 900
  (1440×900), 687 of 720 (1280×720), 788 of 844 (390×844), 646 of 667
  (375×667), the same as before on phones. A longer first draft (naming P6,
  Microsoft Project and PPC) pushed the button below the fold on a 390×844
  phone, so it was cut.
- Housekeeping: removed six verification screenshots (d/m/t-chip2.png,
  d/m/t-hover.png, ~1.2 MB) that the previous run committed into
  public/hoyluv5/ by mistake; nothing linked to them.
- Checked: closing section screenshots at 1440×900 and 390×844 (also
  1280×720 and 375×667 measured); full-page wheel scroll forward and back at
  1440×900 and 390×844, with and without reduced motion: no console errors,
  no horizontal overflow, back at the top with the hero intact.
  check-content passes.

## 2026-12-22 · Each team card ends with its own demo ask
Principle: HubSpot's analysis of 330,000+ calls to action (HubSpot blog,
"Personalized calls to action perform 202% better than basic CTAs"): a
CTA matched to who the visitor is outperforms a generic one. The hero's
"Built for" chips send each role straight to its team card, so that card is
where a self-identified visitor decides. (hoylu.com could not be fetched
this run; this change adds no claims, only links to hoylu.com/meet, the
page every other demo button here uses.)
- Before: Solutions was the only main section with no demo ask. A visitor
  who tapped "Owners" in the hero landed on the owners card, whose only next
  step was "Hoylu for owners ↗", which leaves this page. The chip jump also
  parked the card's top edge under the sticky header, hiding the top of its
  highlight outline (desktop: card top at y=68, header bottom at 68).
- Now each of the four cards ends with an outlined "Request a demo ↗"
  button (screen readers hear "Request a demo for general contractors",
  "…for trade partners", etc.) beside or above its team-page link; outlined
  rather than filled so the four don't compete with the filled section
  CTAs. Team cards get a 24px scroll margin, so a chip lands with the whole
  highlighted card below the header (desktop card top y=92, phone y=108).
  styles.css ?v=v5-35; script.js unchanged.
- Checked: chip jump to General contractors at 1440×900, 800×900 and
  390×844 (outline fully visible, buttons readable, hover fills the button);
  full-page wheel scroll forward and back at 1440×900 and 390×844, with and
  without reduced motion: no console errors, no horizontal overflow, back
  at the top with the hero intact; page end inspected. check-content passes.

## 2026-12-22 · Phones see all four platform capabilities, not just the first
Fixes a problem seen this run. Principle: Nielsen Norman Group, "Tabs, Used
Right" (nngroup.com/articles/tabs-used-right): tabs suit content people
don't need to see together; content in an unselected tab is easy to miss.
On a phone the tabs also scroll out of view before the first panel ends.
(hoylu.com could not be fetched this run; this change adds no content.)
- Before: at 390px "One visual platform" showed four tab buttons in a 2×2
  grid, then panel 1 (copy plus a ~320px illustration), then Customers.
  When a phone reader finished panel 1 the tabs were a screen above, so
  "Plan together", "Coordinate execution" and "Understand performance" (3 of
  the 4 product value statements) were never seen unless the reader scrolled
  back up and tapped.
- Now, at 700px and narrower, script.js stacks all four panels and hides
  the tab list. Each panel opens with its number and name (new .show-kicker,
  e.g. "02 Plan together") and a divider. In the stack the panels drop their
  tabpanel role, so screen readers get plain headings; above 700px the tabs
  come back, showing the panel last chosen. Desktop and tablet look the
  same as before. The section is ~2,100px longer on a phone (1,089 → 3,176px).
  styles.css ?v=v5-34, script.js ?v=v5-14.
- Checked: platform section screenshots at 390×844 (all four panels, labels
  and illustration captions readable), 800×900 and 1440×900 (tabs
  unchanged); resized 1440 → 390 → 1440 with tab 3 chosen: stack, then tab 3
  back with its role; arrow keys still move between tabs. Full-page wheel
  scroll forward and back at 1440×900 and 390×844, with and without reduced
  motion: no console errors, no horizontal overflow, back at the top with
  the hero intact; page end inspected. check-content passes.

## 2026-12-22 · The hero's user count links to where hoylu.com states it
Principle: Stanford Web Credibility Project guideline 1
(credibility.stanford.edu/guidelines), "Make it easy to verify the accuracy
of the information on your site", and this page's own rule that every claim
is linked to its hoylu.com source. Source checked this run:
hoylu.com/about-us ("We are proud to enable our 130,000+ users to achieve
more."); hoylu.com/hoylu-for-construction uses the same figure ("Hear from
our 130,000+ users").
- Before: the hero's second proof point, "130,000+ users plan with Hoylu",
  was the only claim in the first screen with no source link; the Chandos
  result directly above it already linked to its story.
- Now it links to hoylu.com/about-us (new tab, announced to screen readers),
  styled like the Chandos line: muted text, white figure, blue ↗, white on
  hover. Wording unchanged apart from the arrow. styles.css ?v=v5-33.
- Checked at 1440×900 and 390×844, with and without reduced motion: hero
  screenshots (link sits in the first screen on desktop at y≈725, two lines,
  arrow at the end), hover turns it white. Full-page wheel scroll forward
  and back at all four combinations: no console errors, no horizontal
  overflow, back at the top with the hero intact; page end inspected.
  check-content passes.

## 2026-12-22 · FAQ questions show a caret, not a "+" that turns into an "x"
Principle: Nielsen Norman Group, "Accordion Icons: Which Signifiers Work
Best?" (nngroup.com/articles/accordion-icons, 136-person first-click study):
"Use a caret icon to designate an accordion, whether on desktop or mobile."
The caret was the only icon that clearly told people the content opens on
the same page; a plus did no better than no icon. (hoylu.com could not be
fetched this run; this change adds no content.)
- Before: each buying question in "Good to know before you start" ended in a
  22px "+" text glyph that rotated into an "x" when open (an x reads as
  "close" or "remove"). As a text glyph it sat above the centre of the
  question's first line on both desktop and phone.
- Now a border-drawn caret points down when closed and turns up when open,
  centred on the first line at any width; it whitens on hover. Same
  <details>/<summary> markup, so keyboard and screen-reader behaviour is
  unchanged; the caret has no text content, so nothing extra is announced
  (the old "+" / "" alt-text rule is gone with the glyph). Reduced motion
  drops the turn animation through the existing global rule.
  styles.css ?v=v5-32.
- Checked: FAQ with one answer open at 1440x900 and 390x844 (screenshots
  before and after). Full-page wheel scroll forward and back at both sizes,
  with and without reduced motion: no console errors, no horizontal
  overflow; journey chapter 6 and the page end inspected in screenshots.
  check-content passes.

## 2026-12-22 · Header links land on the section heading, not past it
Fixes a problem measured this run. Principle: WCAG 2.2 SC 2.4.11, Focus
Not Obscured (w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum),
on content landing hidden under a sticky header, and the plain rule that an
in-page link should take people to the content it names. (hoylu.com could not be
fetched this run; this change adds no content.)
- Before: customers, solutions, integrations and FAQ used content-visibility:
  auto with a 900px size guess. Their real desktop heights differ (897-1117px
  plus padding), and the smooth scroll aims at the guessed position, so at
  1440x900 "Resources" landed with the FAQ section 88px above the viewport:
  the heading half under the header and the first buying question ("Does
  Hoylu replace our master schedule?") cut off. A link to #contact
  overshot by 289px. The guess also made the phone scrollbar jump as
  sections (1455-1911px tall there) rendered.
- Now those sections render normally (one CSS rule removed, with a comment
  saying why). Measured layout cost on load: about 7ms more, LCP unchanged
  within noise. styles.css ?v=v5-31.
- Checked: Customers, Solutions and Resources from the header at 1280x720,
  1440x900 and 1920x1080 each land with the section top right under the
  header (68px; header bottom 69px); jumps to solutions, integrations, faq,
  contact at 1440 and 390 all land at the same offset (screenshot of the
  FAQ landing before and after). Full-page scroll forward and back at
  1440x900 and 390x844, with and without reduced motion: no console errors,
  no horizontal overflow, screenshots inspected. check-content passes.

## 2026-12-22 · Empty logo and badge slots move behind the review switch
Principle: Stanford Web Credibility Project guidelines
(credibility.stanford.edu/guidelines): "Design your site so it looks
professional (or is appropriate for your purpose)", and the same idea the two
earlier proof changes here used (a proof slot should say something, not
"Customer logo"). The page already has a footer "Show review notes" switch
for internal placeholders and approvals; these slots are exactly that kind
of note. (hoylu.com could not be fetched this run, so nothing new is claimed
from it; this change adds no content at all.)
- Before: visitors saw eight dashed tiles ("Customer logo" ×6, "Review
  badge" ×2) straight under the customers section's demo ask, and a dashed
  "Logo" box beside each of the eight tools in "Works with your tools". On a
  390px phone that is two rows of empty boxes at a conversion point and a
  column of placeholders through the key objection section. The badge tiles
  also hint at review-site ratings this page can't source.
- Now those slots carry .review-slot and are hidden unless "Show review
  notes" is on, like the other review notes. Visitors see the named results,
  quotes and tool names; reviewers switching the notes on still see every
  slot where approved logos would go, with the approval notes beside them.
  Without the boxes, each tool entry is name plus one line at full width.
  No markup removed. styles.css ?v=v5-30.
- Checked at 1440×900 and 390×844, with review notes off and on: 0 visible
  slots off, all 9 groups/boxes back on, layouts intact (screenshots of the
  customers ask and the integrations grid in both states). Full-page wheel
  scroll forward and back at both sizes, with and without reduced motion: no
  console errors, no horizontal overflow. axe-core (WCAG 2.2 AA + best
  practice) reports no violations at either size. check-content passes.
- Noticed, not changed: public/hoyluv5/s/focus-hero-390.png (157 KB) is a
  screenshot left by an earlier run and isn't referenced by the page.

## 2026-12-22 · Reduced motion on phones: hero text no longer scrolls over the drawing
Fixes the problem the previous run noted. Principle: WCAG 2.2 SC 2.3.3,
Animation from Interactions (w3.org/WAI/WCAG22/Understanding/animation-from-interactions)
asks that motion can be switched off, not that the layout falls apart when it
is; and SC 1.4.3 (contrast) is about text staying readable over what's
behind it. Same reasoning the phone chapter cards already use here: a fade
is not motion.
- Before: on a 390×844 phone with "reduce motion" on, the reduced-motion
  rule forced every hero line to full opacity, so the headline, proof lines,
  "Built for" chips and customer name tiles slid up over the pinned drawing
  and the stage row (headline letters across the building, tiles across the
  plot). Seen in screenshots at scroll 300 and 900.
- Now the hero lines fade out under the drawing's edge exactly as they do
  with motion on: script.js also writes each line's fade to a --line-fade
  property, and §15's phone reduced-motion block reads it (the !important
  opacity stays, so nothing animates; the value just follows scroll).
  Desktop and motion-on phones are unchanged. styles.css ?v=v5-29,
  script.js ?v=v5-13.
- Checked at 1440×900 and 390×844, each with and without reduced motion:
  scrolled the whole page forward and back, then back to the top. No console
  errors, no horizontal overflow, all hero lines at opacity 1 at the top;
  on the reduced-motion phone, screenshots at 300 and 600 now match the
  motion-on phone (faded lines gone, drawing clear). Focusing the faded demo
  button scrolls it back into full view. check-content passes.

## 2026-12-22 · The hero names its customers instead of six empty logo boxes
Sources: SaaS Hero, "Landing page trust signals"
(saashero.net/design/landing-page-design-trust-signals): "Position a
horizontal bar of several recognizable named customer logos" near the hero
CTA; Genesys Growth, "Component for B2B SaaS homepages"
(genesysgrowth.com/blog/component-for-b2b-saas-homepages): "Logo bars above
the fold showing recognizable customers". Same principle as the earlier
customers-section change: a proof slot should say something, not show
"Customer logo".
- Before: the hero's trust area ended in six dashed "Customer logo" tiles.
  They told a general contractor nothing and read as unfinished.
- Now the row reads "Read how they plan with Hoylu" over six named
  customers, each a link to its published story on hoylu.com: Chandos
  Construction, EllisDon, Walbridge, Swinerton, DAVIS Construction, AFRY
  (GC, trade and design voices). All six already appear on this page with
  those same story links; nothing new is claimed and no logos are drawn.
  Names stay as text until approved logo files exist; the customers
  section's tile row and its approval note are unchanged. styles.css
  ?v=v5-28 (new .name-tile rule; tiles 44px tall for touch).
- Checked at 1440×900, 390×844 and 390×844 with reduced motion: wheel-
  scrolled the whole page (journey included) forward and back, then looked
  at the row. No console errors, no horizontal overflow, no tile text
  overflowing (two-word names wrap to two lines inside the tile), row
  opacity 1 with reduced motion. check-content passes.
- Noticed, not changed: with reduced motion on a phone, the hero's lower
  text scrolls over the faded drawing (same before this change). A
  candidate for a later run.

## 2026-12-22 · Customer results lead; the logo row follows them
Source: Genesys Growth, "Designing customer logo walls"
(genesysgrowth.com/blog/designing-customer-logo-walls): "The most effective
logo walls connect to deeper case studies" and "showing logos near content
that relates to what those customers purchased or achieved". Same idea as
the 2026-12-21 hero change: the first screen of a proof section should show
specific signals, not empty boxes.
- Before: the customers section opened with eight placeholder tiles (six
  "Customer logo", two "Review badge") between the headline and the
  results. On a 390×844 phone they took two rows (106px) and pushed the
  Chandos "2 months" result about 130px down the section's first screen.
- Now the results (Chandos, EllisDon, Walbridge) come straight after the
  headline, and the tile row sits after the demo ask, directly above
  "Results and quotes as published on hoylu.com · All customer stories",
  so the logos, once real, sit beside the link to every story. Same tiles,
  words and links; nothing new claimed. styles.css ?v=v5-27 (the row's
  margin; index.html moves one list).
- Checked at 1440×900, 390×844 and 390×844 with reduced motion: wheel-
  scrolled the whole page (journey included) forward and back, then
  looked at the section's first screen and the tile row. No console
  errors, no horizontal overflow, no tile text overflowing, row visible
  (opacity 1) with reduced motion. check-content passes.
- Note: hoylu.com itself couldn't be fetched this run (the fetch needed an
  approval nobody was there to give), so no new hoylu.com claims were used.

## 2026-12-22 · Trajectory pass 9: clean-up
Pass 9 of TRAJECTORY.md, the last one. Principle 1 (remove before you add).
No outside source; nothing a visitor sees was meant to change, and the
checks below show it didn't.
- Drawing (scripts/hoyluv5-site.py UNSHOWN): three groups no chapter shows
  since pass 2 (one scene per chapter) are no longer drawn: the room pins
  (chapter 1's old rooms-and-tasks beat) and the four-formats board and its
  "Same tasks, any view" header (chapter 2's old pull-plan beat; the plan
  board is hidden in that chapter). Found by rendering all ten chapters at
  both sizes and listing parts that were never visible.
- script.js: the beat machinery is gone (BEATS, beatFor, showPart and its
  part counter, the --beats chapter heights); SCENES is one [scene, beat]
  per chapter and PHASES one phase per chapter; the unused beat-1 camera
  and stale comments (rain loops, scroll snapping, "lifts apart into its
  floors") are fixed. The cursor drag in every trade stays: pass 1 kept its
  one move, so it is not dead code. script.js ?v=v5-12.
- styles.css: rules for the never-shown beat 1 (data-sub="1"), the long-
  chapter sticky layout, the room pins and formats board, and four page
  sections earlier runs replaced (evidence cards, roles list, integrations
  tiles, screenshot placeholder, step "Learn more" links, .lede-2) are
  removed: none of their classes is in the page or the script any more.
  styles.css ?v=v5-26.
- Measured: page + CSS + JS 419,987 to 398,258 bytes (-5.2%), gzipped
  91,761 to 87,371 (-4.8%): index.html 268,034 to 258,879, styles.css
  102,551 to 92,269, script.js 49,402 to 47,110. LCP and scroll smoothness
  (2x CPU throttle, median of 3, journey scrolled at a steady pace): after
  252ms / 184ms LCP desktop / phone, 1.2% / 0.9% frames over 50ms; two
  before runs gave 228-292ms / 184-228ms and 1.3-1.6% / 0.9-1.4%. So no
  measurable change in speed: within run-to-run noise. The win is a page
  that's smaller and easier to edit.
- Checked: stepped all ten chapters forward then back at 1440×900,
  390×844 and 390×844 with reduced motion, old and new versions side by
  side. Stage state and labels identical at every step; screenshots
  pixel-identical apart from anti-aliasing, except the rain and every-
  trade frames on desktop, where the difference is animation timing (drops
  mid-fall, the dragged card a few px from its stop), compared by eye.
  Reduced-motion frames identical. No console errors, no horizontal
  overflow. Contact sheets of all ten chapters at both sizes look as
  before. check-content passes.

## 2026-12-22 · Trajectory pass 8: calmer camera
Pass 8 of TRAJECTORY.md. Principles 2 (one idea per chapter in the
picture) and 3 (motion only answers a scroll). No outside source; no copy,
drawing, CSS or claim changed.
- Before: the camera zoomed or panned on 8 of the 9 chapter changes on
  desktop and all 9 on phones, so even the three construction chapters
  (keep every trade moving, mark it done, rain stops the pour) each
  re-framed the same building.
- Now neighbouring chapters that tell one part of the story hold one
  frame (script.js SHARED_FRAMES / FRAME_OF_CHAPTER, keyed by chapter):
  chapters 4-6 share one site frame (trailer board, building, foreman)
  on desktop and phones, and chapters 7-8 share the look-ahead board
  frame on desktop, so the board turns into the reports without the
  camera moving. Phones keep their own 7 and 8 frames from pass 6 (six
  cards, then Insights alone). Only the drawing's one change moves.
  script.js ?v=v5-11.
- Measured, camera moves scrolling the whole journey down then back up:
  desktop 16 to 10, phone 18 to 14 (one way: 8 to 5, 9 to 7). Move
  speed unchanged (.8s desktop, .4s phones); shortening it further
  would make the remaining moves feel abrupt.
- Trade-off: on phones, mark it done is framed wider (the site frame
  rather than the close-up), but Level 2's green band and the tablet
  stay clearly the subject; at 1440×900 the Insights board in reporting
  is a little smaller and still readable (state names and "Why work
  slipped" at full size).
- Checked: before/after contact sheets of all ten chapters at 1440×900,
  390×844 and 390×844 with reduced motion; full-size reporting (desktop)
  and mark it done (phone). Stepped every chapter forward and back at
  each size: no console errors, no horizontal overflow. check-content
  passes.

## 2026-12-22 · Trajectory pass 7: one board style
Pass 7 of TRAJECTORY.md. Principles 1 (remove before you add) and 4
(phones first). No outside source; chapter copy unchanged, only words
inside the illustrations.
- Before: the boards used three card looks and many micro-labels. Task
  cards (every trade, reporting, and the platform stand-ins) had a trade
  tab ("Fram", 7 units), a bold title (9) and a detail line ("3 days · 6
  crew", 6.5). Insights repeated its 78% in the header ("Tasks 24 PPC
  78%") and put counts beside the legend. The handover board had five
  white issue cards with a left stripe, an 8-unit title and a grey
  placeholder bar; "Elevator inspection" ran past its card.
- Now every card is one style: a tinted block, one bold title, status
  along the bottom. Task cards keep only the title, at 10.5 (was 9), and
  their status notch. Insights keeps the donut, the four state names (9,
  was 8) and why work slipped. The handover board shows three issues
  (Fire alarm test, Commissioning, Lift inspection) on taller cards with
  a 10-unit title and a bottom status stripe that turns green in Done.
  scripts/hoyluv5-site.py does this (simplify_cards, simplify_insights, a
  V5 layer_kanban); V1/V2 scripts untouched. No CSS or JS change.
- Measured: page 275,775 to 268,034 bytes. In the browser every card
  title fits its card (widest: Commissioning 81.4 of 94 units). At
  390×844 the every-trade card titles now render about 10.8px (were
  9.7px) and the Insights state names show (were hidden as too small).
  The workspace board (chapters 2-3) is unchanged: its views already
  hold blocks without words, and the view names carry "same tasks,
  every view".
- Checked: before/after contact sheets of all ten chapters at 1440×900
  and 390×844; full-size reporting, handover and every trade at both
  sizes; the three platform stand-ins (plan, coordinate, insight).
  Stepped every chapter forward and back at 1440×900 and 390×844, and
  wheel-scrolled the whole page down and up at 1440×900 and at 390×844
  with reduced motion: no console errors, no horizontal overflow.
  check-content passes.

## 2026-12-22 · Trajectory pass 6: phone framing
Pass 6 of TRAJECTORY.md. Principle 4 (phones first: if a detail can't be
read at 390×844, cut it or zoom in). No outside source; no copy changed,
desktop unchanged.
- Measured before, 390×844 (the drawing box is 390×249px): the smallest
  word shown in the drawing was 3.5px (hero, construction, rain: "The
  plan" on the trailer board), 4.5px (schematic: bidder names), 6px
  (detailed design: weekday letters), 3.9px (every trade: 29 words, all
  under 10px), 5.2px (reporting: 37 of 38 under 10px) and 3.3px
  (handover: the issue board).
- Now script.js measures each drawing word's size once, and whenever the
  camera moves on a phone hides any word that would land under 9.5px
  (.too-small; a cursor's name pill goes with its name). The boards read
  as shapes instead of grey specks. Three phone frames close in on the
  chapter's one subject: schematic design on the tender package and its
  bidders, every trade on the six cards (titles 9.7px), reporting on
  Insights alone (78%, "Why work slipped"; the task cards are hidden
  there on phones). Desktop hides nothing. styles.css ?v=v5-25,
  script.js ?v=v5-10.
- After, 390×844: smallest word shown per chapter is none (hero, pre-
  design, construction, mark it done, rain, handover), 10.2px (tender
  package), 10.3px (workspace title), 9.7px (card titles), 9.7px (Why work
  slipped). At 375×667 the box is shorter, so the card titles drop out too.
- Checked: contact sheets of all ten chapters at 1440×900, 390×844 and
  390×844 with reduced motion, and the three reframed chapters at full
  size. Scrolled every chapter forward and back at 390×844 (same words
  hidden both ways), plus 375×667 and 1440×900 (no words hidden): no
  console errors, no horizontal overflow. check-content passes.

## 2026-12-22 · Trajectory pass 5: a quieter cast
Pass 5 of TRAJECTORY.md. Principle 1 (remove before you add) and 2 (one
idea per chapter in the picture). No outside source; no words changed.
- Before: the site carried props no chapter's story uses. A second tower
  crane, Hoylu's track loader and excavator, a flatbed truck and two
  people standing by the trailer (project manager and superintendent).
  Chapters 1-2 hid them, and chapters 3-5 faded them to 30% so they
  wouldn't compete. In the hero and the construction chapter they shared
  the frame with the plan board and the crews, and the loader and
  excavator pulled in a 76 KB img/machines.svg of their own.
- Now scripts/hoyluv5-site.py drops them (QUIET) from V2's drawing. What
  stays has a job: one crane (the site), the building, the trailer and
  its plan board (hero, construction), the foreman (mark it done, rain),
  the next crew (mark it done), the mixer and the pour crew (rain stops
  the pour). img/machines.svg is deleted and no longer generated; the CSS
  rules that hid or faded the removed groups are trimmed.
  styles.css ?v=v5-24.
- Measured: inline drawing 143,969 to 135,362 bytes (2,001 to 1,886
  elements); with machines.svg the drawing was 220,109 bytes, now
  135,362 (38% smaller; 46.6 KB to 26.0 KB gzipped, 44%). The
  trajectory's 30% target counts the whole drawing; the inline SVG alone
  is 6% smaller, so pass 9 still has bytes to find.
- Checked: before/after contact sheets of all ten chapters at 1440×900
  and 390×844; hero, construction, mark it done, rain, every trade and
  reporting compared side by side (same scenes, fewer props, nothing
  else moved). Scrolled every chapter forward and back at 1440×900,
  390×844 and 390×844 with reduced motion: no console errors, no
  horizontal overflow, each chapter showed the same scene both ways, and
  no request for machines.svg. check-content passes.

## 2026-12-22 · Trajectory pass 4: one label per chapter, no hover tips
Pass 4 of TRAJECTORY.md. Same principle (one idea per chapter in the
picture; the words carry the rest). No outside source; chapter text
unchanged, only drawing labels removed.
- Before: desktop labels per chapter after pass 2: pre-design 2, schematic
  design 2, mark it done 3, rain 2, handover 2 (plus labels for beats no
  chapter shows any more), and detailed design none. Hovering the drawing
  with a mouse lit up 25 named parts (crane, mixer truck, loader…) with a
  tooltip each, a second layer of explanation on top of the labels.
- Now each chapter's drawing carries at most one label, naming what
  changed: Concept sketches · Tender: one package, every bidder (now blue,
  the chapter's tone; was yellow) · Detailed design model (moved to the
  scene detailed design shows, so it is no longer unlabelled) · The plan,
  in the site trailer (hero, construction) · Level 2 ready · Weather logged
  · Trades collide here · none on reporting · One handover plan. Dropped:
  Site boundary, Floor plans align, Level 2 floor plan, Schematic massing,
  GC bid, Marked done, Next crew moves in, Pour stopped, Final inspections,
  Issues move to Done, Owner and GC walk it through. The hover tips
  (TIPS, their script and CSS) are gone. Phones never showed either.
  styles.css ?v=v5-23, script.js ?v=v5-9.
- Checked at 1440×900: labels shown per chapter, scrolled in order, are
  exactly the list above; no tooltip element exists after hovering the
  drawing; screenshots of chapters 1, 2, 3, 5, 6 and 9. Nothing is still
  moving 6s after any chapter (pass 1 check) and the stage holds still
  (pass 2 check), at 1440×900 and 390×844. Wheel-scrolled the whole page
  forward and back at 1440×900, 390×844 (with and without reduced motion)
  and 375×667: no console errors, no horizontal overflow, axe reports no
  violations. check-content passes.

## 2026-12-22 · Trajectory pass 3: one row of stages above the drawing
Pass 3 of TRAJECTORY.md (one position cue). Same principle as passes 1-2:
remove what doesn't carry the chapter. No outside source; no copy changed.
- Before: above the drawing, a row of two dashed chips (Tender, GC bid)
  sat over the five-stage lifecycle rail. After pass 2 only "Tender" ever
  lit (schematic design), and the GC bid step it pointed at is no longer
  shown; at 390px the chips were 7.5px text.
- The chip row is gone (index.html, its CSS, and the branch half of
  PHASES in script.js). The rail is now one row: Pre-design, Schematic
  design, Detailed design, Construction, Client handover. On phones the
  drawing starts 6px higher and is 6px taller (top 34px; was 40px). The
  desktop chapter dots stay: they are the journey's navigation (links
  with names), while the rail is decorative. styles.css ?v=v5-22,
  script.js ?v=v5-8.
- Checked: rail and drawing boxes measured at 1440×900, 390×844 and
  375×667 (rail 14-44px on desktop, 4-30px on phones, drawing from 34px on
  phones, no overlap); screenshots of the rail in the hero and schematic
  design at all three sizes. Wheel-scrolled the whole page forward and
  back at 1440×900, 390×844 (with and without reduced motion) and
  375×667: no console errors, no horizontal overflow, axe reports no
  violations; the stage still holds still in every chapter (pass 2
  check). check-content passes.

## 2026-12-22 · Trajectory pass 2: one picture per chapter
Pass 2 of TRAJECTORY.md. Source: the same WCAG 2.2.2 reasoning as pass 1
(the picture changed by itself 2.4s after you arrived, while you were
reading), and the trajectory's rule of one idea per chapter in the picture.
- Measured before: schematic design, detailed design and client handover
  each showed two scenes in turn (PART_MS, 2.4s apart) when you scrolled
  in from above, and only the second when you came back from below, so the
  same chapter looked different depending on direction. The stage's
  data-sub and the lifecycle rail's branch changed with no scroll.
- Each now shows the one scene that carries its words: schematic design,
  the massing model with the planning board and the tender package
  (dropped: floor plans lifting into place); detailed design, the design
  model beside the full planning board (dropped: the GC bid step and its
  "GC bid" rail chip lighting up); handover, issues done and the owner and
  GC walking the building (dropped: inspections moving across the board).
  PART_MS and its timers are gone; showChapter is one line. No words
  changed. script.js ?v=v5-7.
- Checked: at 1440×900 and 390×844 (with and without reduced motion) the
  stage's data-step/data-sub and the rail held still for 3.5s in every
  chapter, and each chapter showed the same scene scrolling forward and
  back (fwd and back logs match). Contact sheets of chapters 1-4, 8 and 9
  at both sizes. Wheel-scrolled the whole page forward and back at
  1440×900, 390×844 (with and without reduced motion) and 375×667: no
  console errors, no horizontal overflow, axe reports no violations.
  check-content passes.

## 2026-12-22 · Trajectory pass 1: the drawing holds still once a chapter settles
Asked by Lauren: change and simplify the journey's animated illustration over
several passes. The plan is TRAJECTORY.md (audit, end state, nine passes);
this is pass 1. Source: W3C, WCAG 2.2 success criterion 2.2.2 "Pause, stop,
hide": motion that starts automatically, lasts more than five seconds and
sits beside other content needs a way to pause it, unless it is essential.
None of this motion is essential, so it now stops by itself.
- Measured before (document.getAnimations() and the cursors' transforms, 6s
  after arriving at each chapter, 1440×900 and 390×844): the background
  hexagons drifted on every chapter; the tender lines flowed in chapters
  2-3; 120 rain drops (40 on phones) looped in chapter 6; and on desktop the
  three trade cursors kept dragging cards in chapter 7 for as long as you
  read.
- Now: the hexagons sit still; the tender lines flow once; each rain drop
  falls twice, then the slanted drops hold still under the clouds; the
  project manager's one drag settles the order and the cursors stop (the
  endless "collaborate" loop and its drag helper are gone); the pulse from
  the foreman's tablet runs twice on every screen (was four times on
  desktop). After: nothing but the scroll-linked progress bar is running 6s
  after any chapter arrives, at both sizes. styles.css ?v=v5-21,
  script.js ?v=v5-6.
- Checked: contact sheets of all ten chapters at 1440×900 and 390×844
  after settling (rain and settle-the-order chapters read as before, just
  still); wheel-scrolled the whole page forward and back at 1440×900,
  390×844 (with and without reduced motion) and 375×667: no console
  errors, no horizontal overflow, axe reports no violations, Shift+Tab
  order as in the previous entry. check-content passes.

## 2026-12-22 · Phones keep the headline, chapters and demo button in reach
Sources: W3C, WCAG 2.2 success criteria 1.3.1 "Info and relationships",
2.1.1 "Keyboard" and 2.4.3 "Focus order", and 1.4.10 "Reflow" (content at
320 CSS px, which is the phone layout this page also serves to zoomed
desktop browsers); Deque axe-core 4 rule "page-has-heading-one". From the
specs and rule as published; this run could not fetch web pages (hoylu.com
/meet and /getting-started permission prompts unanswered), so no new Hoylu
facts and no copy changed.
- Measured before (axe-core 4 after scrolling the page, Playwright ARIA
  snapshot and Shift+Tab from the chapter 7 quote link): at 390×844 and
  375×667, with or without reduced motion, the phone scroll fade set
  visibility: hidden on every hero line and chapter card it had faded. That
  removed the h1, the hero "Request a demo", the Chandos proof and the
  chapter 1-7 headings and quote links from screen readers and the Tab
  order once a visitor had scrolled past them: axe flagged "page must have
  a level-one heading", the snapshot listed 17 headings instead of 26, the
  chapter 7 "Read the story" link couldn't take focus at all, and Shift+Tab
  went straight from the footer area back to the header, never reaching the
  journey or the hero demo button. Desktop (1440×900) was unaffected.
- The fade now sets pointer-events: none instead (the only reason given
  for hiding was "invisible links can't be tapped"), so faded words still
  can't be tapped over the drawing but stay in the reading and Tab order.
  When keyboard or switch focus lands in a faded hero line or chapter card,
  script.js scrolls to where it is fully shown: the hero line just below
  the drawing, a chapter card at the start of its chapter. Looks the same
  as before. script.js ?v=v5-5.
- Checked: wheel-scrolled the whole page forward and back at 1440×900,
  390×844 (with and without reduced motion) and 375×667: no console errors,
  no horizontal overflow; axe reports no violations at any size; 26
  headings with the h1 present on phones; Shift+Tab from chapter 7 reaches
  chapter 4's quote link, the hero chips, proof, "Follow a project" and
  "Request a demo", every stop on screen at full or near-full (≥0.96)
  opacity. No faded (opacity < 0.02) element takes taps (hit-tested a grid
  over chapter 8). Screenshots of the phone journey forward and back,
  reduced motion, the focused hero demo button at 390×844 and desktop
  chapter 5 show no visual change. check-content passes.

## 2026-12-22 · The headline and demo button are there from the first frame
Source: Philip Walton and Barry Pollard, "Largest Contentful Paint (LCP)"
and "Optimize Largest Contentful Paint" (web.dev): a good LCP is 2.5s or
less, and time spent between the resource being ready and the element
rendering ("element render delay") is part of it; elements at opacity 0
aren't counted until they show. Cited from the articles as published; this
run could not fetch web pages (hoylu.com/meet and /pricing permission
prompts unanswered), so no new Hoylu facts and no copy changed.
- Measured before (local server, three loads each): every line of the hero
  faded in on load, so the headline, subhead and "Request a demo" sat at
  opacity 0 for the first ~0.9-1.1s. First paint came at 110-210ms, but the
  headline (the page's largest paint) only registered at 1.11-1.21s, and
  the demo button was fully visible at 1.0-1.1s (1.15-1.27s for the
  headline at 4× CPU throttling on a 390×844 phone). On a real network that
  second is added on top of the page's download time.
- The eyebrow, headline, subhead and demo-button row now paint immediately;
  only the supporting lines below them (Chandos proof, "Built for", methods,
  logo placeholders, skip link) keep the staggered rise-in. After: largest
  paint equals first paint, 130-190ms at 1440×900 and 390×844, 200-225ms at
  4× throttling; the demo button is visible in the first frame. The phone
  hero lines still fade as they slide under the drawing (their scroll
  opacity no longer waits for an animation to end). styles.css ?v=v5-20.
- Checked: screenshots 150ms after load and once settled at 1440×900,
  390×844 (with and without reduced motion) and 375×667 show the full
  headline, subhead and demo button, nothing clipped; wheel-scrolled the
  whole page forward and back at each size: no console errors, no
  horizontal overflow, and all hero lines back at full opacity at the top.
  The headline fades out at 400px of scroll on phones as before, and stays
  put with reduced motion. check-content passes.

## 2026-12-22 · The header shows which section you're in
Sources: W3C, WCAG 2.2 success criterion 2.4.8 "Location" (information about
the user's location within a set of pages is available) and WAI-ARIA 1.2,
aria-current="location" (marks the current item in a set of links). Both from
the specs as published; this run could not fetch web pages (hoylu.com and
nngroup.com permission prompts unanswered), so no new Hoylu facts and no
copy changed.
- Measured before: the page is 13,991px tall at 1440×900 and 15,820px at
  390×844, and the sticky header's Platform · Customers · Solutions ·
  Resources links looked identical wherever you were. Nothing told a visitor
  which part of the page they were in, or that "Resources" means the FAQ.
- script.js now marks the header link for the section holding a line a third
  of the way down the screen (below the header) with aria-current="location".
  On desktop the hover underline stays drawn and the label turns soft blue;
  in the phone menu the label turns soft blue with a 3px blue bar on its
  left. The journey, integrations and closing sections have no header link,
  so nothing is marked there. Scroll-driven, once per frame, passive
  listener. styles.css ?v=v5-19, script.js ?v=v5-4.
- Checked: wheel-scrolled the whole page forward and back at 1440×900,
  390×844 (with and without reduced motion) and 375×667, logging the marked
  link: forward "none > Platform > Customers > Solutions > none (integrations)
  > Resources", and the same in reverse; no console errors, no horizontal
  overflow. Screenshots of the desktop header in the FAQ (Resources
  underlined) and of the opened phone menu in Solutions and in the FAQ (with
  and without reduced motion) show the right link marked and nothing
  clipped. Nav clicks to Customers and Resources land with that link
  marked at 390 and 1440. check-content passes.

## 2026-12-22 · Screen readers hear that hoylu.com links open a new tab
Source: W3C, "G201: Giving users advanced warning when opening a new window"
(WCAG 2.2 Techniques, w3.org/WAI/WCAG22/Techniques/general/G201, updated
May 18 2026): opening a new tab "can be disorienting for people who have
difficulty perceiving visual content" if they aren't warned, and the test
asks for both "a warning spoken in assistive technology" and "a visual
warning/indication". No Hoylu copy changed, so no new Hoylu facts.
- Measured before: all 55 links on the page open hoylu.com (or its login,
  help center and status pages) in a new tab, including all seven "Request a
  demo" buttons. Each shows a ↗ (the visual warning), but the ↗ is
  aria-hidden, so a screen reader announced "Request a demo, link" and gave
  no warning before the visitor left the concept and lost the back button.
- Each of those links now ends with visually hidden text, " (opens in a new
  tab)", after the ↗ (new .sr-only class in styles.css). The accessible
  names read e.g. "Request a demo (opens in a new tab)"; the visible label
  still starts the name, so voice control by the visible words still works.
  styles.css ?v=v5-18.
- Checked: wheel-scrolled the whole page forward and back at 1440×900,
  390×844 (with and without reduced motion) and 375×667 against the previous
  version: no console errors, no horizontal overflow, and all 55 links have
  the same size as before (nothing visible moved). Playwright's ARIA snapshot
  lists 46 links with the warning at 1440×900 (the other 9 are in closed FAQ
  answers or hidden platform tabs, so not in the tree until opened).
  Screenshots of the hero (1440×900), customers (390×844) and closing scene
  (390×844, reduced motion) show no stray text. check-content passes.

## 2026-12-22 · The closing demo button is back above the fold
Source: Therese Fessenden, "Scrolling and attention" (Nielsen Norman Group,
Apr 15 2018, nngroup.com/articles/scrolling-and-attention): a "sharp
decrease in attention following the fold" and "Keep major CTAs above the
fold" (the same source the Dec 21 closing-scene entry used). That entry's
fit no longer holds, so this fixes a measurable regression rather than
undoing it. hoylu.com could not be fetched this run (permission prompt
unanswered), so no new Hoylu facts; no copy changed.
- Measured before, with the closing section scrolled in below the sticky
  header (where the nav and in-page links land it): "Request a demo" ended
  at 869 of 844 on a 390×844 phone (cut off), 810 of 667 at 375×667, and 896
  of 900 at 1440×900 (touching the fold). The drawing's budget
  (100svh − 570px) didn't reserve enough for the 5-line phone headline and
  the section's 12vh top padding.
- Top padding is now clamp(40px, 7svh, 140px) (bottom unchanged); the
  building's width is min(520px, 90%, max(180px, 100svh − 610px)); on
  phones 700px tall or shorter the closing Hoylu mark is hidden (the header
  already shows the logo). Button bottom after: 788 of 844 (390×844), 646
  of 667 (375×667), 813 of 900 (1440×900), 657 of 720 (1280×720), 1036 of
  1080 (1920×1080). styles.css ?v=v5-17.
- Checked: wheel-scrolled the whole page forward and back at 1440×900,
  1280×720, 1920×1080, 390×844 (with and without reduced motion) and
  375×667, with screenshots of the closing section at 1440×900, 390×844 and
  375×667 and of the FAQ-to-closing hand-over at 1440×900 and 390×844: no
  console errors, no horizontal overflow, nothing clipped. axe-core reports
  no violations at 1440×900 or 390×844. check-content passes.

## 2026-12-22 · Team cards use the full phone width
Source: Edward Scott, "Readability: the optimal line length" (Baymard
Institute, May 10 2022, baymard.com/blog/line-length-readability): "if a
line is too short the eye will have to travel back too often, breaking the
reader's rhythm"; the optimal body line is 50-75 characters. No Hoylu copy
changed, so no new Hoylu facts.
- Measured before (Solutions section): at 390×844 and 375×667 each team card
  kept its drawing in a 120px left column for the whole card, so the
  description, customer quote and links ran in a 206px (191px at 375) column
  of about 23 characters a line. The four cards were 1,711px tall at 390.
- On phones (≤480px) the drawing now sits beside the team name only, and the
  description, quote and links span the card: 342px wide, about 39
  characters a line, and the list is 1,555px tall (156px less scrolling).
  The text wrapper becomes display: contents so its children join the card
  grid; markup and reading order are unchanged. Tablets (600px, already ~47
  characters) and desktop are unchanged (measured the same before and
  after). styles.css ?v=v5-16.
- Checked: wheel-scrolled the whole page forward and back at 1440×900,
  600×900, 390×844 (with and without reduced motion) and 375×667, with
  screenshots of the Solutions cards at each phone size: no console errors,
  no horizontal overflow, nothing clipped or overlapping. check-content
  passes.

## 2026-12-22 · Every product moment in the journey names the feature behind it
Source: Jakob Nielsen, "10 usability heuristics for user interface design"
(Nielsen Norman Group, nngroup.com/articles/ten-usability-heuristics),
heuristic 4, consistency and standards: people shouldn't have to wonder
whether different situations mean the same thing. hoylu.com could not be
fetched this run (permission prompt unanswered), so no new Hoylu facts: each
new line only names features the page already describes.
- Measured before: five of the nine journey chapters (1-4 and 9) end with an
  "In Hoylu: …" line naming the features behind the scene. The four chapters
  where the product does the most visible work (5 mark it done, 6 rain stops
  the pour, 7 settle the order, 8 clear reporting) had none, so the story's
  strongest moments didn't hand a visitor the words to ask for in a demo.
- Added the line to those four, in the same style: 5 "status updates from
  the field · linked tasks"; 6 "variance reasons · linked tasks"; 7 "linked
  tasks · look-ahead · pull planning" (not "predecessor links", which the
  Walbridge quote right below already says); 8 "Project Insights · percent
  plan complete (PPC) · variance reasons".
- On short phones (≤960px wide and ≤700px tall) chapter 7's line is hidden,
  like chapter 4's, so the customer quote keeps its room. styles.css
  ?v=v5-15.
- Checked: wheel-scrolled the journey forward and back at 1440×900, 390×844
  (with and without reduced motion) and 375×667, with screenshots of
  chapters 4-8 at each: the active card fits on screen at every size (lowest
  card bottom 840 of 844 at 390×844, ch7), no console errors, no horizontal
  overflow, nothing clipped. check-content passes.

## 2026-12-22 · The FAQ leads with the buying questions
Source: Susan Farrell, "FAQs still deliver great value" (Nielsen Norman
Group, Dec 21 2014, nngroup.com/articles/faqs-deliver-value): "Questions
should echo the real concerns people contact you about", people should "be
able to rule out most of the topics quickly", and prospects ask "Can I
dismiss all my concerns before spending money?" hoylu.com could not be
fetched this run (permission prompt unanswered), so no new Hoylu facts:
every question and answer is unchanged apart from one link.
- Measured before (390×844, FAQ scrolled in under the header): the list
  opened with "What is Hoylu?" and "Who is Hoylu designed for?", which the
  hero, journey and Solutions section have already answered by this point.
  The questions a buyer has just before asking for a demo came late: pricing
  8th (bottom at y=1,039) and security 9th (y=1,109), both a scroll below
  the fold; integrations 10th.
- New order: replace our master schedule? · will our team use it? · pricing
  · security · existing tools · planning methods · planning views · PPC ·
  what is Hoylu? · who is it for? At 390×844 the first five (all the buying
  objections) are now on the first screen: pricing at y=604, security 674,
  tools 772. At 375×667 pricing and security still fit (584, 654). The
  FAQPage structured data follows the same order.
- The integrations answer said "See the integrations page for current
  details" with no link. It now ends with an "All integrations ↗" link to
  hoylu.com/integrations, the same style as the other answers' links.
- Checked: FAQ screenshots at 1440×900, 390×844 (with and without reduced
  motion) and 375×667, and the opened integrations answer with its link at
  390×844; wheel-scrolled the whole page forward and back at each: no
  console errors, no horizontal overflow, nothing clipped. check-content
  passes. HTML only, so ?v= stays.

## 2026-12-22 · A demo ask right after the "keep your master schedule" answer
Source: Oli Gardner, "Where's the best place to put your CTA? [Case study]"
(Unbounce, Feb 3 2013, updated Jan 2023,
unbounce.com/conversion-rate-optimization/landing-page-cta-placement/): a
call to action "completes the story at the point where your visitor has been
convinced". hoylu.com could not be fetched this run (permission prompt
unanswered), so no new Hoylu facts: the new copy repeats the closing
section's own "Bring your schedule" demo-prep line.
- Measured before (1440×900): the integrations section answers the biggest
  general-contractor objection (we already run P6 or Microsoft Project),
  then its only way on was the off-site "All integrations" link. The next
  in-page demo button was in the closing section, about 2,300px (2.5
  screens) past the end of the integrations list; the previous one was
  above, after the customer proof.
- Added one demo ask between the integration groups and the fine print,
  reusing the customer-proof CTA panel (no new CSS): "Running Primavera P6
  or Microsoft Project? Bring your schedule to a demo and see how the field
  plan sits around it." with the same "Request a demo" button and
  destination (hoylu.com/meet) as every other demo ask. The fine print and
  "All integrations" link stay below it.
- Checked: screenshots of the new panel at 1440×900 (text left, button
  right), 390×844 with and without reduced motion and 375×667 (button
  under the text, 224×48px target); wheel-scrolled the whole page forward
  and back at each: no console errors, no horizontal overflow, nothing
  clipped. check-content passes. HTML only, so ?v= stays.

## 2026-12-22 · Phones see the FAQ answers before the resource links
Source: Jakob Nielsen, "Defer secondary content when writing for mobile
users" (Nielsen Norman Group, Jul 31 2011,
nngroup.com/articles/defer-secondary-content-for-mobile): "The first screen
users see should be ruthlessly focused on the minimum information needed to
communicate your top point", deferring secondary information. hoylu.com was
not needed for this change; no new Hoylu facts.
- Measured before: at 390×844, with the FAQ scrolled in under the header
  (as the "Resources" nav link lands it), the four off-site links (Help
  center, Customer stories, Videos, Blog) filled the first screen and the
  first question started at y≈540, with only three-and-a-half questions
  visible. The section's job there is objection handling before the closing
  demo ask, and the first thing offered was four ways to leave the page.
- The resource list now follows the questions in the HTML, so on phones and
  narrow tablets (≤960px) the first question sits right under the heading
  (y=313 at 390×844, 293 at 375×667) and the links come after the last
  answer. Above 960px a grid placement puts the links back in the left
  column under the heading: the desktop layout is unchanged (links at the
  same 168,378 position at 1440×900). Moved in the source, not with CSS
  `order`, so reading and focus order match what is shown (WCAG 2.2 1.3.2,
  2.4.3). The list gets aria-label "More resources". Copy unchanged.
- Checked: FAQ screenshots at 1440×900, 1024×768, 960×800, 390×844 (with and
  without reduced motion) and 375×667; wheel-scrolled the whole page forward
  and back at each: no console errors, no horizontal overflow, nothing
  clipped. axe-core at 1440 and 390, before and after the change,
  reported no violations. check-content passes. styles.css ?v=v5-14.

## 2026-12-21 · The closing scene and its demo button fit one screen
Sources: Nielsen Norman Group, "Scrolling and attention" (Therese Fessenden,
Apr 15 2018, nngroup.com/articles/scrolling-and-attention): a "sharp decrease
in attention following the fold", and under Implications "Keep major CTAs
above the fold". The same rule holds within a section once a visitor arrives
at it. hoylu.com could not be fetched this run, so no new Hoylu facts.
- Measured before: at 1440×900, with the closing section scrolled in under
  the header, the finished building (508px tall) and the Hoylu mark (111px)
  filled the screen; the headline met the fold and "Request a demo" sat about
  160px below it. The page's last and strongest ask came a scroll after its
  payoff image. Same at 1280×720 and 1366×768, by more.
- The building and the mark now size to the viewport height (building
  width min(520px, 90%, 100svh − 570px), floor 240px; mark 8svh, 56-112px).
  With the section scrolled in, building, headline, lede and demo button are
  now on screen together: button bottom at 796 of 900 (1440×900), 674 of 720
  (1280×720), 751 of 844 (390×844). 1920×1080 keeps a near full-size drawing.
  On a 375×667 phone the button still starts at the fold (666px), 50px higher
  than before. CSS only; copy unchanged.
- Checked: screenshots of the closing section at 1440×900 (with and without
  reduced motion), 1280×720, 390×844 (reduced motion) and 375×667; wheel-
  scrolled the whole page forward and back at each: no console errors, no
  horizontal overflow, nothing clipped. check-content passes.
  styles.css ?v=v5-13.

## 2026-12-21 · The hero's second link starts the story instead of skipping it
Sources: Nielsen Norman Group, "'Learn more' links: you can do better"
(nngroup.com/articles/learn-more-links) and "Better link labels: the 4 Ss for
encouraging clicks" (nngroup.com/articles/better-link-labels): a link label
should say specifically what the click gets you; W3C, WCAG 2.2 2.4.4 "Link
purpose (in context)". hoylu.com could not be fetched this run, so this
change adds no new Hoylu facts.
- The hero's secondary link read "Explore Hoylu ↓" and jumped to #platform,
  past the nine-chapter project journey directly below it: the page's main
  story. With "Skip the project journey" also pointing at #platform, both hero
  links led away from the journey and neither told a visitor it was there.
- It now reads "Follow a project ↓" and goes to chapter 1 (#journey), the same
  target as the chapter picker's first dot. It echoes the lede ("from the
  first sketch to final handover") and the journey's closing line ("That's
  one project, first sketch to handover"), and the skip link remains for
  anyone who wants to go straight to the platform. Copy only; "Follow one
  project" was tried first but wrapped under the demo button at 1440px and
  pushed the hero proof down 62px, so the shorter label keeps the layout
  exactly as it was.
- Checked: hero screenshots at 1440×900 and 390×844 (link on the button's row
  on desktop, below the full-width button on phones, as before; 177×44px
  target). Clicking it lands chapter 1 with its drawing at 1440×900, 390×844
  (with and without reduced motion) and 375×667; then wheel-scrolled the whole
  journey forward and back at each: no console errors, no horizontal
  overflow. check-content passes. No CSS or JS changed, so ?v= stays.
- Not reproduced: last run's note about chapter 4's label over the look-ahead
  board on a 375×667 phone. Sampled chapter 4 across its pinned track there
  and the label sat clear of the drawing; leaving it for a closer look.

## 2026-12-21 · Phone chapters hand over cleanly instead of sliding over the drawing
Sources: the previous run's "seen, not fixed" note (chapter 4's drawing showing
through the "Keep every trade" headline on a 390px phone); W3C, WCAG 2.2
1.4.3 "Contrast (minimum)" (text over a busy image has no reliable contrast);
V5's own hero, whose lines already fade as they slide up under the drawing.
- Measured at 390×844 with touch emulation: when a chapter's scroll track ends,
  its pinned card scrolls up with full opacity and stays the "active" chapter
  for about 300px of scrolling, so the headline, the Chandos and Walbridge
  quotes and their "Read the story" links sat over the building and the
  coloured plan board (no backdrop there), while the next chapter waited
  below in grey. Every chapter did this; the ones with quotes were worst.
- Now a leaving card fades out across 110px as its words rise past the
  drawing's lower edge (the same rule as the hero lines), and once it is half
  faded the next chapter takes over, so its words turn white and the drawing
  changes scene as the old ones go. A fully faded card is hidden, so its
  links can't be tapped invisibly. Pinned cards are never faded, even on
  short phones where they reach higher; the last chapter's card still leaves
  with the drawing. The fade also runs with reduced motion (it's opacity tied
  to scroll, not movement). Desktop is unchanged.
- Checked: screenshots of the chapter 4 → 5 hand-off at 390×844 and the
  Walbridge hand-off at 375×667 (reduced motion); wheel-scrolled the whole
  page forward and back at 1440×900, 390×844 and 375×667, with and without
  reduced motion: no console errors, no horizontal overflow, and no
  more-than-half-visible card headline over the drawing outside the 110px
  fade itself. check-content passes. styles.css ?v=v5-12, script.js ?v=v5-3.
- Seen, not fixed: on a 375×667 phone, the pinned chapter 4 card's small
  label sits just over the look-ahead board's bottom row (the card is taller
  than the space below the drawing).

## 2026-12-21 · Proof links get a full-size tap target on phones
Sources: W3C, WCAG 2.2 success criteria 2.5.8 "Target size (minimum)" (24px)
and 2.5.5 "Target size (enhanced)" (44 by 44 CSS px); Apple Human Interface
Guidelines, a 44×44pt minimum hit target. hoylu.com could not be fetched this
run, so this is a change that needs no new Hoylu facts.
- Measured with touch emulation on a 390×844 phone: the nine links that carry
  the page's proof were 18-21px tall: "Read the story" under the Chandos and
  Walbridge journey quotes and the four team quotes, "Read the Swinerton
  story", "As quoted on hoylu.com" and "Skip the project journey". axe passed
  them (inline-link spacing exemption), but they're the links a sceptical
  buyer taps to check a claim, and the journey ones sit in a moving card.
- On touch screens (pointer: coarse) each link gets an invisible ::after hit
  area 13px above and below and 8px to each side, so every one is now 44-47px
  tall. Nothing moves: the pinned journey cards keep their exact layout on
  short phones. Desktop with a mouse is unchanged.
- Checked: no extended area overlaps another link or button (closest gaps:
  3px to "Hoylu for design teams", 123px to the customer-section demo
  button); a tap 10px above and below each link lands on it at 390×844 and
  375×667. Wheel-scrolled the whole page forward and back at 1440×900 and
  390×844 (with and without reduced motion): no console errors, no horizontal
  overflow, layout identical. axe: 0 violations. check-content passes.
  styles.css ?v=v5-11.
- Seen, not fixed: on a 390px phone, chapter 4's small drawing tag can sit
  over the "Keep every trade" headline while the scene is mid-change. Worth
  a look in a later run.

## 2026-12-21 · One hero subhead, and "Built for" in the first screen
Sources: Exit Five, "Why your homepage is so hard to get right in B2B"
(updated Nov 12 2026): "Good homepage content is often about what you
remove", the common issue being "value props stacked on top of each other";
its routing advice: "Help each persona self-select". Aeroleads, "B2B
homepage: structure, copy and a section-by-section template": a subhead of
"one or two sentences", and "Help visitors self-select" with roles that each
link to their own page.
- After the headline rewrite, the hero carried two subheads: the lede, then a
  second paragraph ("Hoylu brings collaborative planning, construction
  coordination and real-time project insights together in one visual
  platform") restating it below the proof. It pushed the "Built for" role
  chips, which now lead to four cards with customer proof, below the first
  screen: top at y≈1081 at 1440×900 and y≈1199 on a 390×844 phone.
- The second paragraph is gone (the platform section and the planning-methods
  line already say it), and the chips sit straight under the Chandos result
  and user count: now y≈793-873 at 1440×900, fully in the first screen, and
  y≈896 on a 390×844 phone (about 300px higher). Methods, placeholder logos
  and "Skip the project journey" follow unchanged. No new claims.
- Checked at 1440×900 and 390×844 (with and without reduced motion):
  wheel-scrolled the whole page forward and back, no console errors, no
  horizontal overflow; the demo button and Chandos line stay in place; a tap
  on "Trade partners" lands its card fully in view at both sizes.
  check-content passes. styles.css ?v=v5-10.

## 2026-12-21 · The design-team card gets its own customer voice
Sources: hoylu.com, "AFRY improves design phase planning accuracy and schedule
visualization with Hoylu" (Aleksander Svien, Design manager, AFRY: "It's one
of my go-to tools to get a realistic overview and then make a realistic plan
for the project."); hoylu.com, "Hoylu for design and design build firms"
(its interview's heading and attribution disagree, DPR vs SSOE, so it wasn't
used); Genesys Growth, "Best practices for designing persona-based landing
pages" (Feb 2026), already cited when the other cards got theirs.
- After the earlier run, three of the four team cards carried proof from
  someone in that role; "Architects and design-build teams" was the only one
  with just a generic sentence, so the one audience whose chip in the hero
  promised them a place still landed on no evidence.
- It now quotes AFRY's design manager, verbatim, with "Read the story" to the
  AFRY case study, using the same figure style as the DAVIS and W. M. Jordan
  quotes. The story publishes no numbers, so none are added.
- Checked at 1440×900 and 390×844 (with and without reduced motion):
  wheel-scrolled the whole page forward and back, no console errors, no
  horizontal overflow, the quote wraps cleanly and the link sits in full view.
  check-content passes. HTML only, so no ?v= bump.

## 2026-12-21 · Named quotes carry their context and a source link
Sources: hoylu.com, "Swinerton's healthcare division sees schedule gains and
improved variance management with Hoylu" (Brian Brodsky, Senior project
manager: "High level, every one of those projects has improved our schedule by
20 to 40 percent", across "six to eight" hospital MEP retrofit projects);
hoylu.com homepage (Scott Carrico, Scheduling Executive at Gilbane Building
Company, quote verbatim, unlinked there); Inkbot Design, "Social proof website
design" (May 4 2026, updated Sep 21 2026): "start using full names, LinkedIn
profiles, and hard numbers" and give each a "direct link to the full case
study".
- The two named quotes hold the page's biggest claims ("20 to 40 percent",
  "$2.5 billion") but were the only customer proof with no source link, which
  also broke the ground rule that published claims link to hoylu.com. A
  sceptical GC or owner had no way to check them.
- Swinerton: a context line names what the figure covers ("Across six to eight
  hospital MEP retrofit projects planned in Hoylu") and "Read the Swinerton
  story" links to the case study. Gilbane: "As quoted on hoylu.com" links to
  the homepage, where the quote appears (no Gilbane story was found).
  Titles in sentence case. No wording changed inside either quote.
- Checked at 1440×900, 390×844 (with and without reduced motion) and 375×667:
  wheel-scrolled the whole page forward and back, no console errors, no
  horizontal overflow, the new lines wrap cleanly and nothing is clipped.
  check-content passes. styles.css ?v=v5-9.

## 2026-12-21 · A hero headline that says what Hoylu is and who it's for
Sources: Pravin Kumar, "What makes a SaaS homepage headline specific enough to
work?" (Sep 30 2026): "If any competitor could paste your headline onto their
homepage unchanged, it is not a headline" and "Name the customer when your
category is crowded"; Justin Jackson, "The vague headline": "Don't waste your
opportunity trying to sound clever." hoylu.com, "How general contractors use
Hoylu" ("Get the big room experience with an easy-to-use digital tool") and
go.hoylu.com/construction-planning-simplified (Hoylu as construction planning
combined with a collaborative digital whiteboard).
- "Complex projects. Simplified together." fails the competitor test: any
  construction or whiteboard tool could use it, and it isn't a line Hoylu
  publishes (searched). Construction planning software is a crowded category,
  so the headline now names the job and who it's for: "One visual plan for
  everyone who builds it." The lede answers the question it raises: "General
  contractors, trade partners, owners and designers plan the work together on
  one shared board, from the first sketch to final handover."
- The eyebrow ("Collaborative construction planning") still names the
  category; og:title updated to match. No new claims: the roles and the
  sketch-to-handover span are already on the page and on hoylu.com.
- Checked at 1440×900, 1280×720, 390×844 (with and without reduced motion)
  and 375×667: the demo button stays in the first screen at every size, and
  the Chandos proof line stays in the first screen at 1440×900, 1280×720 and
  390×844. Wheel-scrolled the whole page forward and back: no console errors,
  no horizontal overflow. check-content passes. Only a CSS comment changed,
  so no ?v= bump.

## 2026-12-21 · Each team card carries its own customer voice
Sources: Genesys Growth, "Best practices for designing persona-based landing
pages" (Feb 2026): "CTOs need to see technical credibility signals. CFOs need
ROI indicators. End users need usability proof."; ConversionWax, "Role-Based
Feature Highlighting": "Stop showing one-size-fits-all product tours."
Customer stories read in full on hoylu.com this run: "How DAVIS Construction
uses Hoylu to enhance scheduling, safety, and collaboration" (Shawn Mongold,
Senior superintendent); "W. M. Jordan Company drives successful corporate
Lean practices with Hoylu" (Josh Nelms, superintendent and Lean coach);
Walbridge / Scout Motors (already cited on the page).
- The hero's "Built for" chips send each role to its card in Solutions, but
  every card held only a generic sentence and a link off the page, so a
  superintendent or trade partner who self-identified got no proof that
  people like them use Hoylu.
- General contractors: DAVIS's senior superintendent, "It gets your trade
  partners talking with each other and prompts us to set up those
  coordination meetings". Trade partners: W. M. Jordan's superintendent,
  "Two of our trade contractors now use Hoylu exclusively". Owners: the
  Scout Motors owner plans alongside Walbridge and the trades (paraphrase of
  the case study, not a quote). Each links "Read the story" to hoylu.com.
  Design teams get nothing: no design-firm story was found, so none invented.
- Quotes verbatim and unpunctuated where the source sentence goes on; no
  numbers added. Both new names are already published by Hoylu; they fall
  under the existing review note on customer claims.
- Checked at 1440×900, 390×844 (with and without reduced motion) and 375×667:
  wheel-scrolled the whole page forward and back, no console errors, no
  horizontal overflow, quotes and links wrap cleanly beside the drawings.
  axe-core: 0 violations at both sizes. check-content passes.
  styles.css ?v=v5-8.

## 2026-12-21 · A demo ask straight after the customer proof
Sources: SaaS Hero, "Landing Page CTA Placement: The 7-Position Framework"
(updated Dec 17 2026): position 3, the trust-boost CTA, "Placing CTAs near
testimonials or social proof often increases conversions", e.g. "A CTA placed
immediately after … a named customer testimonial"; and "The most damaging
legacy tactic is the single above-the-fold CTA on a long-form page with no
repetition."
- Measured before the change: after the journey's handover ask, the next
  in-page demo button was the closing section, about 6,500px later at
  1440×900 and 6,600px later at 390×844 (7-8 screens), so the customer
  results and the named Swinerton and Gilbane quotes, the page's strongest
  trust moment, ended on a "read more stories" link that leaves the page.
- The customer section now closes with a quiet band: "Planning a project like
  these? See how your team would plan it in Hoylu." and the same "Request a
  demo" button (hoylu.com/meet). One primary action, no new claims; the
  "All customer stories" link stays below it.
- hoylu.com pages could not be fetched this run (no new Hoylu facts needed).
- Checked at 1440×900, 390×844 (with and without reduced motion) and 375×667:
  scrolled the whole page forward and back, no console errors, no horizontal
  overflow, band text wraps cleanly and the button sits in full view.
  check-content passes. styles.css ?v=v5-7.

## 2026-12-21 · Hero proof moved up beside the demo button
Sources: KrishaWeb, "What a High-Converting SaaS Homepage Needs in 2026"
(Apr 28 2026): "Social proof works when it is specific, near the decision,
and visible without scrolling"; Tenet, "SaaS Website Hero Section Best
Practices" (Feb 7 2026): "Bring trust signals into the hero section instead
of hiding them further down the page" and "One or two strong signals work
better than many weak ones"; dev.to, "What Should Be Above the Fold on Your
SaaS Website": put the strongest proof "within visual reach of the CTA".
- The hero's two real proof points (Chandos "2 months" regained, linked to
  the story, and "130,000+ users") sat below the second paragraph and the
  planning methods: at 1440×900 they ended at the very bottom edge, and at
  390×844 they started about 200px below the first screen. They now sit
  straight under "Request a demo" (top at y≈562 on desktop, y≈765 on a
  390×844 phone, so the Chandos line is fully in the first screen).
- The six placeholder logo tiles stay lower, after the planning methods, so
  the first screen shows one or two specific signals, not empty boxes.
  Same words, same links; nothing new claimed.
- Checked at 1440×900, 1280×720, 390×844 (with and without reduced motion)
  and 375×667: wheel-scrolled the whole page forward and back, no console
  errors, no horizontal overflow, proof text wraps cleanly. check-content
  passes. styles.css ?v=v5-6.

## 2026-12-21 · FAQ answers the security and IT question
Sources: support.hoylu.com, "Enterprise FAQ" (updated Mar 27 2026): data
"stored on Microsoft's Azure Cloud Services"; "Organizations own their own
workspace data, and Hoylu does not have access to any private workspace
content"; "principle of least privileged access"; "Hoylu follows GDPR
regulations"; single sign-on through Azure Active Directory (Entra ID) and a
Management Portal for licenses and security settings. hoylu.com/legal
(Customer Terms, effective Jun 9 2026): "Customer will own all Customer Data."
SaaS Hero, "Enterprise landing page design for SaaS demo conversions" (2026):
a page that fails to answer security, legal and procurement questions "is
disqualified before product evaluation begins". The FAQ covered price,
adoption and tools, but not the question IT and procurement ask before an
enterprise GC books a demo.
- New FAQ item after pricing: "Is our project data secure?" Data ownership,
  Azure hosting, least privilege, GDPR, Enterprise SSO and the Management
  Portal, linking the Enterprise FAQ and hoylu.com/legal. Added to the FAQ
  structured data.
- No certifications named (none are named on the pages read in full); a
  review note says to confirm before adding any. No encryption or backup
  claims for the same reason.
- Checked at 1440×900, 390×844 and 390×844 with reduced motion: wheel-scrolled
  the whole page forward and back, opened the item, no console errors, no
  horizontal overflow, text and links wrap cleanly. check-content passes.
  No CSS/JS change, so no ?v= bump.

## 2026-12-21 · Customer proof inside the journey, where the doubt is
Sources: SaaS Hero, "Landing page social proof: the B2B SaaS playbook" (2026):
"Place proof where doubt appears in the journey rather than where it simply
fits the layout"; hoylu.com, "Chandos taps Hoylu to get Canmore project back
on track" (John Kyle, Superintendent: "a clear road map that everyone can
look at, agree to, and be accountable"); hoylu.com, "Walbridge sets Scout
Motors up for successful production using Hoylu" (project director: "The
predecessor/successor links have been very helpful").
- The journey made its biggest claims (trades plan together; linked tasks
  settle the order) with no evidence until the customer section further down.
  Chapter 4 (construction) now carries the Chandos superintendent's quote and
  chapter 7 (one floor, many trades) the Walbridge project director's, each
  with "Read the story" to the hoylu.com case study. Quotes verbatim, no new
  numbers; the Walbridge speaker is named only by role, as the story gives
  just a surname.
- Short phones (≤700px tall) hide chapter 4's "In Hoylu:" line to keep the
  quote in the pinned card.
- Checked at 1440×900, 390×844 (with and without reduced motion) and 375×667,
  wheel-scrolling to each chapter and through the page forward and back: no
  console errors, no horizontal overflow, quote and link fully on screen.
  check-content passes. styles.css ?v=v5-5.

## 2026-12-21 · FAQ answers "will our team actually use it?"
Sources: hoylu.com, "How Hoylu digitized construction planning for EllisDon"
("The team started small by creating a pull plan for the interior concrete
structure", now "over 20 … managed by multiple superintendents"); hoylu.com,
"Hoylu for trade contractors" FAQ ("Get started quickly with an invitation to
the platform, and learn by doing with our Knowledgebase, in-app user guidance,
and tutorial videos"); hoylu.com/pricing (Enterprise onboarding, training and
Customer Success Manager, already cited in the pricing answer). Adoption by
field teams and trades is the classic objection to construction planning
software, and the FAQ covered price, tools and the master schedule but not it.
- New FAQ item, fourth, straight after the master-schedule question: "Will our
  superintendents and trade partners actually use it?" Answer: start small,
  join by invitation, learn by doing; EllisDon's one-plan-to-20+ rollout;
  Enterprise onboarding and training. Links to the EllisDon story and the
  trade-contractor page. Added to the FAQ structured data too.
- Nothing invented: no time-to-value, training length or adoption rate, since
  hoylu.com publishes none (onboarding is only called "fast and easy").
- Checked at 1440×900 and 390×844 (with and without reduced motion): whole
  page scrolled forward and back, item opened, no console errors, no
  horizontal overflow, links wrap cleanly. No CSS/JS change, so no ?v= bump.

## 2026-12-21 · A demo ask where the story ends
Sources: Framer, "Scrollytelling guide" (Jun 2026): "every scrollytelling page
needs a destination … a focused, unmissable CTA", and "burying the conversion"
as a pitfall; Unbounce, "Where's the best place to put your CTA?": "use
multiple CTAs on a long page to chunk it up", all with the same purpose;
SaaSHero, "B2B SaaS landing page CTA practices" (Dec 2026): mid-page CTAs on
long pages, outcome-led wording.
- The ten-chapter journey ended at handover with no ask; the next page CTA was
  three sections later. The handover chapter now closes with "That's one
  project, first sketch to handover. See how it would run on yours.", the same
  "Request a demo" button as the hero (hoylu.com/meet) and "See the platform ↓"
  for visitors not ready yet. One primary action, same purpose as every other
  demo button; no new claims.
- Phones: the ask sits inside the pinned handover card; on short phones
  (≤700px tall) that chapter's "In Hoylu:" line hides to make room.
- Checked at 1440×900, 390×844 (with and without reduced motion) and 375×667:
  no console errors, no horizontal overflow, button and link fully on screen.
- styles.css ?v=v5-4.

## 2026-12-21 · Closing CTA answers "what happens next?"
Sources: Unbounce, "Why your SaaS demo landing page isn't converting (7 mistakes
to fix)" (Nov 2026): mistake 4, not telling buyers what happens next, and
mistake 6, hiding pricing. hoylu.com homepage pairs its closing "Request Demo"
with a pricing link; hoylu.com, /contact/ and go.hoylu.com publish nothing on
demo length or format (checked Dec 21 2026).
- Under the closing demo button, "Get more from your demo": three things to
  bring (a live project, your master schedule from P6 or Microsoft Project, who
  plans with you, since a Project plan covers trade partners with unlimited
  users). It answers the hesitation before the click without inventing a
  demo length or process.
- The secondary link there is now "Compare plans and pricing" (hoylu.com/pricing)
  instead of "Visit hoylu.com", so visitors not ready for a call can self-qualify.
- A review note (behind the footer switch) flags that demo length, format and
  follow-up should be confirmed with Hoylu before being added.
- styles.css ?v=v5-3.

## 2026-12-21 · Audit and benchmark fixes, highest-ranked first
Sources: "Hoylu V5 audit" and "Hoylu homepage benchmark" (Lauren's artifacts),
hoylu.com homepage and pricing page (checked Dec 21 2026).
- Header: a demo button at every width ("Demo" on small phones), Log in
  (login.hoylu.com) and Pricing (hoylu.com/pricing); nav in page order.
- Phones: hero copy and the demo button inside the first screen (shorter
  drawing, button straight after the first line); version bar on one line.
- Product section: framed illustrations of the workspace, look-ahead, linked
  tasks and Insights in place of empty boxes, each labelled "Illustration ·
  real Hoylu screenshot to come". Link labels now name the page they open.
- Proof under the hero: "130,000+ users" (hoylu.com) and six "Customer logo"
  placeholder tiles; logo and "Review badge" placeholder tiles above the
  customer results; named quotes from Swinerton and Gilbane (hoylu.com).
- Walbridge result now leads with "Since 2020" (case study); Microsoft Project
  described as export-then-import; FAQ answers how Hoylu is priced (per
  project, unlimited users within it; Enterprise adds a Customer Success
  Manager) with a link to pricing.
- "Built for" role chips under the hero; planning methods named above the fold.
- Accessibility: skip link first, chapter dots after the hero in tab order,
  Escape and outside taps close the menu, FAQ "+" silent to screen readers,
  balanced chapter headlines; the menu button no longer takes focus on tap.
- Four-column footer; review notes hidden behind a footer switch; favicon;
  FAQ structured data; help center links to support.hoylu.com.
Not done: a real product screenshot in the hero (needs approved assets), an
external drawing sprite (bigger change), leftover-CSS cleanup.

## 2026-12-21 · Seeded from V3
- Copy of V3: hero "Complex projects. Simplified together.", the ten-chapter
  project journey (pre-design → handover), product showcase with screenshot
  placeholders, customer results, teams, integrations, FAQ, closing.
