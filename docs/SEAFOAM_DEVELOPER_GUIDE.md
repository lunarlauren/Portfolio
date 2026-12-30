# SEAFOAM — developer handoff

SEAFOAM is a static browser game served at `/playseafoam/` from the Portfolio repository. No bundler or framework is required. The visual novel, narrative editor and boarding minigame are distinct entry points. Read this guide before making changes to story routes, assets or saved data.

## Quick start

From the repository root:

```sh
python3 -m http.server 8000 --directory public
node scripts/check-seafoam.mjs
```

Open `http://localhost:8000/playseafoam/`. Do not open the player directly using file://: it loads JSON and ES modules over HTTP. For staging, add `?studio` to the player URL. The standalone narrative editor is `/playseafoam/story-editor.html`; the 3D prologue is `/playseafoam/boarding.html`.

## Source map

| File | Responsibility |
|---|---|
| index.html | Document shell, font/styles, ordered script dependencies |
| game/story-graph.js | Story nodes, choices, ending definitions, compatibility mapping and published graph overrides |
| script-full.js | Active dialogue beats and staging metadata; keep original source IDs |
| endings.js | Ending chapter nodes and dialogue extensions |
| story-project.js | Optional published narrative editor export; null means no override |
| game/player-core.js | Shared state, save/load, choices, rewind, view teardown, render dispatch |
| game/player-menu.js | Title, ending gallery, prologue and ending pages |
| game/player-minigames.js | Story/minigame integration, journal persistence, chart and recipe |
| minigames.js | Individual reusable minigames |
| game/player-stage.js | Dialogue, sprites, scenery, voice playback, ending conditions |
| game/scene-studio.js | Local scene editor and JSON import/export |
| game/player-explore.js | Walk controls, minimap, objectives, NPC interaction |
| game/bootstrap.js | Event registration, save migration, stage defaults and launch |
| vn-stage.css | Main UI, responsive layout and mobile menu |
| game/ending-effects.css | Ending-specific props and effects |
| scenery.js | Painted SVG scenery fallback |
| stage-data.json | Published staging defaults |
| world/overworld.js | Room definitions, goals, camera shots, crew and interaction points |
| world/sound.js | Sea, wind, footsteps, doors and optional music (MUSIC in overworld.js) |
| world/paint.js, uv-layout.js | Optional painted textures (PAINTED in overworld.js, off by default) |
| world/world.js | Three.js scene, sky/ocean shaders, cameras, walking and rendering |
| world/ship.js | The outside of the ship; always loaded |
| world/rooms/*.js | One file per interior, loaded when Alex is in the room or next door |
| world/sections.js | Which file each part of the world is in, and the layering of colours on flat surfaces |
| world/ship-kit.js | Ship colours, sizes, openings shared by inside and outside, and building tools |
| world/places.js, people.js, kit.js | Locations off the ship, characters and shared construction helpers |
| world/cel.js | How the cast is drawn: shadow colour, where shadows start, face shading and the ink outline |
| character-maker.html | Try looks on the shared body (build, weight, height, colours, hair, outfit) and copy the line for LOOKS in people.js; background crew are rolled with generate(seed) |
| world/three.module.min.js, BufferGeometryUtils.js | Vendor dependencies; don't hand-edit |
| boarding.html | Self-contained prologue/minigame, with embedded art and shared Siren Reef Three.js dependency |
| story-editor.html | Standalone narrative editor with embedded initial project snapshot |
| art/, world/cards/ | Player illustrations, tarot cards, backgrounds, fonts and 3D card textures |

`script.js` and `canon-script.js` are older narrative sources, not loaded by the current player. Keep them until their archival/editor dependencies are reviewed. The standalone editor's embedded snapshot is separate from the live graph; do not assume editing one automatically updates the other.

## Runtime and ownership

The HTML deliberately loads classic scripts in dependency order rather than converting them to ES modules in this refactor. They share a global lexical scope, including `N` (story nodes), `E` (endings), `LINES`, `state` and `vnData`. Classic scripts use defer uniformly to preserve execution order; do not use async or reorder them. Bootstrap imports the heavy 3D module after the first player paint. The independent 3D ES module exposes `window.World` and emits `worldchange`. Bootstrap starts the game only after all player scripts have loaded. The player can continue with SVG scenery if WebGL fails.

Flow: user action → go/back/doneGame → save → render → selected view. reset handles view-specific teardown, voice playback, timers and exploration. Keep rendering and persistence separate where possible; new UI should use the existing navigation helpers. Use stable scene IDs, named constants, short single-purpose functions and comments that explain why a constraint exists rather than narrating syntax.

## Story and content

A node is `[episode, place, defaultSpeaker, choices]`; choices are `[label, nextNode, delta?]`. A blank label advances the scene. Numeric deltas increment scores, string values replace state fields. `@...` destinations are minigames. Each dialogue beat is an object with speaker/text/place and optional cast, motion, emotion, audio or route restrictions. Ending gates are in player-stage.js. Preserve VO and existing dialogue unless the narrative owner approves changes.

For art: use transparent WebP in art/, matching existing filenames and case. Player-stage.js chooses uploaded emotion assets before default cutouts; the core picture helper supplies the standard artwork. Bump a versioned URL when replacing a cached asset. Don't resize or recolor illustrations as part of a code cleanup.

## Save compatibility

- seafoam-vn-v1: current timeline, beat, counters, history and minigame outcomes
- seafoam-vn-endings-v1: unlocked endings
- seafoam-fate-archive-v1 / seafoam-endings-v2: prototype ending migration
- seafoam-sketchbook-v1: journal collectibles, separate from timelines
- seafoam-vn-stage-v2: local staging overrides

Keep these keys and existing IDs stable. Current timeline scriptVersion is 3. Changes to the schema need explicit migration and tests against existing saves. Never clear localStorage during ordinary navigation. Use a separate browser profile for clean-save QA.

## QA before deploying

1. Run `node scripts/check-seafoam.mjs` (syntax, file references and active narrative assembly).
2. Run the repository's existing browser checks. Open the player in a desktop browser and a narrow phone viewport.
3. Start a journey, skip the boarding prologue, advance dialogue, make a choice, rewind, reload and continue.
4. Open the gallery and sketchbook, exercise a minigame and verify return behavior.
5. Try WebGL exploration, then test the painted fallback with WebGL unavailable. Verify keyboard and touch controls.
6. Open both editors, export a project and preview locally; do not publish an unintended export.
7. Check the title screen on iOS/Android, including safe areas, text contrast and scrolling.

The Cloudflare Worker serves static assets. URLs with a version parameter are immutable-cache candidates, so bump the relevant version on code/asset changes. Deploy through the existing repository workflow. The source checks are not a substitute for interactive browser or visual testing.

## Refactor scope and next steps

The player entrypoint and inline ending CSS have been extracted without deliberately changing gameplay, asset paths, save schema or narrative content. Shared lexical state is still present; splitting it into explicit modules and dependency injection should be a separate, tested migration. Large legacy geometry, embedded boarding art, and standalone narrative editor code are intentionally retained rather than rewritten without regression coverage. Future passes can format dense functions and break the boarding/editor implementations into smaller components after their standalone-use requirements are confirmed.

## Performance budgets

The world renderer caps mobile passive scenes at 30 fps, exploration at 60 fps, and the initial drawing buffer at about 850k pixels on phones (3.2M desktop), subject to device resolution. Adaptive quality may reduce the buffer further under sustained overload. Mobile shadows use 1024px maps. Resizing is conditional, static route lookups are cached, and departed NPC geometry is disposed without touching shared materials. The minimap updates at roughly 12 Hz. The title preloads the two main sprites and initializes the 3D scene after first paint. Baseline dialogue is cached within a scene; editable overrides are not cached. Treat these as engineering budgets, not measured device benchmarks.


## Loading the 3D world in sections

Only the outside of the ship is built at startup. `enter()` in world.js builds the sections a room shows; `nextDoor()` then fetches the rooms through each door and builds them a few milliseconds per frame. Beyond a triangle budget (`BUDGET`, lower on phones) the sections used longest ago are disposed, never the current room or its neighbours. If a section's file can't be fetched, the room is shown without it and it is tried again later.

To add detail to a room: in its `rooms/` file, build it as a part of its own, for example `KitchenClose`; add that name to the room's list in sections.js; and add `close: ['KitchenClose']` to the room in overworld.js. It is drawn only while Alex is inside, so it costs nothing on deck. The library is the worked example. Put `yield;` between blocks so the work can be spread out.
