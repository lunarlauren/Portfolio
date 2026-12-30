// Which file each part of the 3D world is in. A section is fetched and built when Alex is in the room or next door to it.
// To add detail that only matters up close: build it as a part of its own, list the part here, and name it under close: in
// that room's entry in overworld.js. It is then drawn only inside the room, not when the room is glimpsed from outside.
export const SECTIONS = {
  below: ['Cabins', 'Corridors', 'Hallway'], lobby: ['Lobby'], crew: ['CrewQuarters'], dining: ['DiningHall'], kitchen: ['Kitchen'],
  library: ['Library', 'Globe', 'LibraryClose'], apollo: ['ApolloQuarters', 'Aquarium', 'AquariumFish'], charlotte: ['CharlotteQuarters', 'TarotCards'],
  port: ['Port'], island: ['Island'], lab: ['Lab'], home: ['Home'], dream: ['Dream'], serpent: ['Serpent']
};
for (const k of ['port', 'island', 'lab', 'home', 'dream', 'serpent']) SECTIONS[k].places = true;

// Two files hold everything: rooms/<name>.js for the ship's rooms, places.js for everywhere else.
// again: how many times this has failed already. Browsers remember a failed address, so a new try needs a new one.
export async function load(k, again) {
  const v = again ? '?again=' + again : '';
  if (SECTIONS[k].places) { const { PLACES } = await import('./places.js' + v); return function* (args, toolbox, mats) { const out = PLACES[k](mats); if (out.orb) { out.orb.name = 'orb'; out.Lab.add(out.orb); delete out.orb; } yield; return out; }; }
  const { default: build } = await import(`./rooms/${k}.js` + v);
  return function* (args, toolbox) { const T = toolbox(args); yield* build(T); return yield* T.finish(); };
}

// Where each colour sits in the pile when two of them lie on the same flat surface, so they don't flicker. Bigger is further back.
export const OFFSETS = {hullLow: 3, hullA: 5, pink: 7, hullB: 9, gold: 11, glass: 13, castleA: 15, castleB: 17, lamp: 19, trim: 44, port: 1, window: 3, lampGold: 5, wood: 30, deckA: 32, deckB: 34, apCloth: 13, apAccent: 15, chTrim: 40, house: 19, houseDark: 44, cabin: 24, bunk: 3, cloth: 5, rug: 7, dinTrim: 32, dinWall: 34, chDark: 36, night: 15, dinFloorA: 40, dinFloorB: 42, cushion: 21, dinDark: 24, flame: 3, butter: 5, weed: 7, book3: 9, book2: 11, iron: 13, tomato: 15, book1: 17, steel: 19, rope: 21, kitTile: 1, kitTileB: 3, kitDark: 28, kitWall: 30, kitTop: 9, bread: 11, copper: 13, brickB: 15, brick: 17, sand: 19, sack: 21, coral2: 1, coral1: 3, leaf: 5, coral3: 7, libFloor: 32, libFloorB: 34, libWall: 36, shelfBack: 38, shelf: 40, book5: 19, book6: 21, book8: 1, book4: 3, book7: 5, ladder: 7, apFloorA: 32, apFloorB: 34, apDark: 36, apWall: 38, apTrim: 40, apLight: 19, tankWater: 21, rock: 1, chFloorA: 26, chFloorB: 28, chWall: 30, chAccent: 9, chLight: 11, mast: 13, line: 15, boat: 17, sail: 19, fish: 21, card: 1};
