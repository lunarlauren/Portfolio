# Hoylu V5 · trajectory: a simpler journey illustration

Asked by Lauren on 2026-12-22: change and simplify the animated illustration
in the V5 journey, in several passes. This file is the plan. Each pass is
one shippable change (sized for one hourly run), logged in CHANGELOG.md
when it ships. Tick a pass here when it is done; if a pass turns out to be
a bad idea, strike it and say why rather than shipping it.

## Where it starts (audit, 2026-12-22)

The journey drawing is one isometric site (scripts/hoyluv5-site.py, built on
V2's and V1's drawings): 144 KB of inline SVG, about 1,650 elements. Around
it and inside it, ten chapters use all of this at once:

- a camera that zooms and pans to a new frame almost every chapter;
- two flat UI vocabularies next to the isometric site (the trailer board,
  the "Project workspace" boards, tender and bid panels, the look-ahead
  sheet, Insights, the handover issue board);
- timed two-part chapters (schematic design, detailed design, handover)
  that change the picture 2.4s later while you read;
- desktop labels (up to four per chapter) and hover tooltips on parts;
- three overlapping position cues: the lifecycle rail above the drawing
  (with Tender and GC bid branch chips), the chapter dots on the right and
  each chapter's step label;
- motion that never stops once a chapter has settled (measured 6s after
  arriving, 1440×900 and 390×844): background hexagons drift on every
  chapter, the tender lines flow in chapters 2-3, 120 rain drops loop in
  chapter 6, and the trade cursors keep dragging cards in chapter 7.

On phones most of this is too small to read: the boards' text and the
workspace panels sit at 5-7px.

## Where it should end

One building, one plan, one change per chapter. Each chapter changes one
thing in the drawing, in that chapter's colour, then holds still while
you read. Nothing moves unless you scroll. A phone shows one subject per
chapter, big enough to read. The line-art style, brand colours, words and
claims stay as they are.

Principles for every pass:
1. Remove before you add. A pass that adds drawing should remove more.
2. One idea per chapter in the picture; the words carry the rest.
3. Motion only answers a scroll, and finishes within about 2s.
4. Phones first: if a detail can't be read at 390×844, cut it or zoom in.
5. Same verification as every V5 change (CHANGELOG ground rules), plus a
   contact sheet of all ten chapters at 1440×900 and 390×844, before and
   after.

## Passes

- [x] 1 · Still once settled. Stop every loop: the cursors make their one
  move and stop, the rain falls once and leaves the slanted drops still,
  the tender lines draw in once, the background hexagons stay put, the
  pulse runs twice everywhere. Check: no running animation 6s after each
  chapter arrives (except the scroll-linked progress bar).
- [x] 2 · One picture per chapter. Drop the timed two-part chapters
  (2, 3, 9): each shows the one scene that matches its words, so the
  picture never changes while you read. Remove PART_MS and its timers.
  Check: the stage's data-step and data-sub don't change while the scroll
  is still.
- [x] 3 · One position cue. The lifecycle rail is the one story cue:
  five stages, no Tender / GC bid branch chips. The desktop chapter dots
  stay, because they are the journey's keyboard and click navigation, not
  just a cue (the rail is decorative, aria-hidden). Phones gain 6px of
  drawing from the shorter rail.
- [x] 4 · One label per chapter, no hover tips. At most one desktop label,
  in the chapter's tone, naming the one thing that changed; remove the
  tooltip layer. Check: label count per chapter ≤ 1; nothing appears on
  hover.
- [x] 5 · A quieter cast. Take props that aren't in a chapter's story
  out of the drawing (second crane, idle machines and trucks, extra
  workers), starting with the hero frame. Check: SVG at least 30% smaller;
  contact sheet shows one clear subject per chapter. (Done: the inline
  drawing is 6% smaller, but with the loader and excavator gone it no
  longer loads img/machines.svg, so the drawing's bytes fell 38%, 44%
  gzipped. The workers left all carry a chapter.)
- [x] 6 · Phone framing. One subject per chapter, framed so its smallest
  text or shape is at least ~10px on a 390px screen; hide what can't
  reach that. Check: measured smallest rendered text in the stage per
  chapter. (Done: before, 3.3-7.4px in every chapter with words; after,
  nothing shown under 9.7px at 390×844. Words are hidden by measured
  size, so a shorter phone hides more rather than shrinking them.)
- [x] 7 · One board style. The workspace, look-ahead, Insights and
  handover boards share one simple card style: fewer rows, bigger blocks,
  no micro-labels. Placeholder rules unchanged (these are illustrations,
  not screenshots).
  (Done: task, Insights and handover cards are one style, title plus
  status; trade tabs, detail lines and counts gone; handover shows three
  issues, not five. The workspace views were already wordless blocks
  and stay.)
- [x] 8 · Calmer camera. Neighbouring chapters share a frame where they
  can; fewer, shorter moves. Check: count camera moves through the
  journey before and after.
  (Done: chapters 4-6 share one site frame on both sizes, 7-8 share the
  board frame on desktop. Moves through the journey one way: desktop 8
  to 5, phone 9 to 7. Move length unchanged, .8s desktop, .4s phones.)
- [x] 9 · Clean-up. Delete what the passes left unused (cursor drag code,
  tips, beats, unused SVG groups and CSS), and measure bytes, LCP and
  scroll smoothness before and after.
  (Done: beats, unshown drawing groups and dead CSS gone; page, CSS and
  JS 5.2% smaller, 4.8% gzipped. The cursor drag stays, since pass 1 kept
  its one move. LCP and scroll smoothness unchanged within noise.)
