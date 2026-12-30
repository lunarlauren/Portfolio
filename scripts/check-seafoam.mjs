// Dependency-free checks for SEAFOAM's static player and active story graph.
// Run from the repository root: node scripts/check-seafoam.mjs
import assert from 'node:assert/strict';
import { readFileSync, existsSync } from 'node:fs';
import { join } from 'node:path';
import vm from 'node:vm';
import { spawnSync } from 'node:child_process';

const root = 'public/playseafoam';
const read = name => readFileSync(join(root, name), 'utf8');
const html = read('index.html');
const classic = [...html.matchAll(/<script\s+src="([^"]+)"[^>]*>/g)]
  .map(match => match[1].split('?')[0]);
const expected = [
  'scenery.js', 'script-full.js', 'minigames.js', 'endings.js',
  'story-project.js', 'world/overworld.js',
  'world/sound.js',
  'game/story-graph.js', 'game/player-core.js', 'game/player-menu.js',
  'game/player-minigames.js', 'game/player-stage.js', 'game/scene-studio.js',
  'game/player-explore.js', 'game/bootstrap.js'
];
assert.deepEqual(classic, expected, 'Classic script load order is part of the player contract');
assert.ok(!/<script>/.test(html), 'Keep player logic out of inline HTML');
assert.ok(html.includes('game/ending-effects.css'), 'Ending effects must be loaded');
assert.ok(read('game/bootstrap.js').includes("world/world.js?v=13"), '3D world must be loaded by bootstrap');
assert.ok(!/<script[^>]+src="world\/world\.js/.test(html), 'Heavy world should not block the title');
for (const name of [...classic, 'vn-stage.css', 'game/ending-effects.css', 'stage-data.json', 'world/world.js']) {
  assert.ok(existsSync(join(root, name)), 'Missing player dependency: ' + name);
}
for (const name of classic) new vm.Script(read(name), { filename: name });
// A combined parse detects accidental duplicate global lexical declarations.
new vm.Script(classic.map(name => read(name)).join('\n;\n'), { filename: 'combined-player.js' });
for (const name of ['world/world.js', 'world/ship.js', 'world/ship-kit.js', 'world/sections.js', ...['below','lobby','crew','dining','kitchen','library','apollo','charlotte'].map(n => `world/rooms/${n}.js`), 'world/places.js', 'world/people.js', 'world/kit.js']) {
  const result = spawnSync(process.execPath, ['--input-type=module', '--check'], { input: read(name), encoding: 'utf8' });
  assert.equal(result.status, 0, name + ': ' + result.stderr);
}

// Assemble real shipped narrative data without launching the DOM player.
const ctx = vm.createContext({ window: {} });
for (const name of ['script-full.js', 'endings.js', 'story-project.js', 'game/story-graph.js']) {
  vm.runInContext(read(name), ctx, { filename: name });
}
const result = vm.runInContext(`JSON.stringify({
  nodes: Object.keys(N),
  endings: Object.keys(E),
  arrival: N.arrival,
  arrivalBeats: LINES.arrival.length,
  legacy: ENDING_LEGACY
})`, ctx);
const graph = JSON.parse(result);
assert.ok(graph.nodes.includes('arrival') && graph.nodes.includes('confront'), 'Core scenes missing');
assert.ok(graph.endings.includes('endCanon') && graph.endings.includes('endTruth'), 'Core endings missing');
assert.ok(graph.arrivalBeats > 0 && Array.isArray(graph.arrival[3]), 'Arrival dialogue/choices missing');
assert.equal(graph.legacy.endDrift, 'speech', 'Legacy ending migration changed');
JSON.parse(read('stage-data.json'));
console.log('SEAFOAM structure and narrative checks passed (' + graph.nodes.length + ' nodes, ' + graph.endings.length + ' endings).');
