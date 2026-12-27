# Yunoire model changelog

Newest first. One entry per improvement: what changed, why, how it was checked.

## 2026-12-27, her irises narrow to a point

- Her irises ended in a blunt, cut-off block, on the list of weak spots, where the show's drawing has a slim yellow slit that hangs from the lid and narrows to a point. They now do so too, from every side, at phone size and with half-shut lids. While she sings, the wide rainbow iris narrows the same way into a small round end. Where the eyes look, how low the iris sits, its colour, the lids, lashes, face, hair, body and every movement are the same: still plain yellow, no pupil, no glint.
- How: only drawing, in the skin shader in `siren/model.js` ("eyes, drawn like the show"). The iris is now one shape measured as a true distance, so the point stays smooth. No added mesh.
- Where to adjust it: `ie` is the radius of the point (first number at rest, second singing), `il` how far below the top of the iris it lies, `.0084` and `.0183` its half width at the top. At rest `.0028` for `ie` still looks blunt; singing, less than `.0062` turns the iris into a bare triangle.
- **Speed.** Level. `real.py`, nine runs each in turn, order swapped, 14.7 frames a second new and 14.6 old on average, game speed 1.0; `duel.py`, two runs in each order, no slower (0.4 ms less, 0.3 less, 0.1 more, 1.0 less).
- Checked: front, three-quarter, side and back, at rest, swimming, turning, singing, blinking, diving, on the menu and at phone size; no page errors; t3 levels 1, 3 and 5 at 4/4, level 8 at 3/4 (it varies); board ends 'dive', 3; 113,824 triangles; hair 1.45 ms.
- The show's drawing in lunarlauren/lunarlauren could not be read from this run; compared with `public/playseafoam/art/yunoire.webp`.

Known weak spots: the scallops where sleeve meets chest are ragged close up, her right side most; the collarbone line shows as a small squiggle from exactly the side, where shoulder and chest are one blank blue plane; those listed under "the long hair keeps its width to the end" below.

## 2026-12-27, the long hair keeps its width to the end

- Treading water, the lower third of her long hair ran out into a needle when seen from just behind the side, at some moments also from the side, on the list of weak spots as "runs out thin". It now stays a panel right down to a short, broad end, and swimming ahead of the camera it ends in a cut edge instead of a point. Length, colour, partings, the hair on her head and every movement are the same; the ends sit a touch higher.
- In numbers (`thin.py`, 40 moments, measured across the hair itself): from just behind the side the lower half was a cord (under .10) 29% of the time, now 0%; the narrowest tenth there is .14 instead of .06. From straight behind it is as wide as before.
- Why it happened: the sheet cups round her back so that it is broad from every side, but which way is "across" was measured before wave and sway were added, on average 15 and at most 25 degrees off. At some moments the cup lay along the hair instead of square to it, and the sheet was flat again. Also the outer lengths ended higher than the middle ones, which together with the cut made one long point.
- How: each row takes its direction from the hair as it really hangs, wave and sway included, and most of the height difference is taken back toward the ends (`LEVEL`), both in the table `hsP`, worked out once a frame. No added mesh.
- Where to adjust it: `LEVEL` near "the cup stands square to the hair" in `mod.py`: how much, from where on, over what length. Tried and dropped: less `LEAF` (`.05`) leaves notches at the edge near the tip; more `CUP` (`2.5`) wins little from the side and costs a tenth of the width from behind.
- New check: `thin.py index.html old.html`. `wide.py` measures level, which flatters hair that hangs at a slant and missed this.
- Checked: front, three-quarter, side and back, at rest, swimming, turning, singing, diving, on the menu and at phone size; `pts.py`, `fan.py` (also among the rocks) and `stress.py` hold together; t3 levels 1, 3 and 5 at 4/4, level 8 at 3/4 (it varies); board ends 'dive', 3; 113,830 triangles; hair 1.96 ms in `shot3.py`, 0.64 new and 0.62 old in `hc.py`; game speed 1.0; `duel.py`, four runs with the order swapped, level (0.07 ms, give or take 0.2); `real.py`, three runs each in turn, 15.7 frames a second new and 15.8 old on average. Levels, boarding, menu and speed checked again after joining this with the shadow under her chin below, pushed at the same time.
- The show's drawing in lunarlauren/lunarlauren could not be read from this run; compared with `public/playseafoam/art/yunoire.webp`.

Known weak spots: seen from exactly behind the side the very tip still closes in a small point at some moments; the scallops where her right sleeve meets the chest are ragged very close up; those listed under "cheek, mouth and chin in one curve" below.

## 2026-12-27, a real shadow under her chin

- Her chin had nothing to stand out from. On the menu, where the camera looks down at her, and from most angles in front, jaw and neck ran into each other in one flat blue, on the shaded side above all. As in the show's drawing, a dark, softly pointed shadow now lies under chin and jaw, so face and neck read apart from every side, at phone size too. Shape, eyes, nose, mouth, hair, body and every movement are the same.
- Why it happened: the shadow ended so high on the neck that her own chin covered it, and it had the same tone as the shaded side of face and neck, so there it could not be seen at all. That was also the "small square step on the neck" on the list of weak spots.
- How: only drawing, in the skin shader in `siren/model.js` (`je`, `js`). The shadow reaches 4 cm lower and lies one step deeper than her other shade, in about the tone of the shadow under her nose. No added mesh.
- Where to adjust it: `1.183` is its lowest point; above 1.20 the chin hides it on the menu. `.145` is how fast it rises to the ear, `.85` how pointed it is below: at `.75` and lower it reads as a goatee from straight ahead. `vec3(.72,.80,.91)` is how deep it lies. `-6.` has to outweigh the light of the chest, or a pale chip shows at the lowest point.
- **Speed.** Level. The shadow is worked out only on the neck, no longer for face, arms and bodice. `real.py`, nine runs each in turn, 7.3 frames a second new and 7.2 old on average, game speed 0.96 for both; `duel.py`, both orders, within its error or just beyond it, once for each build (3.1 less, 2.0 more).
- The machine was slow in this run (about 7 frames a second instead of 11 to 14). Hair in `shot3.py` therefore swung between 2.5 and 4.3 ms, over the limit of 3 in the build that was live as well (2.6 to 3.9); the hair code is the same to the letter. In turn, `hc.py` gives 1.2 to 1.4 ms new and 1.1 to 1.5 old. When `shot3.py` goes over 3, compare with the old build before looking for a fault, and swap the order: whichever build runs second tends to look slower.
- Checked: front, three-quarter, side and back, from above and below, at rest, swimming, singing, blinking, diving, on the menu and at phone size; no page errors; t3 levels 1, 3 and 5 at 4/4, level 8 at 3/4 (it varies); board ends 'dive', 3; 113,822 triangles.
- The show's drawing in lunarlauren/lunarlauren could not be read from this run; compared with `public/playseafoam/art/yunoire.webp`.

Known weak spots: her irises end in a blunt, cut-off edge, where the show's narrow to a soft point; from exactly the side the collarbone line shows as a small squiggle on her chest, and shoulder and chest are one blank blue plane; the scallops where sleeve meets chest are ragged very close up; those listed under "cheek, mouth and chin in one curve" below.

## 2026-12-27, cheek, mouth and chin in one curve

- From the three-quarter the outline of her far cheek ran down in a straight line, broke off in a nick at the corner of the mouth and ended in a square block of a chin, on the list of weak spots as "a slightly bumpy outline". It now runs from cheek to a small, rounded chin in one line. Cheeks are as full as before; straight ahead and in profile she looks the same, and so do eyes, nose, mouth line, hair, body and every movement.
- Why it happened: lips, chin and the filled corner beside the chin (`CHIN`) are separate forms, and each one ended by itself.
- How: that patch of the face is read as a distance from the axis of her head, evened out, and laid back beside the midline ("From cheek over the corner of the mouth" in `hands/upper.py`). Lining of the mouth and seam get the same push. Only the position of existing points changes; no added mesh, nothing extra per frame.
- Where to adjust it: `ROUND` is how far it evens out, `MELT` from which angle on (starting at 3 degrees flattens the lips), `FULL` gives back the roundness of the chin. Without `FULL` the cheek runs to the chin like a wedge, which is the gaunt look Lauren does not want; placed higher or further to the side (`1.312,30`) it leaves a dent above the chin. Look at `cont.py index.html old.html`.
- Checked: front, three-quarter, side and back, at rest, swimming, singing, blinking, diving, on the menu and at phone size; t3 levels 1, 3 and 5 at 4/4, level 8 at 2/4 (it varies); board ends 'dive', 3; 113,834 triangles; hair 1.76 ms; game speed 1.0; `duel.py`, both orders, level within its error (0.7 ms); `real.py`, nine runs each in turn, 11.0 frames a second new and 10.9 old on average.
- The show's drawing in lunarlauren/lunarlauren could not be read from this run; compared with `public/playseafoam/art/yunoire.webp`.

Known weak spots: turned beyond about 50 degrees the lips still make small steps in the outline; a faint broken dash shows beside the near corner of the closed mouth very close up; from exactly the side the collarbone line shows as a small squiggle on her chest; those listed under "the far eye stays whole" below, except mouth and chin.

## 2026-12-27, the far eye stays whole

- From the front three-quarter, as on the menu, the edge of her face cut the eye on the far side off in a straight line, with its lash and brow, so it read as a dark blob at the outline. That eye now keeps its own round outer edge, the whole iris and a little skin beside it, at rest, singing and while she blinks. From straight ahead and in profile nothing changes, and neither do face, nose, mouth, hair or any movement.
- How: as in a drawn three-quarter, the far eye is drawn narrower, from its inner corner outward, the more she turns. The iris gives way less than the eye, the brow less than half as much. Skin shader and lashes read the same number (`faceU.far`), worked out once a frame from where the camera stands to her head. No added mesh.
- Where to adjust it: "The far eye" in `siren/model.js`. `FAR` is how much narrower at most, `FA` the angles in radians over which it narrows; starting at `.26` was too late for the menu. `.75*fr` is the iris, `.45*fr` the brow: narrowed as much as the eye, the iris became a sliver and the brow a stub.
- New check: `fareye.py index.html old.html`, the far eye up close as she turns away.
- Checked: front, three-quarter, side and back, at rest, swimming, singing, blinking, diving, on the menu and at phone size; t3 levels 1, 3 and 5 at 4/4, level 8 at 4/4 and 2/4 (it varies); board ends 'dive', 3; 113,818 triangles; hair 1.90 ms; game speed 1.0; `duel.py`, five runs with the order swapped once, level (0.1 ms more on average, single runs from 0.3 less to 0.5 more); `real.py`, nine runs each in turn, 13.6 frames a second new and 13.5 old on average. Face, menu, game and speed looked at again after joining this with the straight nose and the nose in the shade below, pushed at the same time.
- The show's drawing in lunarlauren/lunarlauren could not be read from this run; compared with `public/playseafoam/art/yunoire.webp`.

Known weak spots: turned further than about 45 degrees, nose and edge of the face still leave only a strip of the far eye; at that angle mouth and chin make a slightly bumpy outline, at the corner of the lips most; from exactly the side the collarbone line shows as a small squiggle on her chest; the lash of the far eye is a small dark patch while she blinks, seen from the side.

## 2026-12-27, her nose shows in the shade too

- On the menu her face is turned half into the shade, and there she had no nose at all: eyes and mouth on a blank blue plane, in 11 of the 12 moments looked at, so the straight nose Lauren asked for could not be seen. Now, as in the show's drawing, her nose shapes the edge between light and shade: the side that faces the light stays lit, one plain form that starts in a point between the brows, widens to the wing and is lowest at the tip, with a small, slightly deeper shadow under it. Where her face is in the light nothing changes. Shape, eyes, lashes, mouth, hair, body and every movement are the same.
- Why it happened: the nose was drawn only as a wedge of shade ("a real nose" below), in the same tone as the shade on her cheek. Once that reached the nose there was nothing left to see.
- How: only drawing, in the skin shader in `siren/model.js` ("her nose in the shade"). No added mesh.
- Where to adjust it: `.0208` is the width of the lit side at the wing, `.62` how fast it narrows (higher: a fuller bridge), `.1000` and `1.493` where it runs out; with a width left at the top it ends bluntly between the brows. `1.3895+.35*hf` is its lower edge: `.35` how far the wing lies above the tip. `vec3(.74,.82,.92)` is how much deeper wedge and tip shadow lie in the shade, `.80` how far that side of the nose turns to the light.
- **Speed.** Level. To make room, the shade of the nose is now worked out only on the patch of skin around it, no longer for every point down to the hands. `duel.py`, six runs with the order of the builds swapped: 0.3 ms a frame less on average, single runs from 1.8 less to 1.0 more. Two copies of the same old build differ by up to 0.6 as well, so do not trust one run of `duel.py`: repeat it, and swap the order.
- Mind the braces: the mouth used to stand inside the block of the nose, and limiting that block took her mouth away. They are separate blocks now.
- New checks: `shadow.py`, `play.py` (see README).
- Looked at and left alone: treading water, seen from straight ahead, the tail swings back so far that it reads as a round stump with the fins beside it. That is pose, not shape; Lauren said to leave body and tail alone unless something is broken.
- Checked: front, three-quarter, side and back, at rest, swimming, singing, diving, on the menu and at phone size; t3 levels 1, 3, 5 and 8 at 4/4; board ends 'dive', 3; 113,834 triangles; hair 1.71 ms in `shot3.py`; game speed 1.0; `real.py`, three runs each in turn, 14.0 frames a second new and 13.8 old on average. Made on the build before the straight nose and joined with it; face, levels, boarding and speed were checked again after that.
- The show's drawing in lunarlauren/lunarlauren could not be read from this run; compared with `public/playseafoam/art/yunoire.webp`.

Known weak spots: the tail from straight ahead (above); on the menu a small dark patch shows at her right armpit where sleeve and bodice meet, and the shade under her chin ends in a small square step on the neck; those listed under "rounder face" below.

## 2026-12-27, the look of watchseafoam.com (Lauren's request)

Lauren: "can you change the game ui to match the watchseafoam.com website?" Menus, buttons and display now use that site's own styles: the starry chrome logo, windows with glossy title bars, aqua and lilac pills, the green LCD for the level, pixel type. All wording is unchanged apart from the window names (`siren_reef.exe`, `grotto.exe`, `ship_log.txt`, `the_stowaway.exe`). The 3D picture is untouched. Do not bring back the coral and sand interface.

- Where: `siren/ui.css`, `siren/ui.py`, see README. The prologue gets the same screens from `site.py`.
- Checked: every screen of both games from 320 to 1865 wide, upright and sideways, nothing cut off (`screens.py`); buying, raising a reef, sound and dive by real clicks; `board.py` ends 'dive', 3.

## 2026-12-27, a straight nose (Lauren's request)

Lauren: "her nose is too bulbous... make it straighter". This replaces the Roman nose below: do not bring the curved bridge back.

- The bridge runs in one straight line from between the eyes to a smaller, crisper tip, set back by about half a centimeter. In `hands/upper.py`: `zT` 1.389 to 1.485, `zL` 1.382 to 1.4283, and a shallower dip between forehead and nose in `FORM` (`1.476,0,-.0050`).
- Checked: `nose.py` from eleven sides against the build before, singing, and at phone size; `board.py`.

## 2026-12-27, rounder face, Roman nose, lashes as a plane, eyes looking down (Lauren's requests)

Lauren: still too gaunt; nose slightly downturned or Roman; the eyelash should not be drawn but stand out as a plane; her eyes point downward; the chin is too pronounced in three-quarter; "simplest shapes are best". All of these are standing corrections. When in doubt take the plainer shape and the fewer lines.

- **Face.** Cheeks fuller again, a soft round jaw, no dark wedge on the cheek at all, and the shadow under the jaw no longer climbs into the cheek. In `FORM` (`hands/upper.py`): `1.350,58,.0225` cheek, `1.292,46,.0190` jaw. In `siren/model.js` `.29` in `ju` is how steeply the jaw shadow rises to the ear (it was `.40`).
- **Chin.** Set back by about 1 cm and rounded in profile (`zL`, `zT`, heights 1.274 to 1.308), and the dent between chin and cheek is filled (`CHIN`). `CHIN` above `.0125` makes the chin a block at the three-quarter.
- **Nose.** A gently curved bridge without a dip, the tip lowest in front (`zL`, `zT`, 1.382 to 1.455). From the front its shadow is one plain triangle that points down (`n2`).
- **Lashes.** One flat plane for each eye ("Lashes" in `siren/model.js`), rooted on the lid, pointed past the outer corner, moving with the blink; 208 triangles, one draw call. Nothing of them is drawn on the skin any more, and the crease above the lid is gone. `UP` is how upright it stands: near 1 the menu, which looks down at her, sees it edge on, as a broken line with a dark blob at the far eye. Always look at `menuface.py` after a change.
- **Eyes.** She looks down: the iris sits low in the eye (`.0105`, less while singing) and the lid is a little lower (`dreamy` in `late.py`).
- The tiny dash beside the closed mouth, on the list of weak spots for long, was a gap in the mesh at the corner of the lips. It is closed at rest; tucking it up while she sings too tears the corner.
- Checked: front, three-quarter, side and back, at rest, swimming, singing, blinking, diving, on the menu and at phone size; t3 levels 1, 3 and 5 at 4/4, level 8 at 4/4; board ends 'dive', 3; 113,818 triangles; hair 1.77 ms; game speed 1.0; `duel.py`, three runs, level on average (0.3 less, 1.6 more, 1.2 less); `real.py` 11.8 frames a second new and 12.0 old, within its spread.

Known weak spots: from the front three-quarter the edge of the face cuts the far eye off in a straight line; the lash of the far eye is a small dark patch while she blinks, seen from the side.

## 2026-12-27, fuller face, a mouth that is one line, plain ships (Lauren's requests)

Lauren said she looked gaunt, that her mouth should be "but a line", that no pirates need to show on the ships, and that the sails should have no skulls. These are standing corrections: do not bring back the hollow below the cheekbone, drawn lips, crew or skulls.

- **Face.** The hollow below the cheekbones is gone; the cheeks are full and run into the jaw in one round curve. Cheekbones still high, chin still small. The dark wedge drawn under the cheekbone is softer. In `FORM` (`hands/upper.py`) the third and fourth line, `1.343,58,.0135` is how full the cheek is; in `siren/model.js`, `.12*hol` and `.10*hol` are the wedge (they were `.34` and `.30`).
- **Mouth.** One fine dark line, corners a little up, as in the show's drawing. No lips are drawn, at rest or singing; singing it opens as a plain dark shape. In profile the lips are back to the smaller depth from before "full lips". `MW` is half its width, `.0070` how far the corners rise, `.0016` its thickness.
- **Ships.** No crew on deck, plain sails, on the flagship too; the black flag stays. In `siren/gfx_v6.js`, `buildShip` and `sailT`. Rules and words of the game are the same. The boarding scene has all of this too.
- New checks: `menuface.py index.html old.html`, her face as on the menu, several builds; `ship.py`, a ship from four sides.
- Checked: front, three-quarter, side and back, at rest, swimming, singing, diving and at phone size; t3 levels 1, 3 and 5 at 4/4 in eight of nine runs, once 3/4 on level 5; `t3seed.py` 4/4 throughout in both builds, so that was luck; board ends 'dive', 3; 113,622 triangles; hair 1.78 ms; game speed 1.0; `duel.py` level (0.12 ms less, give or take 0.16); `real.py` 14.1 frames a second new and 13.0 old.

Known weak spots: those listed under "one clean line for the far cheek" below, except the lips.

## 2026-12-27, one clean line for the far cheek

- From the front three-quarter the outline of her far cheek was knobbly: a corner at the cheekbone, nicks beside the nose and a lump by the mouth. The edge of the shade on that cheek was frayed for the same reason. Outline and shade now run in one clean curve from eye to jaw, at rest and singing. From straight ahead the cheekbones round off instead of ending in a point; they are as high as before. Eyes, brows, nose, lips, chin, hair and every movement are the same.
- Why it happened: folds left over from the scanned head beside the nose, and a coarse mesh at cheekbone and jaw. The drawn shade reads its depth from that same surface.
- How: cheek and jaw are read as a distance from the axis of her head over angle and height, evened out, and laid back ("One even surface" in `hands/upper.py`). Only the position of existing points changes, up to 9 mm; no added mesh, nothing extra per frame.
- Where to adjust it: `EVEN` is how far it evens out, in degrees and in height; `ss(10,18,_a)` is where it starts beside nose and mouth (with 12 to 24 the edge of the shade stays wavy). Evening out flattens the forms in `FORM`, so cheekbone and hollow there are now stronger (`.0190`, `-.0130`) to end up as before.
- New check: `python3 hands/outl.py out.png` draws the outline of the far cheek from six angles as a curve, in seconds and without a browser.
- Checked: front, three-quarter, side and back, at rest, swimming, singing, diving and at phone size; t3 levels 1, 3 and 5 at 4/4, level 8 at 2/4 (it varies); board ends 'dive', 3; 115,272 triangles; hair 1.76 ms in `shot3.py`; game speed 1.0; `duel.py` level (0.16 ms, give or take 0.19); `real.py`, two runs each in turn, 12.8 frames a second new and 12.7 old on average.
- The show's drawing in lunarlauren/lunarlauren could not be read from this run; compared with `public/playseafoam/art/yunoire.webp`.

Known weak spots: turned about 45 degrees away, the far corner of the lips still makes a tiny notch in the outline; from the front three-quarter the edge of the face cuts the far eye off in a straight line; those listed under "the shade on her bodice is one strip" below.

## 2026-12-27, full lips

- Her mouth was a small, pale slit: two thin lips almost the colour of her skin, gone at phone size, and two tiny nubs in profile. She now has full lips: a quarter wider, the upper one a soft bow in the deeper blue of her shade, the lower one round and lighter, corners slightly raised as in the show's drawing. The mouth line is as quiet as before. From the side both lips stand out in a soft curve. Singing, the lips stay full round the open mouth instead of thinning. Eyes, nose, jaw, chin and every movement are the same.
- How: drawing, in the skin shader in `siren/model.js` ("at rest: full lips"), and up to 3 mm more depth in the lips (`zL`, `_wL` in `hands/upper.py`). No added mesh.
- Where to adjust it: `.0365` in `MW` is half the width at rest; `.0098`, `.0034` the upper lip in the middle and how much its peaks add; `.0168` the depth of the lower lip; `.0056` how far the corners rise. `ls` and `.0160` are the lips while she sings: never less than before (`1.-.30*sing`, `.0140`), or the torn rim of the mesh shows. `zL` stays below `.1745` (see "nose, lips and chin from the side").
- Tried and dropped: a short shadow under the lower lip. From a little way off it reads as a tuft of beard. A lower lip with a higher power in `pow(bx,.60)` becomes a V.
- **Speed.** The new lips cost 0.3 ms a frame at first. The mouth is now worked out only on the patch of skin around it, and the dark inside only while she sings: `duel.py`, twice, 0.6 and 0.1 ms a frame less than the old build, give or take 0.1; together with the bodice shade below, level with it (0.07 less).
- A mistake in the shader does not stop the check scripts: her skin is simply missing from the picture. Look at the picture, or at the log for `ERROR`.
- Checked: front, three-quarter, side and back, at rest, swimming, singing, diving and at phone size; t3 levels 1, 3 and 5 at 4/4, level 8 between 2/4 and 4/4 (it varies from run to run); board ends 'dive', 3; 115,284 triangles; hair 1.94 ms in `shot3.py`; game speed 1.0; `real.py`, two runs each in turn, 12.3 frames a second new and 12.0 old on average. All of it again after joining this with the bodice shade below, pushed by a run at the same time.
- The show's drawing in lunarlauren/lunarlauren could not be read from this run; compared with `public/playseafoam/art/yunoire.webp`.

Known weak spots: from the front three-quarter the outline of the far cheek is knobbly between eye and jaw; those listed under "the shade on her bodice is one strip" below.

## 2026-12-27, the shade on her bodice is one strip that narrows as she turns

- From the front three-quarter, as on the menu, a ragged wedge of shade sat on her left flank under the armpit, with nothing above it and a torn end at the waist. With a small turn the whole band of shade on her chest also jumped away at once. The shade is now one clean strip from collar to belt that gets narrower step by step as she turns to the light and runs out at her side. The loose square patch behind her left shoulder is gone, and so is the step in the shade at her waist in the swim stroke. Shape, colours, face, hair and every movement are the same.
- Why it happened: the drawn shade of the chest applied only to the front of her (`vL.z` above `-.07`); on the flank behind it the stretched mesh of the armpit showed through. And the column below the chest took her for lit again past the widest point of her waist.
- How: only drawing. Chest shape and column (`girth`) together now cover the whole bodice, front and side, and hand over slowly between waist and armpit. No added mesh.
- Where to adjust it: `cv`, `qc` and `cb` in "Chest and shoulder" in `siren/model.js`; `smoothstep(-.25,-.02,sg*lC.x)` is how soon the shade closes as she turns (it was `-.34,-.04`, which made it jump), and it stands there twice, keep the two the same. In `mod.py`, `girth`: `smoothstep(.0,.12,p.z)` is where the plain column hands over to her true section at the side. Further back a splinter shows at the waist in the menu view, further forward (`.03,.15`) the strip breaks off below the chest. `min(girth(vL,lC),.45)` keeps the light part of the column from cutting the strip short.
- **Speed.** Chest shade is no longer worked out for points of her face and arms, where it was thrown away. Drawing alone (`still.py`): 0.3 ms a picture less in play and as on the menu, give or take 0.1; 0.7 ms more (under 1%) with her upper body filling the screen, a view the game does not have.
- New checks: `taper.py`, `still.py` (see README).
- Looked at and left alone: from behind her long hair is a straight column with parallel edges, unlike the show's; Lauren asked for that.
- Checked: front, three-quarter, side and back, at rest, swimming, singing, diving and at phone size; t3 levels 1, 3 and 5 at 4/4, level 8 at 2/4 (it varies, only drawing changed); board ends 'dive', 3; 115,286 triangles; hair 1.90 ms in `shot3.py`; game speed 1.0; `real.py`, three runs each in turn, 12.4 frames a second new and 12.4 old on average.
- The show's drawing in lunarlauren/lunarlauren could not be read from this run; compared with `public/playseafoam/art/yunoire.webp`.

Known weak spots: those listed under "even scallops" below, except the flank, the patch at the back of her shoulder and the shade that closes at once; the scallops where her right sleeve meets the chest are ragged very close up; very close up a scale can still show a tiny nick at the thigh in the stroke.

## 2026-12-27, scales up to the pearl belt, and a lighter frame

- Her scales began in the middle of her thighs, so between belt and tail she was one blank pink sack, in view on the menu, while she sings and from behind in play. They now start fine just under the pearl belt, grow over the hips and run into the tail in unbroken rows. Belt and bodice now read as a top, everything below as a tail. The small step where the edge of the suit stood off the tail is gone. Colours, face, hair and every movement are the same; hips the same but for that edge.
- How: only drawing. Hips, bodice and tail ask one function for the scales (`scl_`). Hips and tail are two meshes that swing against each other, so near the edge of the suit the place in the pattern is read off the ring of the tail that lies under it, and the last stretch of the suit is laid onto that ring.
- Where to adjust it: "scales up to the pearl belt" at the end of the `gfx.js` part of `mod.py`. `RISE` is the first row that shows and over how many rows they grow, `SC`, `SL`, `SK` number, length and thickness as before. `hC`, `tY`, `tK`, `hV`, `hR` describe the ring; without them the rows break at the thigh, worst in the stroke. If the belt moves (`BY`, `BA` in `model.js`), change the last line of `hips_` too.
- **Speed.** The scales alone cost about 1.7 ms a frame, so the same amount had to come off: pearls and front hair stored every corner of every triangle separately. `weld` in `model.js` joins equal points when the game loads, 53,500 points became 9,200, same picture. Together the new build is 1.9 ms a frame faster than the old one, give or take 0.5 (`duel.py`).
- New checks: `seam.py`, `duel.py` (see README).
- Checked: front, three-quarter, side and back, at rest, swimming, singing, diving and at phone size; t3 levels 1, 3 and 5 at 4/4, level 8 at 3/4; board ends 'dive', 3; 115,300 triangles; hair 1.88 ms in `shot3.py`; game speed 1.0; `real.py`, three runs each in turn, 12.7 frames a second new and 12.5 old on average.
- The show's drawing in lunarlauren/lunarlauren could not be read from this run; compared with `public/playseafoam/art/yunoire.webp`.

Known weak spots: those listed under "even scallops" below; very close up a scale can still show a tiny nick at the thigh in the stroke; from the side in the stroke her back dips slightly behind the hips.

## 2026-12-26, planes in her face, living movement, a lighter frame (Lauren's request)

Lauren asked for better face geometry, realistic animation and faster real-time drawing.

**Face.** The skull was one even egg, so from the three-quarter her cheek was a straight line from temple to chin and in profile forehead and nose ran into each other. She now has a brow ridge, shallow eye sockets, high cheekbones with a soft hollow below, a rounded forehead and a dip at the bridge of the nose. Eyes, brows, lips and nose as drawn from the front are unchanged. No added mesh.
- Where to adjust it: `FORM` in `hands/upper.py`, one line per form (height, angle, how far, spread). Narrow spreads, or masking it with a step, bend or nick the eyes. `sh face.sh` rebuilds everything.

**Movement.** Still strictly treading water, no gestures. Everything used to run on even sine waves; now:
- Eyes rest on a spot, jump, and rest again; the head follows slowly and only part of the way. Lids fall fast and rise slower, sometimes twice.
- The hands scull in slightly different, shifting time and width, her chest gives with them, and her rise in the water follows the push of the hands. The tail's rhythm is a little uneven. Breath goes in faster than out.
- The head stays level while the body kicks under it, also in the swim stroke, where it used to nod with every pull, and it turns into a curve before the shoulders.
- Singing, the mouth moves in uneven syllables with held notes and short breaths instead of opening and closing evenly.
- Where to adjust it: "movement" in `siren/late.py` (`scull`, `wide_`, `breath`, `eye`, `sylS`). Her dice (`rn_`) are her own, so the game's random numbers are left alone.

**Speed.** Main thread per frame, drawing left out: 2.4 and 2.6 ms new, 3.5 and 4.0 old (`cpu.py`).
- Normals of hair, tail and fins are worked out straight on the arrays (`vnorm`); fins and tail use tables worked out once (`FINT`, `RING`).
- She is no longer drawn into the shadow map: nothing near her can show that shadow, and her own flat colours ignore it.

- New checks: `cont.py`, `move.py`, `cpu.py`, `gpu.py` (see README). `gpu.py` shows the sea and the shadow pass as the next largest costs.
- Checked: front, three-quarter, side and back, at rest, swimming, singing, diving and at phone size; t3 levels 1, 3 and 5 at 4/4, level 8 at 3/4; board ends 'dive', 3; 115,192 triangles; hair 1.64 ms; game speed 1.0; `real.py`, four runs each in turn, 11.8 frames a second new and 11.4 old on average; `cost.py` 112.5 ms a frame new and 120.5 old.

Known weak spots: those listed under "even scallops" below, except that the far brow has not been looked at again.

## 2026-12-26, even scallops along the whole neckline

- The scalloped edge of her suit, in plain view on the menu, was uneven: broad waves on the chest, a stretch with none at the armpit, small torn spikes on the sleeves and a slit at the bust from the side. It is now one row of even, slightly smaller scallops all the way round, over both arms and across the back. The edge of the sleeves lies more level, so chest and sleeves read as one line. Everything else on her and every movement are the same.
- Why it happened: the scallops were counted by distance from the middle on the chest and by angle round the arm, neither of which is the length of the edge on her skin.
- How: when the game loads, the line where suit meets skin is walked once round on the mesh itself, and each point near it gets its place along the line and the depth of the cut there (attribute `sk`, `vK` in the shader). No added mesh, nothing extra per frame.
- Where to adjust it: "scallops" in `siren/model.js`. `HALF` is how many scallops from the middle of the chest to the middle of the back (a whole number), `DEEP` how deep they are; above about `.021` they stick out like horns at the outline of the arm. `vec2(.56,-.8285)` with `.148` is the slope of the sleeve's edge; the same numbers stand in the shader and in "scallops" (`e2`), so change both. Triangles with two equal corners must be skipped on the walk (`c[0]===c[1]`), or it turns back halfway and one side has no scallops.
- Tried and dropped: starting the drawn shade of the chest lower (`cv` from `.56`) against the smudge on her left flank. The smudge stayed and the edge of the shade got wavier.
- New checks: `cuff.py index.html old.html`, the edge very close all the way round, singing too; `flank.py index.html old.html`, shade on bodice and flanks from ten angles.
- Checked: front, three-quarter, side and back, at rest, swimming, singing, diving and at phone size; t3 levels 1, 3 and 5 at 4/4, level 8 at 3/4; board ends 'dive', 3; 115,202 triangles; hair 1.09 ms; game speed 1.0; `real.py`, four runs each in turn, 11.7 frames a second new and 11.8 old on average (level within its spread); `cost.py` 118.3 ms a frame new and 120.0 old.
- The show's drawing in lunarlauren/lunarlauren could not be read from this run; compared with `public/playseafoam/art/yunoire.webp`.

Known weak spots: from the front three-quarter a smudge of shade shows on her left flank under the armpit, and its lower end at the waist is ragged; from exactly the side a loose, square patch of shade shows at the back of her left shoulder; seen from the front a thin strip of shade runs down the outer edge of her left sleeve; from the side the wrist still has a slight dip where hand and forearm meet; at some moments of the wave the last bit of the long hair still runs out thin from just behind the side; seen level from the side and very close, the front hair ends above the ear in a small square corner; in profile the inner end of the far brow is slightly ragged where it runs over the bridge of the nose; the edge of the shade on her cheek is slightly wavy very close up; a tiny dash can still show just outside the corner of the closed mouth; singing, from exactly ahead and very close, a hair-thin pale slit can show inside the mouth; from straight ahead in the stroke her face points down into the water, so mostly hair shows; the shade on the chest closes quickly as she turns toward the light.

## 2026-12-26, a real pearl belt

- Her pearl belt was a lumpy, bluish cord: pearls crowded into each other at her sides, big and small ones at random, and on her right side the strand sank into her waist and simply stopped. The hanging end was a row of loose beads. It is now one strand of even, round, pearl-white pearls that touch, lies all the way round her, dips softly toward her left hip, and ends there in a short drop with one pear-shaped pearl. Each pearl has one crisp crescent of shade and a small glint. Everything else on her and every movement are the same.
- Why it happened: the pearls were set at equal angles, not equal steps, and laid on the hips only, while at the back right the bodice lies outside the hips. They were also stiff, so they did not follow the bend of her waist.
- How: the line of the strand is felt out on hips and bodice together and the pearls strung along it by length; they are skinned like the waist under them. One mesh, instead of a mesh and an unused outline. 1,200 triangles and three draw calls fewer.
- Where to adjust it: "Pearl belt" at the end of `siren/model.js`. `PR` is the size of a pearl, `BY` the height of the strand and how far it dips, `BA` where the drop hangs. `PR*.62` is how far the pearls stand off her skin: less and they sink in again. `S_` are the pearls of the drop.
- New check: `belt.py index.html old.html`, the belt up close all the way round, singing and in the stroke, two builds under each other.
- Checked: front, three-quarter, side and back, at rest, swimming, singing, diving and at phone size; t3 levels 1, 3 and 5 at 4/4, level 8 at 3/4; board ends 'dive', 3; 115,276 triangles; hair 1.12 ms; game speed 1.0; `real.py`, six runs each in turn, 12.7 frames a second new and 12.5 old on average; `cost.py`, eighteen frames sampled each, 117.6 ms a frame new and 118.2 old.
- The show's drawing in lunarlauren/lunarlauren could not be read from this run; compared with `public/playseafoam/art/yunoire.webp` (she wears no belt there).

Known weak spots: at some moments a small smudge of shade shows on her left flank under the armpit from the front three-quarter; from the side the wrist still has a slight dip where hand and forearm meet; the scallops on the sleeves look smaller and less even than those on the bodice; seen from the front a thin strip of shade runs down the outer edge of her left sleeve; at some moments of the wave the last bit of the long hair still runs out thin from just behind the side; seen level from the side and very close, the front hair ends above the ear in a small square corner; in profile the inner end of the far brow is slightly ragged where it runs over the bridge of the nose; the edge of the shade on her cheek is slightly wavy very close up; a tiny dash can still show just outside the corner of the closed mouth; singing, from exactly ahead and very close, a hair-thin pale slit can show inside the mouth; a small loose patch of shade still shows on her right sleeve at the armpit from exactly the side; the far sleeve's scallops are ragged up close; from straight ahead in the stroke her face points down into the water, so mostly hair shows; the shade on the chest closes quickly as she turns toward the light.

## 2026-12-26, elbows bend in a true curve

- Seen from the front three-quarter and from ahead, treading water, each elbow had a step: the upper arm ended in a ledge and the forearm started beside it, with a hard fold in the crook and a lump at the back. In the swim stroke the elbows were blunt corners. The arm now runs round the elbow in one curve at even thickness, and the edge of shade follows it. Where the hands go, how they scull, stroke and sing, the length and thickness of the arms, sleeves and colours are the same.
- Why it happened: a single helper bone took the whole bend, so the rings of the arm were squeezed flat on either side of it.
- How: three helper bones per arm (14, 12, 16 and 15, 13, 17) at a quarter, half and three quarters of the bend, laid along one curve with the corner of the elbow as its handle. Same mesh; four more bones.
- Where to adjust it: `ELB` in `siren/model.js` and `BEND_` in `hands/upper.py` are how far above and below the corner the curve begins; keep them the same number. Smaller is a sharper elbow (below about `.10` the crook folds again), larger is rubbery. This replaces the `.010` offset of the elbow helper and the old `BEND_` of `.19` from "arms bend in one curve". The name `BEND` is taken by the hair.
- New check: `slv.py index.html old.html`, sleeves, armpits and elbows up close from the front as on the menu, builds under each other.
- Checked: front, three-quarter, side and back, at rest, swimming, singing, diving and at phone size; t3 levels 1, 3 and 5 at 4/4, level 8 at 3/4; board ends 'dive', 3; 116,588 triangles; hair 1.25 ms; game speed 1.0; `real.py`, six runs each in turn, 10.1 frames a second new and 10.1 old on average; `cost.py`, fourteen runs each in turn, 136.7 ms a frame new and 137.2 old (runs of six swing by 3% either way).
- The show's drawing in lunarlauren/lunarlauren could not be read from this run; compared with `public/playseafoam/art/yunoire.webp`.

Known weak spots: from the side the wrist still has a slight dip where hand and forearm meet; the scallops on the sleeves look smaller and less even than those on the bodice; seen from the front a thin strip of shade runs down the outer edge of her left sleeve; at some moments of the wave the last bit of the long hair still runs out thin from just behind the side; seen level from the side and very close, the front hair ends above the ear in a small square corner; in profile the inner end of the far brow is slightly ragged where it runs over the bridge of the nose; the edge of the shade on her cheek is slightly wavy very close up; a tiny dash can still show just outside the corner of the closed mouth; singing, from exactly ahead and very close, a hair-thin pale slit can show inside the mouth; a small loose patch of shade still shows on her right sleeve at the armpit from exactly the side; the far sleeve's scallops are ragged up close; from straight ahead in the stroke her face points down into the water, so mostly hair shows; the shade on the chest closes quickly as she turns toward the light.

## 2026-12-26, proper hands, joined to the arm

- Her hands, in plain view on the menu, read as rubber gloves: a ledge where each hand was stuck onto the forearm, a torn, spiky cuff, a thumb that stood off the palm like a claw, fingers that melted into one mitten and chips of shade from every fold of the scan. The hand now grows out of the forearm in one line, the thumb lies closer to the fingers, one crisp line of shade parts the fingers, the back of the hand is flat colour, and the sleeve ends in a clean, softly scalloped edge. Where the hands go and how they scull, stroke and sing is the same.
- How: the root of the hand bends toward the elbow (`bd` in `arm2.js`). Pose, curl and bend are worked out on the graphics card, where the hand used to be rebuilt, normals included, in every frame. Same mesh.
- Where to adjust it: in `hands/cut2.py`, `THUMB` is how far the thumb closes toward the fingers and the first angle of finger 1 in the two pose lines how far it lifts out of the palm (positive: the claw is back); `gaps` marks the flanks that face a neighbour. In `arm2.js`, `EVEN` is how much the shading is evened out (0 brings the chips back) and `smoothstep(-.075,.015` where the bend lies. In `model.js`, `.964+.010*abs(sin(an*2.))` is the cuff; deeper than `.015` its corners stick out at the outline like horns. The hands' shade colour is now the skin's own, `vec3(.70,.76,.93)`; keep them the same.
- New check: `hands.py index.html old.html`, hands and cuffs very close, treading water, singing and in the stroke, two builds under each other, lifted out of the sea.
- Checked: front, three-quarter, side and back, at rest, swimming, singing, diving and at phone size; t3 levels 1, 3, 5 and 8 at 4/4; board ends 'dive', 3; 116,582 triangles; hair 0.89 ms; game speed 1.0; `real.py`, six runs each in turn, 16.0 frames a second new and 15.8 old on average; `cost.py` 94.3 ms a frame new and 95.8 old.
- When merging `boarding.html`, give `git merge-file` real files: an old version piped in with `<(git show ...)` counts as empty and gives false conflicts.
- The show's drawing in lunarlauren/lunarlauren could not be read from this run; compared with `public/playseafoam/art/yunoire.webp`.

Known weak spots: from the side the wrist still has a slight dip where hand and forearm meet; with the elbow bent toward you the forearm is short and slightly angular; at some moments of the wave the last bit of the long hair still runs out thin from just behind the side; seen level from the side and very close, the front hair ends above the ear in a small square corner; in profile the inner end of the far brow is slightly ragged where it runs over the bridge of the nose; the edge of the shade on her cheek is slightly wavy very close up; a tiny dash can still show just outside the corner of the closed mouth; singing, from exactly ahead and very close, a hair-thin pale slit can show inside the mouth; a small loose patch of shade still shows on her right sleeve at the armpit from exactly the side; the far sleeve's scallops are ragged up close; from straight ahead in the stroke her face points down into the water, so mostly hair shows; the shade on the chest closes quickly as she turns toward the light.

## 2026-12-26, long hair is a panel from the side too

- From the side, treading water, her long hair was a thin cord from the waist down: a flat sheet hanging exactly square to her back, seen on its edge. Below the shoulders the sheet now cups gently round her back and turns a little on its length, so from the side it is a broad, wafting panel with its lit outside and its darker lining in one crisp line. Swimming it does the same, more quietly. Length, width of the panels, colour, the hair on her head and every other movement are the same.
- In numbers (`wide.py`, 60 moments, from the waist down): seen from the sides it looks 0.21 wide on average, 0.13 before, and is a cord (under .10) 6% of the time, 31% before. All round, 4% instead of 8%. The price: from behind it looks 0.31 wide instead of 0.36, because it curves.
- How: each row of the table `hsP` is bent and turned once a frame. The partings are painted by place on the sheet (`U_`), so they bend with it. No added mesh, and the hair physics are untouched.
- Where to adjust it: "long hair cups round her back" near the end of the `gfx.js` part of `mod.py`. `CUP` is the bend from edge to edge, `TURN` how far the sheet turns, `OFF` how far it steps away from her back for that. More `TURN` (`.45`) is wider still from the side but a cord from the three-quarter behind, which is close to the view in play; turned without a cup, the cord only moves to another angle. The last number of `TURN` takes her sway out of the turn; without it the two cancel at some moments. Panels must be layered along the bend (`C_`, `S_`), or the dark lining breaks through in scribbles.
- New checks: `turn.py index.html old.html`, long hair from ten sides all round, two builds; `wide.py index.html old.html`, how wide it looks, in numbers.
- Checked: front, three-quarter, side and back, at rest, swimming, singing, diving and at phone size; t3 levels 1, 3 and 5 at 4/4, level 8 at 3/4; board ends 'dive', 3; 116,580 triangles; hair 0.87 ms new and 0.79 old (`hc.py`), 0.90 in `shot3.py`; game speed 1.0; `real.py`, three runs each in turn, 15.8 frames a second new and 15.4 old on average; `cost.py` 94.9 ms a frame new and 96.0 old. `pts.py`: no broken points.
- The show's drawing in lunarlauren/lunarlauren could not be read from this run; compared with `public/playseafoam/art/yunoire.webp`.

Known weak spots: at some moments of the wave the last bit of the long hair still runs out thin from just behind the side; seen level from the side and very close, the front hair ends above the ear in a small square corner; in profile the inner end of the far brow is slightly ragged where it runs over the bridge of the nose; the edge of the shade on her cheek is slightly wavy very close up; a tiny dash can still show just outside the corner of the closed mouth; singing, from exactly ahead and very close, a hair-thin pale slit can show inside the mouth; a small loose patch of shade still shows on her right sleeve at the armpit from exactly the side; the far sleeve's scallops are ragged up close; from straight ahead in the stroke her face points down into the water, so mostly hair shows; the shade on the chest closes quickly as she turns toward the light.

## 2026-12-26, ears with a slim notch and a short second point

- The second point of each ear was a big hook that curled up beside her cheek, like a fish fin or a tusk, in view on the menu from every side. As in the show's drawing it is now short and nearly straight, runs alongside the blade and is parted from it by a slim, rounded notch. Her face reads narrower and calmer. The long blade, its angle, the sweep, face, hair shape, colours and every movement are the same.
- With the hook gone, a small square chip of darker shade showed on the hair just below the ear. That is the end of the front hair passing behind the ear; it was darker than the long hair it lies on. Both are now exactly the same shade (100, 216, 219 on screen).
- How: only the outline of the ears in `siren/model.js` and one shade in `siren/hairs.js`. No added mesh.
- Where to adjust it: "Ears" in `model.js`. `LOW` is the second point, `NX`, `NY` the bottom of the notch (the point where blade and second point part is looked up from it, so move it only there), `un` the lower edge and `A2` its middle line, which has to end just inside `LOW`. A rounder `un` brings the hook back. In `hairs.js`, `vec3(.983,1.054,1.022)` matches the end of the front hair to `hairD`'s shade in `mod.py`; if one changes, change the other.
- `ear.py index.html old.html` now compares two builds and also shows her whole face.
- Checked: front, three-quarter, side and back, at rest, swimming, singing, diving and at phone size; t3 levels 1, 3, 5 and 8 at 4/4; board ends 'dive', 3; 116,586 triangles; hair 1.00 ms; game speed 1.0; `real.py`, three runs each in turn, 12.9 frames a second new and 12.9 old on average; `cost.py` 114.0 ms a frame new and 114.2 old.
- The show's drawing in lunarlauren/lunarlauren could not be read from this run; compared with `public/playseafoam/art/yunoire.webp`.

Known weak spots: seen level from the side and very close, the front hair ends above the ear in a small square corner; from exactly the side treading water the long hair is still a thin ribbon; in profile the inner end of the far brow is slightly ragged where it runs over the bridge of the nose; the edge of the shade on her cheek is slightly wavy very close up; a tiny dash can still show just outside the corner of the closed mouth; singing, from exactly ahead and very close, a hair-thin pale slit can show inside the mouth; a small loose patch of shade still shows on her right sleeve at the armpit from exactly the side; the far sleeve's scallops are ragged up close; from straight ahead in the stroke her face points down into the water, so mostly hair shows; the shade on the chest closes quickly as she turns toward the light.

## 2026-12-26, lashes and brows in clean strokes

- The winged lash met her eye with a lump and a step, worst when she blinked, when it hung there like a hook; and each brow was one even strip with a torn, square inner end. The lash is now one stroke that swells along the lid and sweeps past the eye into a fine point, also with the eyes shut. The brows are a little fuller, rounded at the inner end and drawn out to a point at the temple. Eye shape, iris, rainbow, the line and arch of the brows, everything else on her and every movement are the same.
- Why it happened: lid and wing were two shapes laid over each other, the wing with a round blob as its root.
- How: only drawing, in the skin shader in `siren/model.js`. No added mesh.
- Where to adjust it: "upper lash" in `model.js`. `lx` is the line the lash follows, `.0085` how far the wing curves up, `.1380` where it ends, `.0028` and `.0080` in `lh` its thickness at the inner and outer corner. In "brow", `.0072` is half its thickness and `be` the rounded end; without the `max` with `-bs` a hairline runs from brow to brow.
- New check: `ink.py index.html old.html`, lashes and brows up close from five sides, half shut, shut, singing and small, two builds under each other.
- Tried and dropped: laying one smooth surface under the cheeks to steady the slightly wavy edge of their shade. No visible difference.
- Checked: front, three-quarter, side and back, at rest, swimming, singing, diving and at phone size; t3 levels 1, 3 and 5 at 4/4, level 8 at 2/4 (it varies from run to run, only drawing changed); board ends 'dive', 3; 116,496 triangles; hair 0.84 ms; game speed 1.0; `real.py`, three runs each in turn, 12.3 frames a second new and 12.2 old on average; `cost.py` 110.9 ms a frame new and 109.7 old (within its spread).
- The show's drawing in lunarlauren/lunarlauren could not be read from this run; compared with `public/playseafoam/art/yunoire.webp`.

Known weak spots: in profile the inner end of the far brow is slightly ragged where it runs over the bridge of the nose; the edge of the shade on her cheek is slightly wavy very close up; a tiny dash can still show just outside the corner of the closed mouth; singing, from exactly ahead and very close, a hair-thin pale slit can show inside the mouth; a small loose patch of shade still shows on her right sleeve at the armpit from exactly the side; the far sleeve's scallops are ragged up close; from straight ahead in the stroke her face points down into the water, so mostly hair shows; the shade on the chest closes quickly as she turns toward the light; exactly edge-on the long hair is still a thin ribbon.

## 2026-12-26, a real nose

- From the front and the three-quarter, as on the menu, she had hardly any nose: a flat face with a torn little dash above the lips. As in the show's drawing, the side of the nose away from the light is now one slim wedge of shade from the bridge down to the wing, with a small flat shadow under the tip. It turns with the light, and it joins the shade on her cheek instead of lying darker on top of it. Eyes, brows, lips, jaw, profile line, colours and every movement are the same.
- Why it happened: only a short mark under the tip was drawn, and it was torn to splinters by the folds of the scanned nostrils.
- How: in `hands/upper.py` the nose is laid onto one plain surface, a ridge that falls to the cheek on either side, nostrils flattened onto it; in the skin shader in `siren/model.js` the shade is drawn (`nS`) and goes through her light (`cSh`). No added mesh.
- Where to adjust it: in `model.js`, `.0215` and `.0050` are how far the wedge reaches to the side at the wing and at the bridge, `.0620` how high it climbs, `.02,.20` in `nk` how far the light has to stand to the side before it shows. `n2` is the shadow under the tip. In `upper.py`, `NW` is half the width of the nose at each height. `zL`, the depth of the midline, is unchanged.
- New check: `nose.py index.html old.html`, the nose from eleven sides, singing, and the face small.
- Tried and dropped: tucking the lower lip further behind the upper at the corner of the mouth, against the tiny dash there. The dash stayed and the singing mouth got nicked corners. The dash is the far inside of the mouth seen through a slit.
- Checked: front, three-quarter, side and back, at rest, swimming, singing, diving and at phone size; board ends 'dive', 3; 116,498 triangles; hair 1.46 ms; game speed 1.0; `real.py`, six runs each in turn, 10.8 frames a second new and 10.9 old on average (single runs 9.6 to 12.0, so level); `cost.py` 130.0 ms a frame new and 132.9 old. t3 levels 1, 3 and 5 at 4/4 in two of three runs, level 8 at 3/4 or 4/4; the first run lost one ship on level 5. `t3seed.py` gives the same result in old and new for all six seeds, 4/4 each, so that was luck.
- The show's drawing in lunarlauren/lunarlauren could not be read from this run; compared with `public/playseafoam/art/yunoire.webp`.

Known weak spots: a tiny dash can still show just outside the corner of the closed mouth; singing, from exactly ahead and very close, a hair-thin pale slit can show inside the mouth (it was there before); the edge of the shade on her cheek is slightly wavy very close up; a small loose patch of shade still shows on her right sleeve at the armpit from exactly the side; the far sleeve's scallops are ragged up close; from straight ahead in the stroke her face points down into the water, so mostly hair shows; the shade on the chest closes quickly as she turns toward the light; exactly edge-on the long hair is still a thin ribbon.

## 2026-12-26, clean shade on her neck

- On the menu a torn pale chip sat where her neck meets her left shoulder, and from the three-quarter the shadow under her jaw hung down in zigzag drips and ended in a blob at the nape. Her chin now throws one soft, rounded shadow with a crisp edge that rises to the ear, and the shade on the side of her neck runs on into the chest, or thins out to a point as she turns toward the light. The smudge at the back of the shoulder in profile is gone too. Face, shape, colours and every movement are the same.
- Why it happened: the shadow under the jaw was two shapes laid over each other, one of them measured on the coarse mesh; and on the slope from neck to shoulder no drawn shape applied, so the folds of the mesh showed.
- How: only drawing, in the skin shader in `siren/model.js`. The shadow is one curve round the neck (`je`), and the slope is filled from the neck and the shoulder's ball (`yk`), back included, never from the mesh. No added mesh.
- Where to adjust it: `1.220` in `je` is how low the chin's shadow falls, `.100` how fast it rises to the ear. `60.*cn*cn` with `.150` in `cd` is the curve where the shoulder's light begins; it has to stay above the outline of the slope until about `.13` from the middle, or the pale chip returns. Above `1.235` that curve is off, or the underside of the jaw goes light. The `.6` beside `nq` closes the neck's shade together with the chest's. `nq` must not be multiplied by 4 like the rest: it then outweighs the shadow under the jaw.
- New check: `collar.py index.html old.html`, neck and shoulder slope from all sides, singing and in the stroke, two builds under each other.
- Checked: front, three-quarter, side and back, at rest, swimming, singing, diving and at phone size; t3 levels 1, 3 and 5 at 4/4, level 8 at 3/4; board ends 'dive', 3; 116,498 triangles; hair 1.26 ms; game speed 1.0; `real.py` 12.6 and 11.9 frames a second new, 12.9 and 11.5 old; `cost.py` 114.1 ms a frame new and 113.8 old (within its spread).
- The show's drawing in lunarlauren/lunarlauren could not be read from this run; compared with `public/playseafoam/art/yunoire.webp`.

Known weak spots: very close up the drawn shadow under the nose has ragged ends from the three-quarter; a small loose patch of shade still shows on her right sleeve at the armpit from exactly the side; the far sleeve's scallops are ragged up close; from straight ahead in the stroke her face points down into the water, so mostly hair shows; a small step is left in the parting just above the point; the shade on the chest closes quickly as she turns toward the light; exactly edge-on the long hair is still a thin ribbon.

## 2026-12-26, a clean mouth when she sings

- Singing, her mouth was a torn black bar with a ragged edge and square ends, and seen from the water, looking up at her, it was almost empty: a broken black line around pale patches. It is now one clean dark shape between her lips that opens and closes with the song, from every side, above and below. The tiny dash under her chin while singing is gone, and so is the one beside the corner of her closed mouth. At rest lips, seam, nose and profile are the same, and so is every movement.
- Why it happened: only the inside of the mouth was coloured, point by point in the mesh, whose rim is coarse; and roof, throat and cheeks behind it had the colour of skin.
- How: only drawing, in the skin shader in `siren/model.js`. The mouth is drawn where the skin has moved to (`vM.xz`), as the eyes are drawn, and covers the rim of the lips. No added mesh.
- Where to adjust it: "The mouth is drawn where the skin has moved to". `MW` is half its width, `yu` and `yl` the edges of the opening. They must stay outside the rim of the lips in the mesh, also half open (`sing` swings between .5 and 1 in play), or the torn edge returns. The long `step` line below it darkens throat, roof and cheeks by place: wider than `.056`, or `.043` below 1.340, black specks show on the jaw; darkening whatever faces backwards instead puts specks under the eyes.
- New check: `mouth.py index.html old.html`, the singing mouth very close from eight directions and half open, two builds under each other.
- Checked: front, three-quarter, side and back, at rest, swimming, singing, diving and at phone size; t3 levels 1, 3 and 5 at 4/4, level 8 at 2/4 (it varies from run to run, only drawing changed); board ends 'dive', 3; 116,500 triangles; hair 0.76 ms; game speed 1.0; `real.py` 16.0 and 16.0 frames a second new, 16.2 and 15.4 old; `cost.py` 97.8 ms a frame new and 97.3 old (within its spread).
- The show's drawing in lunarlauren/lunarlauren could not be read from this run; compared with `public/playseafoam/art/yunoire.webp`.

Known weak spots: very close up the drawn shadow under the nose has ragged ends from the three-quarter; from straight ahead in the stroke her face points down into the water, so mostly hair shows; a small step is left in the parting just above the point; the shade on the chest closes quickly as she turns toward the light, and from one angle while singing a small chip shows at the waist; exactly edge-on the long hair is still a thin ribbon; a small chip can show at the armpit where sleeve and bodice meet.

## 2026-12-26, a parted crown instead of ribs

- Seen from ahead or above, most of all in the swim stroke, the top of her head was a stack of cross stripes, like a ribbed shell or a turban. It is now plain, flat mint with one fine parting that runs from the point over her brow back over the crown, and only the front sweep keeps its strand lines, as in the show's drawing, where the hair is big flat shapes. Shape, hairline, shine, colour, long hair and every movement are the same.
- Why it happened: each of the four panels on either side of her head carried two strand lines, and nothing showed where they part.
- How: only drawing, in the hair shader in `siren/hairs.js`. The panel number now sits in the texture coordinate (`u+2*pn`), and the lines are drawn on the front panel only (`vH.y<1.5`). No added mesh.
- Where to adjust it: "her parting" in `siren/hairs.js`. `.0575*smoothstep(-.125,.008,vL.z)` is where the panels of both sides meet; it follows `PART`, so move the two together. `.0021` is half its width. It has to run out before the point (`.128,.085`): further forward the two front flaps overlap and the line gets a step. Drawn by panel instead of by place, it breaks up where panels lap.
- New check: `dome.py index.html old.html`, the crown from ahead, the sides, above and behind through a stroke, two builds under each other.
- Checked: front, three-quarter, side and back, at rest, swimming, singing, diving and at phone size; t3 levels 1, 3, 5 and 8 at 4/4; board ends 'dive', 3; 116,496 triangles; hair 0.97 ms new and 1.00 old (`hc.py`); game speed 1.0; `real.py` 11.1 and 11.4 frames a second new, 11.2 and 9.9 old; `cost.py` 132.4 ms a frame new and 135.7 old (level).
- The show's drawing in lunarlauren/lunarlauren could not be read from this run; compared with `public/playseafoam/art/yunoire.webp`.

Known weak spots: from straight ahead in the stroke her face points down into the water, so mostly hair shows; very close up a small step is left in the parting just above the point; singing, a tiny dark dash shows under her chin when seen from level or below; the shade on the chest closes quickly as she turns toward the light, and from one angle while singing a small chip shows at the waist; exactly edge-on the long hair is still a thin ribbon; a small chip can show at the armpit where sleeve and bodice meet.

## 2026-12-26, one line of shade from bodice to tail

- The line between light and shade down her side broke in two places, in view on the menu: it jumped sideways with a loose patch at the pearl belt, and again, with a notch or a stray chip, where the suit ends on the tail. It now runs as one clean line from the ribs over the hips into the scales, treading water, singing and swimming. The faint darker rim along hips and tail is gone, so they are the same flat pink as the bodice. Shape, scales, belt, colours and every movement are the same.
- Why it happened: bodice, hips and tail are three meshes that overlap, and each worked out its light from its own surface.
- How: all three ask one formula how far a point is turned to the light (`GIRTH`, "one line of shade from bodice" at the end of the `gfx.js` part of `mod.py`). At the top it is the bodice's round column, at the bottom the tail's own section and direction. No added mesh.
- Where to adjust it: `low_` is where the hips hand over to the tail; over a shorter stretch than `-.52` to `.25` the line gets an S-bend on the menu. The last line of `girth` must keep the bodice's column (`WAIST`), or a bump of shade shows at the ribs when she sings. The body turns a little against the tail, so points are measured along the tail's own axes (`tX`, `tZ`). `bodyL` sets the light on whichever part is drawn first; set by one part only, the others are a picture behind.
- New check: `hip.py index.html old.html`, where bodice, hips and tail meet, from nine views, two builds under each other.
- Checked: front, three-quarter, side and back, at rest, swimming, singing, diving and at phone size; t3 levels 1, 3 and 5 at 4/4 on the final build, level 8 at 1/4 (it went from 1/4 to 4/4 between runs). One earlier run lost a ship on level 5; `t3seed.py` gives the same result in the old and new build for all six seeds, 4/4 each, so that was luck. Board ends 'dive', 3; 116,592 triangles; hair 1.14 ms; game speed 1.0; `real.py` 11.1 and 11.5 frames a second new, 11.3 and 10.6 old; `cost.py` 130.6 ms a frame new and 133.5 old (level).
- The show's drawing in lunarlauren/lunarlauren could not be read from this run; compared with `public/playseafoam/art/yunoire.webp`.

Known weak spots: from straight ahead in the swim stroke the crown still reads as ribbed; singing, a tiny dark dash shows under her chin when seen from level or below; the shade on the chest closes quickly as she turns toward the light, and from one angle while singing a small chip shows at the waist; a pixel-wide step can still show very close up where the tail comes out of the suit; exactly edge-on the long hair is still a thin ribbon; a small chip can show at the armpit where sleeve and bodice meet.

## 2026-12-26, long hair ends in one soft, whole edge

- The ends of her long hair still came apart: splinters and a notch at the tip in the close view on the menu, a nibbled edge and dog-eared corners from behind, stray thin strings from the three-quarter under water. The hair now runs out in one smooth line to a broad, soft end, from every side, treading water, swimming, singing and diving. Length, colour, partings, the S from the side and the hair on her head are the same.
- Why it happened: eleven overlapping panels each worked out the sheet for themselves, with their own sway, their own curve across and a straight extension at the end, so their edges never quite met.
- How: the sheet is worked out once a frame in one table (`hsP`: a row every half length of hair, a column per guide strand), and every panel reads its points from it. Each row is pulled onto one plain curve across her back. No added mesh, and the hair physics are untouched.
- Where to adjust it: "long hair ends, one surface" at the end of the `gfx.js` part of `mod.py`. `LEAF` is how much the sheet draws in toward the end (`.38` is a long thin point, too narrow), `HEM` how much shorter the sides are, `FIT` how plain the curve across is, `SPAN` how much the sway differs from side to side (the old `.34` to `.7` folded the sheet into corners). The outward side of the sheet starts from her head's own "down" (`headM`); started from the world's "down" it flips while she lies flat, and the hair goes dark for part of the stroke. These replace `hem` and `drift` from the older "ends of the long hair" entry for everything below the shoulders.
- New checks: `stroll.py [page.html]`, long hair from four sides over one stroke; `pts.py`, whether any point of the hair breaks in 2,400 frames of hard steering at four frame rates (0). `tread.py` now waits after resizing: its first small picture could come out blank teal, in old builds too.
- Checked: front, three-quarter, side and back, at rest, swimming, singing, diving and at phone size; t3 levels 1, 3 and 5 at 4/4, level 8 at 3/4; board ends 'dive', 3; 116,502 triangles; hair 1.10 ms new and 1.11 old (`hc.py`); game speed 1.0; `cost.py` 131.1 and 130.3 ms a frame new, 130.4 and 130.9 old; `real.py`, eight alternating runs, 10.9 frames a second new and 11.1 old on average (single runs spread from 9.8 to 12.2, so level). `stress.py` 0.32, 0.82, 0.32 and 0.36: it measures only the physics, which did not change.
- The show's drawing in lunarlauren/lunarlauren could not be read from this run; compared with `public/playseafoam/art/yunoire.webp`.

Known weak spots: from straight ahead in the swim stroke the crown still reads as ribbed; the shade line down the side of her hips has small steps in it, in view on the menu; singing, a tiny dark dash shows under her chin when seen from level or below; exactly edge-on the long hair is still a thin ribbon; the shade on the chest closes quickly as she turns toward the light; a small chip can show at the armpit where sleeve and bodice meet.

## 2026-12-26, sloping, rounded shoulders

- Her shoulders ran out level from the neck and dropped off at a corner, square like a coat hanger, and their outline was a row of straight pieces, in plain view on the menu. They now fall in one soft slope from neck to arm with a round turn at the end, so she reads as slimmer and her neck as longer. A loose chip of shade on the outer edge of her left shoulder is down to a hairline. Arms, sleeves, neckline, chest and every movement are the same.
- How: the top of the shoulder is lowered and the root of the neck raised a little; then only the faces over the top of the shoulder are split in four and rounded off, weights included. About 2,000 more triangles in the whole scene.
- Where to adjust it: "Her shoulders" in `hands/upper.py`. `SLOPE` is how far down, where, how wide; `TRAP` the same, up, at the neck. The peak of `SLOPE` nearer the neck than about .22 leaves a bump at the end of the shoulder. In `siren/model.js` the `.3` in `qb` keeps the outside of the shoulder in the light; at 1 the chip returns. Starting the arm's own shade later (`av`) makes the chip bigger, not smaller.
- New check: `shv.py index.html old.html`, shoulders treading water, singing and in the stroke, two builds under each other.
- Checked: front, three-quarter, side and back, at rest, swimming, singing, diving and at phone size; t3 levels 1, 3 and 5 at 4/4, level 8 at 3/4; board ends 'dive', 3; 116,594 triangles, hair 1.35 ms, game speed 1.0, `real.py` 13.0 and 13.5 frames a second new, 12.7 and 13.3 old, `cost.py` 114.5 ms a frame new and 113.2 old (within its spread).
- The show's drawing in lunarlauren/lunarlauren could not be read from this run; compared with the written description.

Known weak spots: singing, a tiny dark dash shows under her chin when seen from level or below (the lining of the mouth coming through; it was there before); a notch or a few fine points can still show at the tip of the long hair, most from the three-quarter under water on the menu; from straight ahead in the swim stroke the crown still reads as ribbed; the shade line down the side of her hips has small steps in it; the shade on the chest closes quickly as she turns toward the light; a small chip can show at the armpit where sleeve and bodice meet.

## 2026-12-26, arms bend in one curve

- Her arms, in plain view on the menu and in the swim stroke, were made of straight pieces with corners: a kink above and below each elbow, a dented crook, and an edge of shade that broke with them. Upper arm, elbow and forearm are now one smooth line that bends in a round curve, and the shade follows it. Length, sleeves, shoulders, hands and every movement are the same; width as before, a touch slimmer right at the elbow.
- How: the scanned mesh bunches dozens of points at the elbow and leaves long bare stretches beside it. From a little below the shoulder to the wrist it is swapped for a plain tube of even rings, sewn onto the edge loop that was there. 460 more triangles in the whole scene.
- Where to adjust it: "Her arms from below the shoulder" in `hands/upper.py`. `RAD` is the thickness from shoulder to wrist, `RT` where the rings lie, `BEND_` how far the bend spreads (`.26` is smoothest but looks like rubber). In `siren/arm2.js` the elbow helper sits `.010` inside the corner; at the old `.030` the crook gets a dent on either side. `smoothstep(.37,.71,at)` in `siren/model.js` turns the light over the same stretch; keep it in step with `BEND_`.
- New check: `arms.py index.html old.html`, arms from seven sides treading water, singing and in the stroke, two builds under each other.
- Checked: front, three-quarter, side and back, at rest, swimming, singing, diving and at phone size; t3 levels 1, 3, 5 and 8 at 4/4; board ends 'dive', 3; 114,560 triangles, hair 1.16 ms, game speed 1.0, `real.py` 12.1 and 12.5 frames a second new, 12.6 and 12.3 old, `cost.py` 119.5 ms a frame new and 120.0 old.

Known weak spots: a notch or a few fine points can still show at the tip of the long hair, most from the three-quarter under water on the menu; from straight ahead in the swim stroke the crown still reads as ribbed; the outline of the shoulder is slightly angular up close; the shade on the chest closes quickly as she turns toward the light; a small pink chip can show at the armpit where sleeve and bodice meet; very close up a tiny dash can still show just outside the corner of the mouth, and the drawn shadow under the nose has ragged ends.

## 2026-12-26, nose, lips and chin from the side, and a clean mouth

- From the side and three-quarter her nose ran in one slope down to a tiny notch of a mouth, like a beak. The nose now turns in under its tip, both lips stand out with a small dip below them, and the chin comes forward under them. At rest the lips close: a stray thin line used to cut through them and run past the corners. Singing, the open mouth is one dark shape; a skin-coloured wedge used to fill half of it. A small dark nick at the jaw is gone. Eyes, brows, jaw line and the width and height of the mouth are the same.
- How: the smoothing between nose, lips and cheek had melted the profile away. `zL` in `hands/upper.py` adds the missing depth after it. The nick was one skin point on each side taken for the lining of the mouth (`LONE`). No added mesh.
- Where to adjust it: `zL` (height, depth on the midline, chin to nose tip) and `_wL`, how far to the sides it reaches. Lips deeper than about .1745 make her pout like a duck when she sings. `gum` is what turns dark when she sings: picked by depth instead of by neighbours, it spilled onto the lips in spikes. `fz` in `siren/model.js` gives what lies between the lips the shade of the lips.
- New checks: `muz.py [page.html]`, nose, lips and chin very close from six sides, at rest and singing; `hands/mid.py`, her midline in numbers.
- Checked: front, three-quarter, side and back, at rest, swimming, singing, diving and at phone size; t3 levels 1, 3 and 5 at 4/4, level 8 at 3/4; board ends 'dive', 3; same mesh, 114,002 triangles, hair 1.15 ms, game speed 1.0, `real.py` 12.5, 12.7, 12.8 and 12.0 frames a second new, 12.6, 13.1, 12.0 and 11.9 old, `cost.py` 109.0 ms a frame new and 109.2 old.

Known weak spots: a small notch or a few fine points can still show at the tip of the long hair, most from the three-quarter under water on the menu; from straight ahead in the swim stroke the crown still reads as ribbed; the outline of shoulder and elbow is slightly angular up close; the shade on the chest closes quickly as she turns toward the light; very close up a tiny dash can still show just outside the corner of the mouth, and the drawn shadow under the nose has ragged ends.

## 2026-12-26, bodice and flank in flat colour, one line of shade

- In the swim stroke a hard-edged square of shade sat in her armpit, and bodice, hips and tail had a pale lilac haze from below, as if airbrushed; a softer version of both showed at rest. She is now flat pink with one crisp line of shade that runs the length of her side and on into the arm. The shade is the same purple from sleeve to tail: below the belt it used to be a different one. The haze is gone from the hands too, and with it a salmon patch where hips meet tail.
- How: from the side, the back and in the swim stroke, where the drawn chest shape switches off (`lC.z`), the torso fell back on the mesh, which is stretched there. It is now worked out per pixel as a plain round column (`cb`, `nb` in `siren/model.js`). The glow from below (`fB`) is deleted everywhere, and the soft darker rim (`fR`) is off on skin and bodice. No added mesh.
- Where to adjust it: `nb` in `siren/model.js` (width by height, `.120` the depth, `.55` how far the top turns up). `cb` must keep its `1.-smoothstep(-.05,.20,lC.z)`: without it the front gets a step in the shade on the bodice. The shade colour is `vec3(.70,.76,.93)` in `skinM`, `suitM` and, in `mod.py`, `tail`; keep the three the same.
- New check: `pit.py`, flank and armpit through one stroke, from both sides and from below.
- Checked: front, three-quarter, side and back, at rest, swimming, singing, diving and at phone size; t3 levels 1, 3 and 5 at 4/4, level 8 at 2/4 (it varies from run to run, only drawing changed); board ends 'dive', 3; same mesh, 114,084 triangles, hair 1.1 ms, game speed 1.0, `real.py` 13.4 and 13.8 frames a second new, 13.4 and 12.9 old, `cost.py` 105.9 ms a frame new and 106.1 old.

Known weak spots: a small notch or a few fine points can still show at the tip of the long hair, most from the three-quarter under water on the menu; from straight ahead in the swim stroke the crown still reads as ribbed; the outline of shoulder and elbow is slightly angular up close; the shade on the chest closes quickly as she turns toward the light; from exactly the side the mouth looks slightly notched.

## 2026-12-26, long hair curves in profile

- From the side her long hair was a stiff, straight blade from nape to tip, treading water and swimming. As in the show's drawing, where it bows out and swings back in, it now hangs in a slow S: it follows the small of her back, curves away and comes in again, and that curve travels down to the ends. Swimming, it ripples gently over her back. Width, thickness, length, colour and the view from the front are the same.
- How: the finished sheet is moved toward or away from her back, the same for every panel at the same height, so nothing opens between them. The curve is worked out once a frame in a table of 80 numbers (`WT`). The hair physics are untouched. No added mesh.
- Where to adjust it: `WAVE` at the end of the `gfx.js` part of `mod.py`: how far it stands off on average, how deep the curve is, how many curves fit in the length, speed. Keep the second number close to the first, or the hair sinks into her back. The curve must be looked up where a point really lies, cut included (`cut*kc`); taken once per panel, the ends come apart into a fringe.
- New check: `prow.py`, the long hair from exactly the side and three-quarter back over one slow wave, swimming and singing.
- Checked: front, three-quarter, side and back, at rest, swimming, singing, diving and at phone size; t3 levels 1, 3, 5 and 8 at 4/4; board ends 'dive', 3; same mesh, 114,090 triangles; this machine was slower than usual: hair 1.41 ms new and 1.36 old in `hc.py`, 2.3 to 2.9 ms new and 2.4 old in `shot3.py`; game speed 1.0, `real.py` 8.2 and 8.9 frames a second new, 8.7 and 8.1 old. `stress.py` gives 0.82 at 30 frames a second for one moment (random steering, 0.5% of the time over .3); it measures only the physics, which did not change.

Known weak spots: a small notch or a few fine points can still show at the tip of the long hair; seen from below in the swim stroke the shade under the arm is still a hard-edged patch, and a soft pale glow shows on the bodice there; the hands still have a faint glow from below; the shade on the chest closes quickly as she turns toward the light; from straight ahead in the swim stroke the crown still reads as ribbed.

## 2026-12-26, front hair runs straight to the ear

- From the three-quarter and the side her front hair hung down in front of the ear as a flap with a blunt corner on the cheek, and read as a swim cap. It also cut off the winged lash and the end of the brow. As in the show's drawing, the sweep now runs in one line from the parting past the end of the brow to the top of the ear and tucks in behind it. The temple is clear and the whole lash shows. Parting, crown, long hair and face are the same.
- With the temple clear, a faint dotted pale seam showed at the root of the ear. It was there before, under the hair: the shader took a power of a number that dips just below zero along that edge. `max(vE.y,0.)` in `earM` in `siren/model.js` keeps it away.
- Where to adjust it: first panel of `PN` in `siren/hairs.js`, points 6 to 9 (`[.805,-.110,.53]` to `[.95,-.46,-.20]`), and the last two points of `NEAR` and `SWEEP`. Lower at `[.97,-.255,.05]` leaves a thin spike in front of the ear seen from the front; lower at `[.915,-.175,.29]` makes the edge bulge like a bowl from the side; all of it higher and she looks slicked back from the front.
- New check: `temple.py index.html old.html`, temple and ear up close from six sides, two builds under each other.
- Checked: front, three-quarter, side and back, at rest, swimming, singing, diving and at phone size; t3 levels 1, 3 and 5 at 4/4, level 8 at 3/4; board ends 'dive', 3; same mesh, 114,098 triangles, hair 1.2 ms, game speed 1.0, `real.py` 12.4 and 12.8 frames a second new, 12.5 and 12.1 old, `cost.py` 118.9 ms a frame new and 119.4 old.

Known weak spots: from exactly the side the long hair is a thin, straight blade, and a small notch can show at its tip; seen from below in the swim stroke the shade under the arm is still a hard-edged patch, and a soft pale glow shows on the bodice there; the hands still have a faint glow from below; the shade on the chest closes quickly as she turns toward the light; from straight ahead in the swim stroke the crown still reads as ribbed.

## 2026-12-26, one big sweep of front hair

- From the front, as on the menu, her front hair read as a cap or a tiara: two mirrored flaps with a row of white saw-teeth across them and an airbrushed glow at the bottom. As in the show's drawing, the parting now lies off the middle, over her left eye: one big flat sweep bows down across the forehead to her right temple, and a narrow, straight one falls on her left. The colour is flat, and the shine is one slim glint on each side.
- Length, width, crown, ears, face and long hair are the same. No added mesh.
- Where to adjust it: `siren/hairs.js`. `PART` is how far the parting lies off the middle and `shift` how that fades out toward ears and crown; fading out higher up (`(y-.25)/.45`) puts an S-bend in the hairline and the strand lines. `SWEEP` and `NEAR` are the hairline on the big and the small side, before `shift` moves them. The notch in the cap has to follow the parting (`-.42` inside the `exp`), or a blunt strip fills the point. The glint is `b`, `y0` and `hi` in the shader; `.056` there centres it on the parting. `fB=0.` switches the glow off.
- Checked: front, three-quarter, side and back, at rest, swimming, singing, diving and at phone size; t3 levels 1, 3 and 5 at 4/4, level 8 at 3/4; board ends 'dive', 3; 114,002 triangles, hair 1.1 ms, game speed 1.0, `real.py` 13.2 and 13.5 frames a second new, 13.3 and 13.4 old, `cost.py` 107.0 ms a frame new and 106.1 old (within its spread).
- `face2.py` prints an error about `close` after it has saved its picture; harmless.

Known weak spots: her front hair still ends in a corner in front of the ear, with the long hair starting behind it; from exactly the side the long hair is a thin blade, and a small notch can show at its tip; seen from below in the swim stroke the shade under the arm is still a hard-edged patch, and a soft pale glow shows on the bodice there; the hands still have a faint glow from below; the shade on the chest closes quickly as she turns toward the light; swimming, a bit of hair overlaps the root of the ear.

## 2026-12-26, sleeves and neckline

- Her sleeves were the one airbrushed part of her: a soft lilac glow over the pink, a jagged shade that broke up toward the shoulder, a loose chip of shade by the armpit, and scallops that shrank to ragged spikes in the fold, most of it in plain view on the menu. The arms are now flat pink with one crisp edge of shade from shoulder to wrist, and the scallops run round sleeve, bodice and sleeve in one row of about even size.
- How: the arm is shaded per pixel as a plain round limb, lit with her key light as seen from each upper arm and forearm (`lA`, worked out once a frame from the bones). The scallops are counted along the edge itself (`u`) instead of by angle round the chest. No added mesh.
- Where to adjust it: "Her arms: a plain round limb" in `siren/model.js`. `av` is where the arm takes over from chest and shoulder: without its `1.5*min(pp+.04,0.)` a hook of shade runs from the arm into the chest, and without `smoothstep(-.16,-.13,pp)` it spills onto the waist. In the neckline `42.` is the width of the scallops (a whole number has to fit round the sleeve: `.5235*42/3.1416` = 7) and `.022` their depth. The curve that ends the shade on the chest (`cd`) now drops into the armpit (`.347`, `2.8`).
- Checked, on the build together with "round crown" below, which landed at the same time: front, three-quarter, side and back, at rest, swimming, singing, diving and at phone size; t3 levels 1, 3 and 5 at 4/4, level 8 at 3/4; board ends 'dive', 3; same mesh, about 114,000 triangles, hair 1.5 ms, game speed 1.0, `real.py` 10.7 and 10.4 frames a second new, 10.3 and 10.1 old, `cost.py` 149.5 ms a frame new and 149.8 old.

Known weak spots: from the front her front hair still sits close and smooth like a cap, where the show has one big loose sweep; seen from below in the swim stroke the shade under the arm is still a hard-edged patch; the hands and the bodice still have a faint glow from below that the sleeves no longer have; a small notch can show at the tip of the long hair, and from exactly the side it is a thin blade; the shade on the chest closes quickly as she turns toward the light; swimming, a bit of hair overlaps the root of the ear.

## 2026-12-26, round crown

- The top of her head was a flat box with square corners: from behind, which is how the game shows her, and in the close view on the menu. A ledge also showed on both sides where the long hair begins. As in the show's drawing, the head of hair is now an egg: it draws in above the temples, stands slightly higher in the middle, and runs into the long hair in one line. It is no wider anywhere, and the face, ears, length and colour are the same.
- How: all hair on her head goes through `HX`, so cap, front panels and the top of the long hair changed together. The skull under it has room to spare. No added mesh.
- Where to adjust it: `EGG` and `DOME` above `HX` in `siren/model.js` (how much it draws in from the sides and from front and back, and how high it stands). The point of the parting was lowered to match (first two points of `PN` in `siren/hairs.js`), and the notch in the cap behind it is `-.42`: at `-.36` a blunt strip of cap fills the point. The ledge was the roots of the long hair sitting too deep: `mix(-.004,.004` in `mod.py`. A slower start there (`s/1.25`) leaves a ragged bright patch on the crown.
- New checks: `sil.py`, the outline of the hair on her head in numbers; `t3seed.py index.html old.html`, levels 1, 3 and 5 with the same random numbers in both builds, which shows whether a lost level in `t3.py` is luck or the build; `hc.py index.html old.html`, hair cost of two builds in turn.
- Checked: front, three-quarter, side and back, at rest, swimming, singing, diving and at phone size; board ends 'dive', 3; about 114,000 triangles; hair 1.07 ms new and 1.04 old; game speed 1.0, on the final build 12.2 frames a second new and 12.1 old, six alternating runs. t3, two runs: levels 1, 3, 5 and 8 at 4/4, then on the final build level 5 at 3/4 and level 8 at 3/4. With the same random numbers both builds play identically, 4/4 on levels 1, 3 and 5 in six rounds, so that is luck. `stress.py` 0.32, 0.74, 0.32 and 0.41 against 0.32, 0.39, 0.32 and 0.38 in the old build; the 30 frames a second case run by itself gives 0.46 new and 0.53 old, and the time spent over .3 is the same, so it is one chance moment, but keep an eye on it.

Known weak spots: in profile a slight corner is left at the back of the skull; from above, a tiny bright nick can show at the crown (smaller than before); a small notch can still show at the tip of the long hair, and from exactly the side it is a thin blade; seen from below in the swim stroke the shade under the arm is still a hard-edged patch; a small nick of shade can show at the edge of the far sleeve, whose scallops are ragged up close, and the outline of that shoulder is slightly angular; swimming, a bit of hair overlaps the root of the ear; the inner end of the brow is slightly stepped very close up.

## 2026-12-26, ends of the long hair are one clean edge

- The ends of her long hair parted into a fringe of thin points, seen from the front three-quarter and the side, worst under water on the menu, and slits could open along the edge at her shoulder. Every panel twisted, narrowed and ended by itself. From the nape down the panels now run together into one flat sheet with one smooth, softly pointed edge. It still wafts, and width, colour and partings are the same.
- How: each panel reads its place from the same surface through the guide strands (`w.k`), so neighbours meet exactly, and its length from one line across her back. No added mesh. `at()`, the curve through the guide strands, is written out per axis, which more than pays for it: same result, less time.
- Where to adjust it: "long hair ends" at the end of the `gfx.js` part of `mod.py`. `hem` is the edge: `.965` the length, `.0036` how much shorter the sides are, `.016` the depth of the soft points (`.050` turned them into needles). `(u-.13)/.24` is where the panels join (later: slits open at the shoulder again).
- New check: `ends.py`, the ends up close from eight sides at four moments, and swimming.
- Checked: front, three-quarter, side and back, at rest, swimming, singing, diving and at phone size; `stress.py` 0.32 to 0.52, as the strands themselves are unchanged; board ends 'dive', 3; about 114,100 triangles; hair 1.06 ms new and 1.41 old, four alternating runs; game speed 1.0, 12.7 frames a second new and 11.6 old. t3 on the final build, three runs: levels 1 and 3 always 4/4, level 5 4/4, 4/4 and 3/4, level 8 1/4, 3/4 and 4/4. The old build does the same (level 5 4/4 and 3/4, level 8 1/4 and 4/4): luck, only drawing changed.
- The show's drawing is also in this repo, `public/playseafoam/art/yunoire.webp`, for runs that cannot open the other one.

Known weak spots: a small notch can still show at the tip of the long hair, and from exactly the side it is a thin blade; seen from below in the swim stroke the shade under the arm is still a hard-edged patch; a small nick of shade can show at the edge of the far sleeve, whose scallops are ragged up close; the shade on the chest closes quickly as she turns toward the light; swimming, a bit of hair overlaps the root of the ear; the inner end of the brow is slightly stepped very close up.

## 2026-12-26, chest and shoulder shade

- Seen from the front, as on the menu, the shade on her chest was a loose, ragged patch by her left shoulder that came away from the neck and changed shape with every small turn. As in the show's drawing, it is now one clean shape: the split between light and shade leaves the side of her neck, runs down across the chest and on down the bodice to the belt. The bare shoulder beyond it stays in the light behind one smooth curve.
- How: chest and shoulder are worked out per pixel, like the neck, instead of from the mesh. The neck's light turns gradually from head to chest, so the two stay joined when she turns her head. From far round her right side the mesh shading still takes over (`lC.z`). No added mesh; to pay for it, eyes, mouth and face shadow are no longer worked out for pixels that are not on her face (same picture).
- Where to adjust it: "Chest and shoulder, worked out per pixel" in `siren/model.js`. `.40` is how close to the neck the split starts, `12.5` how far in it lies, `.220` and `2.2` the curve along the shoulder, `smoothstep(-.34,-.04` how soon the shade closes as she turns toward the light. The part of `cd` with `.070-p.x` lets the shade run up into the neck's; without it a pale strip shows there.
- New checks: `chest.py`, chest and shoulders from ten angles in a row, and `side.py`, the same from both sides.
- Checked: front, three-quarter, side and back, at rest, swimming, singing, diving and at phone size; t3 levels 1, 3 and 5 at 4/4, level 8 at 3/4; board ends 'dive', 3; same mesh, about 114,000 triangles, hair 1.4 ms, game speed 1.0, `cost.py` 97.7 ms a frame new and 97.8 old, `real.py` 15.0 and 14.9 frames a second new, 14.9 and 14.8 old.

Known weak spots: under water on the menu the long hair's ends can part into a few narrow points from the three-quarter; seen from below in the swim stroke the shade under the arm is still a hard-edged patch; a small nick of shade can show at the edge of the far sleeve, whose scallops are ragged up close; the shade on the chest closes quickly as she turns toward the light; swimming, a bit of hair overlaps the root of the ear; the inner end of the brow is slightly stepped very close up.

## 2026-12-25, eyes: plain yellow, rainbow when she sings, new shape (Lauren's requests)

- **No pupils.** Lauren: her irises are just yellow. No black slit, no pupil and no glint. Do not add them back, even where an older note says "slit".
- **Rainbow when she sings.** The iris opens wider and rainbow colours run down through it, then it goes back to yellow. Her lids now stay open while she sings, or the colours would be hidden.
- **Shape**, from the show's drawing: a flat, heavy upper lid, a deep half-moon of black below it, and a slim iris that hangs from the lid and narrows downward. This replaces the pointed almond.
- Where to adjust it: "eyes, drawn like the show" in `siren/model.js`. `base` is the lid, `.0430` the depth of the black, `hw` and `hu` the iris (first number at rest, second singing), `.45` how fast the colours run. `dreamy` in `mod.py` is how far the lids sit lowered.
- New check: `eyes.py`, eyes up close at rest, shut and singing.
- Checked: front, three-quarter and side, at rest, singing, eyes shut and at phone size; t3 levels 1, 3, 5 and 8 at 4/4; board ends 'dive', 3; about 114,100 triangles, hair 1.2 ms, game speed 1.0, frame rate level with the old build.

## 2026-12-25, front hair sweeps behind the ear

- From the side and three-quarter her front hair read as a swim cap: a flap that ended in a short spike on the cheek and saw-teeth in front of the ear, cut off from the long hair behind. As in the show's drawing, it now runs from the parting past the end of the brow, turns back at the temple, passes behind the ear and ends under the long hair. The strand lines follow the sweep.
- The pale band across the top of her forehead is gone (it was the inside of the front panels, which stood off her skin), so the hairline closes to a real point.
- Where to adjust it: `PN` in `siren/hairs.js`, first panel. Its first list is the hairline; keep its first five points steep, or it bows out into a bowl. `-.055` is how deep the end sinks under the long hair (less: a loose patch lies on top of it), `.075` how close the hair lies to the forehead at the parting. The part behind and below the ear is in shade (`a>1.55`); lit, it looks like an earring from the front.
- New check: `sweep.py`, front hair from ten sides, at rest and swimming.
- Checked: front, three-quarter, side and back, at rest, swimming, singing, diving and at phone size; t3 levels 1, 3, 5 and 8 at 4/4; board ends 'dive', 3; same mesh size, about 114,100 triangles, hair 1.3 ms, game speed 1.0, `cost.py` 99.7 ms a frame new and 100.3 old without a graphics chip. Body, tail, face and long hair unchanged.

Known weak spots: swimming, a bit of hair overlaps the root of the ear, and a small bright nick can show at the crown from straight above (both were there before); the inner end of the brow is slightly stepped very close up; under water on the menu the long hair's ends can part into a few narrow points from the three-quarter; the scalloped edge of the far sleeve is ragged up close from the three-quarter.

## 2026-12-25, face, slimmer long hair, open water in the intro (Lauren's requests)

- Lauren said her body looks fine now: leave body and tail alone unless something is broken.
- Face ("still wonky"): eyes are clean almonds with a rounder yellow iris, slit and small glint; one smooth tapered curve per brow; a small centred nose shadow; mouth line exactly on the seam, lips one quiet shade; no glow from below on the face. In `hands/upper.py` the folded lid layers lie on one smooth curve (they cut the iris) and the steps between nose, lips and cheek are softened.
- Long hair ("too much volume"): about a third slimmer, lies close to skull, nape and back. Do not widen or thicken it (`RX`, `RZ`, `SIDE`, `mx`, `hw`).
- Long hair colour ("the texture on the back of her hair is odd"): replaces the drawn shade shape. It is painted as one sheet by position across her back, with four slim partings. Do not add patches, bands or more strands.
- Intro: she could sit inside a reef the player had placed at her starting spot. `clearSpot` now finds open water for her and the camera. Rocks know their outline (`w`), so she stops at the stone while swimming too.
- New checks: `fz.py` face large, `fh.py` face and back hair, `intro.py` intro with reefs on her spot (first picture: before), and swimming at a rock.
- Checked: t3 levels 1, 3 and 5 at 4/4, level 8 at 3/4; `stress.py` 0.32 to 0.45; hair 1.2 ms; about 114,100 triangles; game speed 1.0.

## 2026-12-25, tail fins

- Her tail fins were striped leaves with chopped, blunt ends, flat as a board from the side, and stuck to the tail at a single pinched point. Each is now one wide pale web: the end of the tail widens and flattens into it, her tail's pink runs out over it in long points along the folds, the edge is a row of round scallops like her suit, and the outer end is a long, fine tip. The web is hollowed like a hand and a slow wave runs round its edge, so it no longer reads as a board from the side.
- How: the pink and the fold lines are drawn in the shader; the mesh is slightly smaller than before. The tail's scales fade out just before the fins.
- Where to adjust it: "tail fins, drawn like the rest of her" at the end of the `gfx.js` part of `mod.py`. `FE` is how much shorter the inner side is, `FS` the depth of the scallops, `FB` how hollow the fan is, `FR` the height of the wave (`.17` across the whole width folded the tips over into blunt ends, so the wave dies out toward the outer tip), `FPT` how far the pink runs out. The widening of the tail is `e` in `tail.set` in `tail.js`.
- Checks: `fins.py` now hides rocks and ships, which used to stand in the way. New: `cost.py`, the cost of a frame for two builds in turn.
- Checked: front, three-quarter, side and back, at rest, swimming, singing, diving and at phone size; t3 levels 1, 3, 5 and 8 at 4/4; board ends 'dive', 3; about 114,000 triangles (1,250 fewer), hair cost level with the old build (1.5 ms); game speed 1.0; frame rate in `real.py` level within its spread (13.1 new, 13.4 old, seven alternating runs), and `cost.py` gives 95.7 ms a frame new and 99.5 old without a graphics chip.

Known weak spots: exactly edge-on the fins are still thin, and very close up a pinprick of shade can show in the fork between them; seen from the front three-quarter and the side the long hair's ends can still part into a few narrow points, worst under water on the menu; in the swim stroke the front hair reads as a ribbed helmet from ahead; singing, seen from the front, a small ragged bit of shade can show at the neckline by her left armpit; a hairline of shade can still show at her right armpit on the menu, and the outline of the shoulder is slightly angular up close; the inside of a tightly bent elbow has a small notch; the front edge of the long hair is a straight line in profile; a faint change of tone can show across the hips and at the belt very close up.

## 2026-12-25, long hair holds together

- Her long hair broke apart while she swam. On slow devices (about 15 frames a second or less), and whenever a rock or the edge of the sea stopped her, it burst into long strands across the whole screen. At normal speed its ends were torn apart once a stroke. It now stays one sheet of panels at every speed, also against rocks and in hard turns.
- Why it happened: the bend rule turned one length and left the next where it was, so every turn stretched the one below (`BEND`, from "long hair in dives" below); at slow frame rates the hair took a whole frame of her movement in one yank; a dead stop left it flying on over her head; and head and tail pushed it out to whichever side was nearest, which split it down the middle.
- Where to adjust it: "the long hair holds together" and the parts after it at the end of the `gfx.js` part of `mod.py`. `STRETCH` is how far a length may be drawn out, `HOME` how firmly the hair returns to the middle of her back, `SIDE` the least room between neighbours across her back (more: wider, stiffer sheet), `EASY` how much faster or slower than her it may move (more: it flies forward again when she is stopped).
- New checks: `fan.py`, how far neighbouring lengths part while she swims, turns, dives and sings, with pictures of the worst moments; `stress.py`, the same with random steering at four frame rates (furthest apart, old and new: 0.69 and 0.32 at 60 frames a second, 0.85 and 0.49 at 30, 28,711 and 0.34 at 15, 82,147 and 0.41 at 7; the sheet is about .15). Run `stress.py` after any change to the hair's motion: the other checks swim in open water at a steady pace and did not show this. `fins.py`, tail fins up close.
- Checked: front, three-quarter, side and back, at rest, swimming, singing, diving, against rocks and at phone size; t3 levels 1, 3, 5 and 8 at 4/4; board ends 'dive', 3; same mesh, about 115,300 triangles, hair cost level with the old build (1.0 ms, alternating runs), game speed 1.0, 17.5 frames a second new and 17.2 old without a graphics chip, three alternating runs. Only hair motion changed.

Known weak spots: seen from the side the tail fins are thin blades, and foreshortened they read as separate leaves with blunt ends; seen from the front three-quarter and the side the long hair's ends can still part into a few narrow points; in the swim stroke the front hair reads as a ribbed helmet from ahead; singing, seen from the front, a small ragged bit of shade can show at the neckline by her left armpit; a hairline of shade can still show at her right armpit on the menu, and the outline of the shoulder is slightly angular up close; the inside of a tightly bent elbow has a small notch; the front edge of the long hair is a straight line in profile; a faint change of tone can show across the hips and at the belt very close up.

## 2026-12-25, bodice

- Her chest ended in a hard, pointed corner in profile and at three-quarter, and the shade on the suit broke into separate chips below the neckline. The bodice is now one soft, rounded form that runs into the waist, and the split between light and shade that starts at her neck runs on down it to the belt in one line, as in the show's drawing.
- How: `upper.py` evens out ribcage and bust as one surface; vertices, faces and bone weights are the same. In `model.js` the bodice shades as a round column as wide as she is.
- Where to adjust it: `BUST` at the top of `hands/upper.py` (evening out around her, up and down, height of the swell, where it sits). `WAIST` in `siren/model.js` is how far in the shade lies at the belt, `hw` her half width at each height (change it if the torso changes), `cap` how the strip runs out toward the armpit: a hard limit there gives the shade a square top seen from just right of front.
- New checks: `bod.py`, the bodice from all sides, at rest, singing and swimming; `sing.py`, the bodice from ten angles in a row, to see that the shade stays one strip.
- Checked: front, three-quarter, side and back, at rest, swimming, singing, diving and at phone size; t3 levels 1, 3 and 5 at 4/4 (level 8 at 3/4 and 2/4 in two runs; it varies by luck); board ends 'dive', 3; same mesh, about 115,300 triangles, hair 1.5 ms, game speed 1.0, 12.0 frames a second new and 11.6 old without a graphics chip, three alternating runs.
- Looked at and left alone: the show's hair is far wider, but Lauren asked for a straight column (see "long hair and tail fins" below).

Known weak spots: seen from the front three-quarter and the side the long hair's ends can still part into a few narrow points; in the swim stroke the front hair reads as a ribbed helmet from ahead; singing, seen from the front, a small ragged bit of shade can show at the neckline by her left armpit; a hairline of shade can still show at her right armpit on the menu, and the outline of the shoulder is slightly angular up close; the inside of a tightly bent elbow has a small notch; the front edge of the long hair is a straight line in profile; a faint change of tone can show across the hips and at the belt very close up.

## 2026-12-25, scales, and one line from hip to tail

- Her tail, the largest thing in view while she swims, was one blank pink tube, and at the hips the torso ended in a visible cut edge that stood off it. The tail now carries rows of drawn scales: one crisp crescent of shade under each, large at the thighs, smaller toward the fins, fading in below the hips. Hips and tail are one smooth outline, and light and shade run on across the joint.
- How: the scales are drawn in the shader, no added mesh; from far away they soften before they can flicker. The lower edge of the torso follows the swing of the tail (`hipB`) and takes over its shading.
- Where to adjust it: "scales on her tail" in `mod.py`. `SC` is how many go round, `SL` their length, `SK` the thickness of the crescent, `(k-3.)/4.` where they begin and how fast they grow. The first five points of `tailR` in `tail.js` keep the tail just inside the torso above the joint; wider there, it pokes through in patches.
- New check: `tailv.py`, hips and tail from all sides, at rest, singing, swimming and as in play.
- Checked: front, three-quarter, side and back, at rest, swimming, singing, diving and at phone size; t3 levels 1, 3, 5 and 8 at 4/4; board ends 'dive', 3; same mesh, about 115,250 triangles, hair 1.0 ms, game speed 1.0, frame cost level with the old build (62.1 ms old, 61.2 ms new without a graphics chip, five alternating runs).

Known weak spots: seen from the front three-quarter and the side the long hair's ends can still part into a few narrow points; in the swim stroke the front hair reads as a ribbed helmet from ahead; the shade on the bodice under the bust is a blocky patch; a hairline of shade can still show at her right armpit on the menu, and the outline of the shoulder is slightly angular up close; the inside of a tightly bent elbow has a small notch; the front edge of the long hair is a straight line in profile; a faint change of tone can show across the hips very close up.

## 2026-12-25, shoulders and neckline

- Her shoulders and chest were one blank blue shelf, with smudges and bright patches at both armpits, and the neckline broke there: the sleeves started lower than the bodice, with a ragged wedge of skin between. The suit now has one even scalloped edge that runs from sleeve to bodice to sleeve. As in the show's drawing, the split between light and shade runs from the neck on down across the chest with a crisp edge, and the shoulder is a round form of its own.
- How: near the shoulder the shading no longer comes from the mesh. The chest shades as a plain column and the shoulder as a ball that runs on into the arm. Only drawing code changed.
- Where to adjust it: "chest and shoulders, drawn as two plain forms" in `siren/model.js`. `12.5` is how far in the shade starts (more: closer to the middle; under about 10 it comes loose from the neck and reads as a chip). `pit` is the fold of the armpit, which must follow the chest, or a dark spike climbs from it. The neckline is `e1` (bodice), `e2` (sleeve) and `.07` (how softly they join); `38.` is the width of the scallops in front of the armpit.
- New check: `sho.py`, shoulders, armpits and neckline up close from all sides, singing and swimming.
- Checked: front, three-quarter, side and back, at rest, swimming, singing, diving and at phone size; t3 levels 1, 3, 5 and 8 at 4/4; board ends 'dive', 3; same mesh, about 115,250 triangles, hair 1.3 ms, game speed 1.0 and frame rate level with the old build when run in turn.

Known weak spots: a hairline of shade can still show at her right armpit on the menu; seen from below in the swim stroke the shade under the arm is a hard-edged patch; the outline of the shoulder is slightly angular up close; from the front three-quarter and the side the long hair's ends can still part into a few narrow points; a faint lighter band can still show below the crown for a moment as she lifts her head; in the swim stroke the front hair reads as a ribbed helmet from ahead; a step shows on the suit at the hip where tail and torso meet; the inside of a tightly bent elbow has a small notch; the front edge of the long hair is a straight line in profile; the tail is one plain pink surface with nothing drawn on it.

## 2026-12-25, long hair in dives and turns of pose

- Whenever she changed pose her long hair crumpled. Starting a dive, it stayed behind in the water and was thrown over the back of her head; coming up, its lower half folded like a dropped towel; as her head lifted in the swim stroke it sank into her neck and left a ledge across the back of the head; and treading water it could buckle into a zigzag. It now goes with her in one long curve and trails out behind.
- How: the hair takes part in her rise and fall (`CARRY`), can only turn so far from one bone to the next (`BEND`), stays behind the nape (`NAPE`), and its rest shape is about as long as the hair itself (`REST`; it was a quarter shorter, which is what made it buckle).
- Where to adjust it: "diving, coming up, setting off" at the end of the `gfx.js` part of `mod.py`. `CARRY` lower: it is left behind again. Third value of `BEND` above 0: lumps at the nape in the stroke. `REST` back to 1.35: the zigzag returns.
- New checks: `setoff.py`, setting off, slowing down, diving and coming up step by step, with the sharpest bend printed (was up to 167 degrees, now about 55); `nape.py`, back of the head through one stroke; `zig.py`, how straight the hair hangs at rest (worst length 40 degrees a joint before, 6 now).
- Checked: front, three-quarter, side and back, at rest, swimming, singing, diving and at phone size; t3 levels 1, 3, 5 and 8 at 4/4; board ends 'dive', 3; same mesh, about 115,250 triangles, hair cost level with the old build (1.0 ms, alternating runs), game speed 1.0 and frame rate level with the old build when run in turn. Only hair motion changed.

Known weak spots: from the front three-quarter and the side the long hair's ends can still part into a few narrow points; a faint lighter band can still show below the crown for a moment as she lifts her head; in the swim stroke the front hair reads as a ribbed helmet from ahead; the bare shoulder has a soft smudge at its far edge and a small shaded nick at one armpit; a step shows on the suit at the hip where tail and torso meet; the inside of a tightly bent elbow has a small notch; the front edge of the long hair is a straight line in profile. `face2.py` ends in a Python error after saving its picture: the script, not the game.

## 2026-12-25, drawn shade on the long hair

- From behind, which is how the game shows her, her long hair was one blank mint sheet with thin lines. As in the show's drawing, it now carries one crisp, darker shape: a wavy edge at the shoulders, long points hanging toward the ends, running on from panel to panel, light above and below. It moves with the hair.
- The shade tone of the long hair is deeper (`.70,.81,.88`), close to the step between light and dark in the drawing. The shape uses the same tone as her normal shadow side, so there is still only one shading step.
- Where to adjust it: "drawn shade across the long hair" in `mod.py`. `tp` is the upper edge and `bt` the lower one, both counted down from the crown (0) to the tips (about 14); `4.4` and `2.2` are the length of the points, `.235` and `.41` how many there are. More or narrower points start to look like strings.
- New check: `shade.py`, the long hair from all sides at rest and swimming, and two phone screens as in play.
- Checked: front, three-quarter, side and back, at rest, swimming, singing, diving and at phone size; t3 levels 1, 3 and 5 at 4/4 (level 8 at 3/4); board ends 'dive', 3; same mesh, about 115,200 triangles, hair cost the same as the old build in the same run (2.4 ms on this slower machine), game speed 1.0 and frame rate level with the old build when run in turn.

Known weak spots: for a moment as she sets off from a standstill and lifts her head, the long hair folds at the nape and a bright strip shows across the back of her head (seen in `shade.py`, first swimming picture; it was there before, and the steady stroke is clean); from the front three-quarter and the side the long hair's ends can still part into a few narrow points; in the swim stroke the front hair reads as a ribbed helmet from ahead; the bare shoulder has a soft smudge at its far edge and a small shaded nick at one armpit; a step shows on the suit at the hip where tail and torso meet; the inside of a tightly bent elbow has a small notch; the front edge of the long hair is a straight line in profile.

## 2026-12-25, pointed hairline

- Her front hair ended in a round arch over the forehead, with a second band of cap below it, so it read as a bowl or a bonnet. As in the show's drawing, it now parts to a sharp point high on the forehead and runs nearly straight down past the ends of the brows, one wide panel a side.
- Seen past her forehead, the inside of the far hair was a streaky blue patch with shine on it. The inside is now one flat shade of her hair colour.
- Where to adjust it: `siren/hairs.js`. The first panel in `PN` is given by two edges: the first list is the hairline from parting to tip, the second the edge over the crown. Points further from the middle at the same height bow the line out into an arch again. `-.36` in the cap is the notch behind the point; without it the cap fills the point in.
- New check: `brow.py`, hairline and front hair up close from all sides, singing and swimming.
- Checked: front, three-quarter, side and back, at rest, swimming, singing, diving and at phone size; t3 levels 1, 3 and 5 at 4/4 (level 8 at 3/4); board ends 'dive', 3; same mesh size, about 115,200 triangles, hair 1.5 ms, game speed 1.0 and frame rate level with the old build when run in turn.

Known weak spots: from the front three-quarter and the side the long hair's ends can still part into a few narrow points; in the swim stroke the front hair reads as a ribbed helmet from ahead; the bare shoulder has a soft smudge at its far edge and a small shaded nick at one armpit; a step shows on the suit at the hip where tail and torso meet; the inside of a tightly bent elbow has a small notch; the front edge of the long hair is a straight line in profile; a sliver of cap can show right at the point of the parting up close.

## 2026-12-25, arms and elbows

- Her arms were even pipes that broke in a hard corner at the elbow, worst in the swim stroke, where the glide was a stiff diamond. The elbow now bends in a curve, the arm is slimmest just above it, fuller on the forearm and tapers to the wrist, and in the glide her arms reach forward long and nearly straight.
- How: a helper bone in each elbow (12 and 13) turns half as far as the forearm. The mesh is the same size.
- Where to adjust it: `tgt_` in `hands/upper.py` is the arm's thickness from shoulder to wrist; `.175` in "a round elbow" how much of the arm shares the bend; `.030` in `drawArm` (`siren/arm2.js`) how far the elbow cuts the corner (more: rounder, too much: rubbery). Do not add back an extra stretch during the reach: longer arms with the hand in the same place is what forced the elbows out.
- New check: `elbow.py`, her arms up close treading water, singing and through the swim stroke.
- Checked: front, three-quarter, side and back, at rest, swimming, singing, diving and at phone size; t3 levels 1, 3, 5 and 8 at 4/4; board ends 'dive', 3; about 115,300 triangles as before, hair 1.4 ms, game speed 1.0 and frame rate level with the old build when run in turn.

Known weak spots: from the front three-quarter and the side the hair ends can still part into a few narrow points; in the swim stroke the front hair reads as a ribbed helmet from ahead; a step shows on the suit at the hip where tail and torso meet; the inside of a tightly bent elbow has a small notch; the bare shoulder has a soft smudge at its far edge and a small shaded nick at one armpit; the front edge of the long hair is a straight line in profile. The show parts her hair to a sharp point high on the forehead, while the model has a round hairline.

## 2026-12-25, neck and jaw

- Her whole neck was one dark, smudged tube that ended in a hard collar line on the chest, so the head looked stuck on. Neck, throat and chest are now one skin. As in the show's drawing, the chin throws a small pointed shadow with a crisp edge, and one clean split between light and shade runs down the side of the neck. The jaw line reads from every side, also from below.
- Where to adjust it: "her neck, drawn the same way" in `siren/model.js`. `.034` and `.105` are the depth of the shadow under the jaw at the side and under the chin, `js` the part that moves with the light, `.38` how far down it may fall. `fB` in `flat` (`mod.py`) keeps the light from below off the neck; without it a seam shows in profile.
- New check: `neck.py`, neck and jaw up close from the front, both sides, above and below, singing and swimming.
- Checked: front, three-quarter, side and back, at rest, swimming, singing, diving and at phone size; t3 levels 1, 3 and 5 at 4/4 (level 8 at 3/4); board ends 'dive', 3; same mesh, about 115,300 triangles, hair 1.6 ms, game speed 1.0 and frame rate level with the old build when run in turn. Only drawing code changed.

Known weak spots: the elbow is a sharp corner in the swim stroke and the forearm is plain; from the front three-quarter the hair ends can still part into a few narrow points; the bare shoulder has a soft smudge at its far edge and a small shaded nick at one armpit; the front edge of the long hair is a straight line in profile. The show parts her hair to a sharp point high on the forehead, while the model has a round hairline.

## 2026-12-25, eyes

- **The show's drawing of Yunoire is in this repo:** `public/playseafoam/art/yunoire.webp`. Compare against it. Earlier runs could not open the copy in the other repo and worked from the written description.
- Her eyes sagged into teardrops toward the nose, with a steep lid and wide irises, so she looked angry and unlike the show. Now, as drawn there: a nearly flat, heavy lid, an even half-moon of black below it, and a slim yellow iris that hangs from the lid and narrows downward. The white glint is gone; the show has none.
- Brows sit closer to the lid and slope less. Closed eyes are a shallow curve, not a deep bowl.
- Where to adjust it: "eyes, drawn like the show" in `siren/model.js`. `base` is the lid from nose to temple (more difference: angrier), `.0420` the depth of the black, `.0115` and `.0340` half the width and the height of the iris.
- Checked: front, three-quarter, side and back, at rest, swimming, singing, diving, eyes shut and at phone size; t3 levels 1, 3, 5 and 8 at 4/4; board ends 'dive', 3; about 115,300 triangles as before, hair 1.3 ms, game speed 1.0 and frame rate level with the old build when run in turn.

Known weak spots: the shadow under the jaw ends in a hard collar line where neck meets chest; the elbow is a sharp corner in the swim stroke and the forearm is plain; from the front three-quarter the hair ends can still part into a few narrow points; the front edge of the long hair is a straight line in profile; a small shaded nick can show at one armpit. The show parts her hair to a sharp point high on the forehead, while the model has a round hairline. Her drawn ears point down and out, but Lauren asked for them angled up here, so leave them.

## 2026-12-25, crown and back of the head

- The long hair started as a flat slab on the back of her head: a hard corner at the crown in profile, a ragged step from above, and panels meeting in kinks. The top of every panel is now wrapped over the skull as a true arc, tucked in under the front hair, and handed over to the hair bones at the nape. The head reads as one round shape and the drawn strands run cleanly from crown to back.
- Where to adjust it: "crown" at the end of the `gfx.js` part of `mod.py`. `EX`, `EY`, `EZ` are the skull the hair lies on (smaller: the cap shows through), `wr` where the wrap lets go, `of` how far panels sit apart. If `of` or the lap opens too slowly, panels cut into each other at the nape.
- New check: `crown.py`, crown and nape up close from both sides, back and above, at rest and swimming.
- Checked: front, three-quarter, side and back, at rest, swimming, singing, diving and at phone size; board ends 'dive', 3; same mesh size, about 115,300 triangles, hair 1.5 ms, game speed 1.0 and frame rate level with the old build when run in turn. t3 levels 1 and 3 always 4/4; level 5 was 2/4 in the first run, so both builds were run six more times: 24 of 24 with this change, 22 of 24 without. Only drawing code changed; `t3.py` varies by luck. The show's art could not be opened in this run either.

Known weak spots: the elbow is a sharp corner in the swim stroke and the forearm is plain; the shadow under the jaw ends in a hard collar line where neck meets chest; the front edge of the long hair is a straight line in profile; from the front three-quarter the hair ends can still part into a few narrow points; a small shaded nick can show at one armpit.

## 2026-12-25, ends of the long hair

- Under water the ends of her long hair crumpled and split into thin strings, worst while treading water. The hair floated up into itself and folded, and each panel waved on its own beat. The panels now hang open, follow the same wave a moment apart so they stay lapped, turn gradually along their length and close in rounded ends that cup toward her.
- Where to adjust it: "hair ends" at the end of the `gfx.js` part of `mod.py`. The `-1.5` is how gently resting hair sinks: near zero or above, it folds up again. The `w.g*...` phases set how far apart neighbouring panels move: large values bring the strings back, zero makes the hair one stiff sheet.
- New check: `tip.py`, the hair ends from side, three-quarter back and back, treading water and after a swim, turn and stop.
- Checked: front, three-quarter, side and back, at rest, swimming, singing, diving and at phone size; t3 levels 1, 3, 5 and 8 at 4/4; board ends 'dive', 3; same mesh size, about 115,300 triangles, hair 1.6 ms, game speed 1.0 and frame rate level with the old build when run in turn. The show's art could not be opened in this run either.

Known weak spots: from the front three-quarter the hair ends can still part into a few narrow points at some moments; the elbow is a sharp corner in the swim stroke and the forearm is plain; the crown of the long hair has a straight-edged corner in profile, and its front edge is a straight line; a small shaded nick can show at one armpit; the shadow under the jaw ends in a hard collar line where neck meets chest.

## 2026-12-25, ears

- Her ears were flat cut-outs: blunt, square-cut tips, ragged edges, and a bare plank from the side. They are now sculpted: a long blade that curves to a fine tip, a rolled rim, a cupped front with a drawn hollow one shade deeper, a rounded back, a smooth notch and a clean second point. They sweep back a little more, so they read as ears in profile too.
- Where to adjust it: "Ears" in `siren/model.js`. `TIP`, `LOW`, `up`, `dn`, `un` are the outline, `A1` and `A2` the middle lines, `RING` the rim and cup, and the `P.push` line the sweep. Keep the lower point swept less than the blade, or it sinks into the long hair.
- New check: `ear.py`, one ear up close from the side, front, back, above and below.
- Checked: front, three-quarter, side and back, at rest, swimming, singing, diving and at phone size; t3 levels 1, 3, 5 and 8 at 4/4; board ends 'dive', 3; about 115,300 triangles (1,750 more than before), hair 1.7 ms, game speed 1.0 and frame rate level with the old build when run in turn. The show's art could not be opened in this run either.

Known weak spots: the underwater hair tips still fray into points edge-on; the elbow is a sharp corner in the swim stroke; the crown of the long hair has a straight-edged corner in profile, and its front edge is a straight line; a small shaded nick can show at one armpit.

## 2026-12-25, hands and wrists

- Her fingers were stretched by a third, thinned almost to points and spread, so they read as rakes. They now have natural length and thickness, taper gently and stay close together, with the little finger tucked in.
- The forearm ended in a ragged cut edge wider than the hand, like a torn cuff. The wrist is now one smooth, narrower shape: the forearm closes inside the hand.
- Where to adjust it: `LEN`, `THK`, `TAPER` and the two pose lines (finger directions in degrees) in `hands/cut2.py`; "the wrist" in both `cut2.py` and `upper.py`, which belong together.
- New check: `handv.py`, both hands up close treading water, singing and swimming.
- Checked: front, three-quarter, side and back, at rest, swimming, singing, diving and at phone size; t3 levels 1, 3 and 5 at 4/4 (level 8 at 3/4); board ends 'dive', 3; same mesh size, about 113,600 triangles, hair 1.5 ms, game speed 1.0 and frame rate level with the old build when run in turn. The show's art could not be opened in this run either.

Known weak spots: ears are flat blades with blunt tips and jagged edges up close; the underwater hair tips still fray into points edge-on; the elbow is a sharp corner in the swim stroke; the front edge of the long hair is a straight line in profile; a small shaded nick can show at one armpit.

## 2026-12-25, long hair from the side

- In profile the long hair was a thick, blank slab: it stuck out behind her skull, bent in a hard corner at the crown and hung well clear of her back. It now follows the round of the skull, comes in at the nape and lies down her back. It starts behind the ear and leaves the notch and lower ear point clear.
- Each panel has one drawn strand line, like her front hair, so front and back match. Keep it at one: two made the hair look like strings.
- Tips keep more of their width, twist less and bend through smoother bones, so they fray less.
- Where to adjust it (end of `mod.py`): `RX` and `RZ` set how far the hair sits out to the side and behind at each bone. Second bone below about .14: the cap shows as a bowl edge over the panels. Sides further forward: the panel covers the ear.
- New check: `hv.py`, the long hair from all sides, at rest, swimming and singing.
- Checked: front, three-quarter, side and back, at rest, swimming, singing, diving and at phone size; t3 levels 1, 3 and 5 at 4/4 (level 8 at 3/4); board ends 'dive', 3; about 113,600 triangles (440 more than before), hair 1.1 ms, game speed 1.0 and frame rate level with the old build. The show's art could not be opened in this run either.

Known weak spots: seen edge-on under water the hair tips still thin to points at some moments; the front edge of the hair is a rather straight line in profile; the ear edges are jagged up close; a small shaded nick can show at one armpit; fingers are long and thin.

## 2026-12-25, her profile

- From the side her face was nearly flat: hardly any nose, lips and chin on one line, a boxy jaw, and a bumpy ledge above the brows. It now has a rounded forehead, a dip at the bridge, a small upturned nose, lips that sit behind the line from nose to chin, a smaller chin, and a jaw that climbs to the throat.
- Done in `hands/upper.py` ("her profile"): `zT` lists the depth of the midline at each height, so that is the place to adjust it. Almost all of it is depth only, because eyes, brows and lips are drawn on from the front; that is why her front view is unchanged. The forehead must start curving just above the iris (1.469): lower tips the iris forward, higher hooks the inner brow.
- New check: `prof.py`, her head large from both sides, three-quarter, above and below, singing and with eyes shut.
- Checked: front, three-quarter, side and back, at rest, swimming, singing, diving and at phone size; t3 levels 1, 3 and 5 at 4/4 (level 8 at 3/4); board ends 'dive', 3; same mesh size, about 113,000 triangles, hair 1.4 ms, frame rate level with the old build when run in turn. The show's art could not be opened in this run, so this follows the written description.

Known weak spots: in profile the long hair still starts as a thick straight slab behind the ear; its tips fray into thin strings when seen from the side under water; a small shaded nick can show at one armpit; the lower ear point has a jagged edge up close. `tread.py` leaves its first close-up blank now and then: that is the script resizing the window, not the game.

## 2026-12-25, Aeterra's two moons

- Story facts from Lauren: the world is Aeterra; it is tidally locked to its star, so this side is always dark, and it has two moons. Never add daylight or a sun, and never remove a moon.
- A second, smaller violet moon with its own path of light on the sea. Both moons sit low enough to be in view during play, on phones too.

## 2026-12-25, starry night, glowing water, softer back hair (Lauren's requests)

- The game is now set at night: stars, Milky Way and moon; dark sea with bioluminescence around her, in wakes, on shores and ripples, plus drifting sparks; lanterns on the ships. Keep it night.
- No bubbles anywhere, and no edge smoothing (`SMOOTH` in `mod.py`): both asked for by Lauren. Do not bring either back.
- Long back hair no longer looks stiff: slow waves travel down each flat panel and the whole length sways, without widening the column.
- Checked: phone, desktop, swim, dive, song, back view over time; t3 levels 1 and 3 at 4/4, levels 5 and 8 vary by luck exactly as before; about 113,000 triangles.

## 2026-12-25, face and chest shading

- The shadow on her face is now one clean drawn shape: it falls from the temple, turns in under the cheekbone and sweeps to the chin. Before, it cut raggedly across the mouth and chin like a beard and left a dark chip at the far hairline. It is worked out per pixel from a simple sculpted head (`fQ` in `model.js`), not from the mesh, and has a crisp edge under the jaw.
- The dark smudges in front of the armpits are mostly gone: the fold where arm meets chest now shades with the chest around it. Do not brighten that spot in the shader instead; it leaves a pale ring when she turns from the light.
- Checked: front, three-quarter, side and back, at rest, swimming, singing, diving and at phone size; t3 levels 1, 3 and 5 at 4/4 (level 8 at 3/4); board ends 'dive', 3; same triangles and frame rate as before, hair 1 to 2 ms a frame.

Note: since edge smoothing became a second pass, `shot3.py` prints only that pass (2 triangles). Counted at the graphics calls, a frame draws about 112,000 triangles, and 193,000 on every other frame, when shadows are redrawn. This change did not alter either number.

Known weak spots: the long hair starts as a thick slab behind the ear in profile; the profile itself has a flat nose and a heavy chin; a small shaded nick can still show at one armpit; bangs thin out at the far temple in three-quarter view.

## 2026-12-25, no outlines (Lauren's request)

- Ink outlines are off everywhere: Yunoire, ships, rocks, neckline, fins and bubbles (`OUTLINES` in `mod.py`). Do not bring them back. Form comes from flat colour, one crisp shadow and a slightly deeper tone where a surface turns away.
- Edges looked jagged on some screens: hardware edge smoothing is always on with a graphics chip; without one, a one-pass filter (`present`) does it. Dense desktop screens no longer drop below 1.35 pixels per point.
- Menu bubbles rise beside her, never over her face.
- Checked: phone and desktop sizes at double density, swim, dive, song, idle; t3 levels 1, 3, 5 and 8 at 4/4.

## 2026-12-25, long hair and tail fins (Lauren's feedback)

- Long hair no longer fans out into a cape: the panels fall in a straight column about as wide as her shoulders, stay side by side while they waft, and are drawn back to the middle of her back after a turn. Asked for by Lauren: do not widen it again.
- New rule in the hair physics (`backM` in `mod.py`): long hair can't sink through her waist and hips or come out in front of her.
- Tail fins rebuilt from two leaf shapes into wide fans: five soft pleats each, the outer ray longest, and a scalloped edge that echoes her suit. Lauren sent a wireframe of another mermaid to study; only the general idea of a pleated fan was taken from it.
- Checked: rest, swim, turn, stop, dive, song and phone size; t3 levels 1, 3 and 5 at 4/4 (level 8 was 3/4 this time); board ends 'dive', 3; hair 1 to 2 ms a frame.

Known weak spots: small shading patches in front of the armpits; bare skin behind the ear in profile; faint broken ink at the far temple in three-quarter view.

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
