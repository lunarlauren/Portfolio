# Yunoire model changelog

Newest first. One entry per improvement: what changed, why, how it was checked.

## 2026-12-25, treading water, and speed

- Idle is now strictly treading water, at Lauren's request: both hands scull just under the surface, the tail kicks slowly, water at her ribs. No idle gestures (no hair combing, looking around, stretching or hand on chest). She rises out of the water to sing.
- Speed: sea and sky read noise from a table, the sky is drawn only where it shows, big screens start at a sensible pixel count, and sharpness then shadows drop only while that helps (`watchPace`). Edge smoothing is off without a graphics chip. Slow frames no longer slow the game down.
- Checked: `real.py` on software rendering went from 2.4 to about 10 frames a second and from 0.12 to 1.0 game seconds per second; `pace.py`; t3 levels 1, 3, 5 and 8 at 4/4.

## 2026-12-25, front hair

- Front hair rebuilt: the two puffy pads that read as a turban are now four flat, lapped panels a side. They leave the centre part, frame the forehead like curtain bangs and taper to points at the cheek and behind the ear.
- The cap sits closer to her temples and brow (`fit` in `hairs.js`), so the head is smaller, the crown has no dip at the parting, and nothing juts past the forehead in profile. Strand lines now follow each panel.
- Checked: front, three-quarter, side, back and top, at rest, swimming and at phone size; t3 levels 1, 3, 5 and 8 at 4/4; board ends 'dive', 3; hair 0.90 ms a frame.

Known weak spots: long hair hangs stiffly at rest and leaves bare skin behind the ear in profile; hand near her chest can clip the suit; small shading patches in front of the armpits; faint broken ink at the far temple in three-quarter view.

## 2026-12-25

- Face redrawn like the show: lidded almond eyes in black with slim yellow irises, winged lashes, strong brows, defined cheekbones and jaw, full lips with a quiet line.
- Arms rebuilt with a smooth taper and soft elbows; human ear remnants removed; one crisp shading step instead of airbrushed bands.
- Front hair straps removed; shine and strand lines drawn on; menu tint starts lower.

Known weak spots: hand near her chest can clip the suit; small shading patches in front of the armpits; crown outline dips at the parting; long hair hangs a little stiffly at rest.
