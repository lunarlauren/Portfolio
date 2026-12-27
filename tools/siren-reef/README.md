# Siren reef sources

Everything that builds `public/sirenreef/index.html`. Not served by the site.

## Build

```sh
mkdir -p /home/claude && cp -r tools/siren-reef/siren tools/siren-reef/hands /home/claude/
mkdir -p /home/claude/siren/x/package/build && cp public/sirenreef/three.min.js /home/claude/siren/x/package/build/
pip install --break-system-packages numpy scipy matplotlib pillow playwright
cd /home/claude/hands && python3 cut2.py && python3 upper.py   # hand.js, face.js
# paste face.js over the `const FACE={...};` line in siren/model.js, and hand.js over `const HAND=[...];` in siren/arm2.js
cd /home/claude/siren && python3 mod.py && python3 g.py          # gfx.js, then index.html
python3 site.py                                                  # writes /home/claude/portfolio/public/sirenreef/index.html
```

- `hands/upper.py`, `yhead.py`: head, torso and arms, reshaped from the MakeHuman base mesh (CC0). `cut2.py`: hands, resting and flat.
- `siren/model.js`: hips cage, bones, drawn face (shader), ears. `hairs.js`: cap and bangs. `arm2.js`: arm poses, swim stroke. `tail.js`: tail simulation. `mod.py`: patches those into `gfx_v6.js`, plus long hair and body motion.

## Checks (write `m.png`)

`ph.py` phone-size menu and close view (`ph.py z` for the face), `face2.py` face from all sides, `prof.py` profile up close, `muz.py` nose, lips and chin very close, `nose.py index.html old.html` nose from all sides, above and below, two builds, `mouth.py index.html old.html` singing mouth very close, two builds, `hv.py` long hair from all sides, `shade.py` drawn shade on the long hair and the view in play, `crown.py` crown and nape up close, `dome.py index.html old.html` crown from ahead, the sides, above and behind through a swim stroke, two builds, `sil.py` outline of the hair on her head in numbers, `brow.py` hairline and front hair up close, `eyes.py` eyes up close, at rest and singing, `ink.py index.html old.html` lashes and brows up close, two builds, `sweep.py` front hair from ten sides, `tip.py` hair ends under water, `ends.py` the same up close from eight sides, `prow.py` long hair from exactly the side over one slow wave, `setoff.py` long hair as she sets off, slows, dives and comes up, `nape.py` back of the head through a stroke, `stroll.py [page.html]` long hair from four sides over one stroke, `turn.py index.html old.html` long hair from ten sides all round, two builds, `wide.py index.html old.html` how wide it looks from all sides, in numbers, `pts.py` whether any point of the hair breaks under hard steering, `zig.py` how straight it hangs at rest, `fan.py` whether it holds together while she swims, turns and dives (`fan.py index.html rocks` among the rocks), `stress.py` the same at 60, 30, 15 and 7 frames a second with random steering, `fins.py` tail fins up close, `handv.py` hands up close, `hands.py index.html old.html` hands and cuffs very close, two builds, `elbow.py` arms up close, `arms.py index.html old.html` outline of the arms, two builds under each other, `slv.py index.html old.html` sleeves and elbows up close from the front, two builds, `cuff.py index.html old.html` scalloped edge of neckline and sleeves all the way round, two builds, `flank.py index.html old.html` shade on bodice and flanks from ten angles, builds under each other, `ear.py index.html old.html` ears up close and her whole face, two builds, `temple.py index.html old.html` where front hair meets the ear, two builds, `neck.py` neck and jaw up close, `collar.py index.html old.html` neck and shoulder slope from all sides, two builds, `shv.py index.html old.html` outline of her shoulders, two builds, `sho.py` shoulders, armpits and neckline up close, `pit.py [page.html]` flank and armpit through a swim stroke, from both sides and below, `bod.py` bodice from all sides, `sing.py` its shade from ten angles, `chest.py` and `side.py` shade on chest and shoulders from ten angles in front and from both sides, `hip.py index.html old.html` where bodice, hips and tail meet, two builds, `belt.py index.html old.html` pearl belt all the way round, two builds, `tailv.py` hips and tail from all sides, `tl.py` swim, turn, stop, idle, dive, song, `t3.py` plays levels 1, 3, 5, 8, `t3seed.py index.html old.html` whether a lost level is luck or the build, `shot3.py` hair cost, `hc.py index.html old.html` the same for two builds in turn, `tread.py` idle, `real.py index.html` real speed, `cost.py index.html old.html` cost of a frame, two builds in turn (steadier than `real.py` when they are close), `pace.py` how quality adapts, `board.py` boarding scene (serve `public` on port 8125).

`public/playseafoam/boarding.html` is a fork of the game: carry changes over with `git merge-file -p boarding.html <old sirenreef index> <new sirenreef index>`.

After merging, check `grep -c "^<<<<<<<" public/playseafoam/boarding.html` prints 0 and that `board.py` prints an `end` line BEFORE committing. Never push on a conflict.
