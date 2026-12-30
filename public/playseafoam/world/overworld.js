/* SEAFOAM overworld: where you can walk, where each scene waits for you, who is about, and where the camera sits.
   The words stay in script-full.js. Nothing here adds dialogue: crew members only repeat lines they already have.

   Positions are [x, height, z] in metres. The ship's bow points to +x. Facing: 0 looks to +z, 1.57 to +x, -1.57 to -x, 3.14 to -z.

   THE PARTS YOU ARE MOST LIKELY TO EDIT
     GOALS   the walk before a scene: which room, where the marker stands, who waits there
     CREW    who else is about, and which of their lines they say
     SPOTS   things you can use while exploring (sketching, star chart, tarot, places to stop and look)
     MUSIC   your own music files, if you want any
     EPISODES names shown on the episode cards
     SHOTS   the 3D camera behind each place's conversations: [camera position], [what it looks at]
*/
window.OVERWORLD = {
  // Put an mp3 in public/playseafoam/music/ and name it here, like ship: 'music/ship.mp3'. Leave '' for none.
  MUSIC: { title: '', ship: '', port: '', island: '', lab: '', home: '', dream: '', storm: '' },
  // Painted sheets to use, by name, like PAINTED: ['crew-quarters', 'alex']. Each needs a PNG in public/playseafoam/textures/.
  PAINTED: [],
  // The card shown when an episode begins reads "Episode 3". Add a name to show it underneath, like 3: 'Opal Port'.
  EPISODES: { 1: '', 2: '', 3: '', 4: '', 5: '', 6: '', 7: '', 8: '', 9: '', 10: '', 11: '', 12: '', 13: '' },

  GOALS: {
    // With nobody waiting there, the scene starts as soon as Alex walks into the marker. With someone (who), she talks to them.
    // scene:      { room, at: marker, face, who: waiting there, start: where Alex begins if she isn't already nearby }
// (arrival has no walk: the interview with the Captain plays first, then Alex goes looking for her room)
    jackRoom:      { room: 'hall', at: [22.81, 4.05, .55], start: ['hall', [35.6, 4.05, 0], -1.57], note: 'Find your room' },
    deck:          { room: 'deck', at: [6.6, 7, 6.3], start: ['crew', [22.8, 4.07, 2.6], 3.14] },
    library:       { room: 'library', at: [-27, 7, 0], start: ['crew', [22.8, 4.07, 2.6], 3.14] },
    opal:          { room: 'charlotte', at: [-37.2, 16.05, 0], who: 'Charlotte', stand: [-41.9, 16.05, -.9], face: 1.57, start: ['library', [-34.4, 7, 3.4], 1.57] },
    port:          { room: 'port', at: [-6.4, 2.6, 25.6], who: 'Jack', stand: [-4.6, 2.6, 25.4], face: -1.57, start: ['port', [0, 2.6, 18], 0], note: 'Look round the market' },
    dorm:          { room: 'crew', at: [23.2, 4.07, 3], who: 'Jack', stand: [23.7, 4.07, 3.3], face: -1.2, start: ['apollo', [-32, 11.7, 1.5], 1.57] },
    argument:      { room: 'library', at: [-36, 7, -4.2], who: 'Yunoire', stand: [-37.6, 7, -4.6], face: 1.2, start: ['crew', [22.8, 4.07, 2.6], 3.14] },
    tarot:         { room: 'hall', at: [29.8, 4.05, 0], who: 'Charlotte', stand: [31.2, 4.05, 0], face: -1.57, start: ['library', [-34.4, 7, 3.4], 1.57] },
    monster:       { room: 'deck', at: [2.5, 7, -6.3], start: ['crew', [22.8, 4.07, 2.6], 3.14] },
    panic:         { room: 'library', at: [-36, 7, -4.2], who: 'Yunoire', stand: [-37.6, 7, -4.6], face: 1.2, start: ['deck', [2.5, 7, -4.4], -1.3], serpent: true, note: 'Run!' },
    captain:       { room: 'charlotte', at: [-37.2, 16.05, 0], start: ['library', [-34.4, 7, 3.4], 1.57] },
    kitchen:       { room: 'kitchen', at: [22.9, 1.03, -.9], who: 'Jack', stand: [23.2, 1.03, -.2], face: -1.9, start: ['library', [-34.4, 7, 3.4], 1.57] },
    toast:         { room: 'dining', at: [-1.6, 1, 0], who: 'Apollo', stand: [-1.8, 1, .75], face: 1.57, start: ['kitchen', [21.8, 1.03, -2.4], -1.57] },
    beach:         { room: 'island', at: [.4, .8, 84], who: 'Jack', stand: [1.7, .8, 84.6], face: -1.7, start: ['island', [0, .8, 72], 0], note: 'Head up the beach' },
    confront:      { room: 'deck', at: [-25.2, 16, .8], who: 'Apollo', stand: [-24.4, 16, 0], face: -1.57, start: ['deck', [3, 7, 6.2], -1.57] },
    reunion:       { room: 'deck', at: [2.5, 7, 6.4], who: 'Jack', stand: [5.2, 7, 6.1], face: -1.4, start: ['deck', [-26, 16, 2.2], 1.57] },
    finale:        { room: 'library', at: [-36, 7, -4.2], who: 'Yunoire', stand: [-37.6, 7, -4.6], face: 1.2, start: ['deck', [2.5, 7, 6], 3.14] },
    together:      { room: 'dining', at: [-1.6, 1, 0], who: 'Yunoire', stand: [-1.9, 1, -.75], face: 1.57, start: ['library', [-34.4, 7, 3.4], 1.57] },
    finalJournal:  { room: 'deck', at: [6.6, 7, 6.3], start: ['dining', [2, 1, 0], 1.57] },
    endingYunoire: { room: 'library', at: [-36, 7, -4.2], who: 'Yunoire', stand: [-37.6, 7, -4.6], face: 1.2, start: ['dining', [2, 1, 0], 1.57] },
    // the perfect simulation: wander the ship, and each person you visit is one of the scene's choices (0, 1, 2)
    perfectExplore: { hub: [
      { choice: 0, room: 'kitchen', at: [22.9, 1.03, -.9], who: 'Jack', stand: [23.2, 1.03, -.2], face: -1.9 },
      { choice: 1, room: 'library', at: [-36, 7, -4.2], who: 'Yunoire', stand: [-37.6, 7, -4.6], face: 1.2 },
      { choice: 2, room: 'crew', at: [21.5, 4.07, 2.7], label: 'Open the sketchbook' }], start: ['library', [-34.4, 7, 3.4], 1.57] }
  },

  CREW: {
    // when: [from episode, to episode, room, where they stand, facing]. Outside those episodes they are not about.
    // says: [scene, line number] - only used once that scene has been played.
    Apollo: { when: [
        [1, 1, 'deck', [32.6, 10, 2.6], .5],            // stargazing at the bow
        [2, 3, 'apollo', [-30.2, 11.7, -3.4], 1.57],    // by his aquarium
        [4, 5, 'deck', [-27.4, 16, -4.6], 3.14],        // on the quarterdeck, looking out to sea
        [6, 6, 'apollo', [-39.2, 11.7, 1.2], 1.57],     // at his desk
        [7, 7, 'dining', [-14.6, 1, .1], 1.57]],        // about to make his toast
      says: [['deck', 3], ['library', 10], ['library', 16], ['dinner', 41]] },
    Charlotte: { when: [
        [1, 3, 'deck', [-24.4, 16, 0], 1.57],           // at the wheel
        [4, 4, 'deck', [-43.2, 19.6, 3], -1.57],        // on the high deck at the stern
        [5, 5, 'charlotte', [-41.9, 16.05, -.9], 1.57], // at her tarot desk
        [6, 7, 'deck', [-24.4, 16, 0], 1.57]],
      says: [['opal', 5], ['opal', 3], ['tarot', 10], ['tarot', 9]] },
    Jack: { when: [
        [1, 2, 'crew', [23.1, 4.07, 3.1], 2.4],         // playing his game
        [3, 5, 'kitchen', [23.45, 1.03, 1.5], 1.57],    // on shift
        [6, 6, 'deck', [-9, 7, 5.6], 0],                // at the rail
        [7, 7, 'kitchen', [23.45, 1.03, 1.5], 1.57],
        [13, 13, 'kitchen', [23.45, 1.03, 1.5], 1.57]],
      says: [['jackRoom', 2], ['port', 7], ['gift', 4], ['argument', 8], ['kitchen', 0], ['antidote', 42]] },
    Yunoire: { after: 'library', when: [
        [2, 5, 'library', [-27.9, 7, 4.6], 3.14],       // hidden between the shelves
        [6, 7, 'library', [-31, 7, -4.8], 0],
        [13, 13, 'library', [-27.9, 7, 4.6], 3.14]],
      says: [['library', 24], ['warning', 16], ['finale', 9]] }
  },
  // Background crew. path: they stroll between these points. sit: they stay in a chair.
  CROWD: {
    deck: [{ path: [[-17, 7, 2.8], [-7, 7, 3.9]] }, { path: [[27, 10, 0], [27, 7, 0]], skip: 1 }, { at: [-12.5, 7, -6.3], face: 3.14 }, { path: [[9, 7, -6.5], [24, 7, -6.5]] }, { at: [35, 10, 2.4], face: .6 }],
    library: [], // empty on purpose: Yunoire is hiding here
    dining: [{ at: [-9.3, 1, 1.83], sit: .5, face: 0 }, { at: [-8.4, 1, 3.67], sit: .5, face: 3.14 }, { at: [-14.7, 1, -1.83], sit: .5, face: 3.14 }, { at: [-12.9, 1, -3.67], sit: .5, face: 0 }, { path: [[8, 1, 3.2], [-15, 1, 4.6]], skip: 1 }, { at: [10.2, 1, -4.4], face: 3.14 }],
    lobby: [{ at: [19.6, 7, 4.72], sit: .48, face: 3.14 }, { path: [[16.2, 7, 3.6], [16.2, 7, -3.6]] }],
    kitchen: [{ at: [19, 1.03, 1.85], face: 3.14 }], hall: [{ at: [26.4, 4.05, -.52], face: 0 }],
    port: [{ path: [[-20, 2.6, 24.4], [10, 2.6, 24.4]] }, { path: [[14, 2.6, 36], [-26, 2.6, 36]] }, { at: [-14, 2.6, 25.8], face: 0 }, { at: [4.4, 2.6, 25.6], face: 0 }, { at: [-8, 2.6, 30.1], face: 3.14 }, { at: [4, 2.6, 30.1], face: 3.14 }, { at: [-20, 2.6, 30.1], face: 3.14 }, { at: [22.9, 2.6, 27.6], sit: .5, face: 1.57 }, { at: [25.1, 2.6, 27.6], sit: .5, face: -1.57 }, { at: [26, 2.6, 34.5], face: 3.14 }],
    island: [{ path: [[-10, .8, 88], [10, .8, 86]] }, { at: [-2.4, .8, 97.6], face: 2.4 }, { at: [2.6, .8, 97.4], face: -2.4 }, { at: [-5.4, .8, 99], face: 2 }], lab: [], crew: [], apollo: [], charlotte: []
  },

  SPOTS: [
    { room: 'deck', at: [-11, 7, 6.3], label: 'Sketch a jellyfish', game: 'sketch', creature: 'jellyfish', from: 2 },
    { room: 'apollo', at: [-28.7, 11.7, -4.2], label: 'Sketch the aquarium', game: 'sketch', creature: 'seahorse', from: 2 },
    { room: 'island', at: [-14, .8, 73.5], label: 'Sketch a lantern crab', game: 'sketch', creature: 'crab', from: 8 },
    { room: 'deck', at: [36, 10, -3], label: 'Chart the stars', game: 'chart', from: 2 },
    { room: 'charlotte', at: [-38, 16.05, 1.9], label: 'Draw three cards', game: 'tarot', from: 6 },
    // places to stop for a while. stand/face: Alex. sit: height of the seat. cam: [camera position], [what it looks at]
    { room: 'deck', at: [38.6, 10, 0], label: 'Look out from the bow', from: 1, vista: { stand: [41.4, 10, -1], face: 1.57, cam: [[36.4, 12.9, 2.5], [50, 12.2, -2]] } },
    { room: 'deck', at: [-42.6, 19.6, -4.4], label: 'Look at the moons', from: 1, vista: { stand: [-43, 19.6, -5], face: -2.4, cam: [[-40.4, 21, -2.6], [-46.4, 23.7, -9.4]] } },
    { room: 'library', at: [-42.1, 7, 2.3], label: 'Sit by the window', from: 1, vista: { stand: [-43.05, 7, 2.3], face: 1.57, sit: .72, cam: [[-40.2, 8.8, -.6], [-43.7, 8.6, 2.6]] } },
    { room: 'apollo', at: [-29.2, 11.7, -5.3], label: 'Watch the fish', from: 2, vista: { stand: [-29, 11.7, -5.1], face: 1.57, cam: [[-31.6, 13.2, -3], [-27, 13.1, -4.9]] } },
    { room: 'port', at: [-27, 2.6, 15.6], label: 'Look up at the Sunset', from: 1, vista: { stand: [-27, 2.6, 15], face: 2.6, cam: [[-31.2, 4.3, 20.2], [-13, 11.5, 0]] } },
    { room: 'island', at: [2.4, .8, 92.6], label: 'Sit by the fire', from: 1, vista: { stand: [1.71, .8, 93.41], face: -.69, sit: .48, cam: [[-2.7, 2.2, 92.6], [1.5, 1.5, 95.2]] } }
  ],

  // Conversation cameras. More than one: narration gets the first, wide view; people talking get the others in turn.
  SHOTS: {
    'Deck':                     { room: 'deck', cams: [[[6.6, 9.3, 5.6], [-22, 13, -1]], [[-4, 8.9, 1.9], [6, 9.6, 40]], [[-9.6, 9.2, 5.4], [20, 13.6, 2]]] },
    'Library':                  { room: 'library', cams: [[[-34.6, 8.9, 3.9], [-44, 9.4, -.9]], [[-41.8, 8.9, 3.7], [-27, 8.7, -1.4]], [[-34.4, 8.8, -4.6], [-43, 9.4, .6]]] },
    'Crew quarters':            { room: 'crew', cams: [[[24.4, 6, 1.5], [21.6, 5.2, 5.6]], [[21.1, 5.9, 1.5], [24.4, 5.1, 5]]] },
    'Ship hallway':             { room: 'hall', cams: [[[22, 5.75, .45], [37, 5.35, -.15]], [[34, 5.7, -.4], [18, 5.4, .2]]] },
    'Ship hallways':            'Ship hallway',
    "Captain's quarters":       { room: 'charlotte', cams: [[[-36.3, 18.1, 2.2], [-44, 17.1, -.9]], [[-37.6, 18, -.9], [-42.6, 17.1, 1.4]]] },
    "Apollo's quarters":        { room: 'apollo', cams: [[[-29.2, 13.7, 2.4], [-43, 13, -.6]], [[-33.6, 13.5, -.6], [-27, 13.1, -4.2]]] },
    'Dining hall':              { room: 'dining', cams: [[[5.6, 3.6, 0], [-18, 3, 0]], [[3.6, 2.9, 4.7], [-12, 2.7, -1.5]], [[-15.6, 2.9, 0], [6, 3.4, .6]]] },
    'Cartography station':      { room: 'library', cams: [[[-25.4, 8.9, -1.4], [-22.2, 8, -4.6]]] },
    'Kitchen':                  { room: 'kitchen', cams: [[[17.2, 2.85, -2.75], [24.3, 2.1, .9]], [[22.9, 2.8, -2.8], [17, 2, 1.8]]] },
    'Port':                     { room: 'port', cams: [[[-1.5, 4.7, 23.6], [-14, 4.2, 40]], [[-10, 4.5, 25], [10, 5.4, 44]]] },
    'Opal Port restaurant':     { room: 'port', cams: [[[18.6, 4.3, 24.9], [27, 3.7, 35]], [[29.6, 4.3, 25.4], [21, 3.9, 35]]] },
    'Gangway':                  { room: 'port', cams: [[[6.5, 4.6, 21.6], [-7, 8.5, 6]]] },
    'Island beach':             { room: 'island', cams: [[[-7, 3, 79], [9, 5.6, 30]], [[5, 2.8, 74], [-22, 4.2, 88]]] },
    'Island campsite':          { room: 'island', cams: [[[-3.5, 2.9, 88.6], [3, 3.2, 104]], [[6.8, 2.6, 91.2], [-5, 2.4, 101]]] },
    'Shore':                    { room: 'island', cams: [[[15, 2.9, 80], [-2, 3.6, 40]]], serpent: [-8, 0, 58, .4], dim: true },
    'F.A.T.E. Labs':            { room: 'lab', cams: [[[405.2, 2.5, -3.6], [394.5, 1.5, 1.4]], [[398.6, 1.9, -.4], [394.4, 1.3, -3.4]], [[396.2, 2.1, -3.6], [404.5, 1.8, 4.6]]] },
    'Simulation room':          { room: 'lab', cams: [[[419.4, 2.4, 3.6], [430, 2.3, -1.2]], [[430.5, 2.3, 6.8], [425.6, 2.2, -4]]] },
    'Simulated childhood home': { room: 'home', cams: [[[504.1, 2.1, 3.6], [497.6, 1.5, -4]], [[496, 2, -2.6], [502.4, 1.2, 3.4]]] },
    'Dream':                    { room: 'dream', cams: [[[636.4, 2.6, -5.4], [642.6, 6.5, 20]], [[639.4, 1.7, 1.4], [643, 1.9, 9]]] },
    'Dark ocean':               { room: 'storm', cams: [[[3.4, 6.2, 215], [-3, 8, 190]]], serpent: [-3.5, -3.2, 199, .2] },
    'Open waters':              { room: 'open', cams: [[[-30, 7, 78], [6, 13, 0]]] }
  },
  // A scene that needs its own view. Lines from "after" onwards use it.
  SCENE_SHOTS: {
    arrival: { only: 0, shot: 'Ship hallway' }, // the first line only: Alex looking for her door
    kitchen:  { shot: 'Kitchen' }, perfectJack: { shot: 'Kitchen' },
    tarot:    { after: 11, cams: [[[-38.2, 18.05, 0], [-39.95, 16.95, 0]], [[-37.7, 17.9, 1.2], [-41.4, 16.9, -.3]]] },
    sisters:  { after: 0, cams: [[[-38, 18, .7], [-41, 16.95, -.2]], [[-36.3, 18.1, 2.2], [-44, 17.1, -.9]]] },
    monster:  { after: 2, serpent: [4, -2, -36, .1], cams: [[[2.5, 9, 3], [3.6, 12.4, -34]]] },
    confront: { after: 0, cams: [[[-28.6, 18.3, 2.3], [-4, 18.6, -2]], [[-21.6, 18.1, -2.6], [-36, 18, 1.4]]] },
    report:   { after: 99 }
  },

  // show: which parts are drawn. close: detail that is only drawn inside this room (see sections.js).
  // Rooms and doors. area: rooms you can travel between.
  // Lighting: air [from above, from below, how strong]. lamps [x, y, z, colour, strength], six at most. beams: light through a window.
  ROOMS: {
    deck:      { name: 'Deck', area: 'ship', dist: 5.2, show: ['outside', 'Library', 'Globe', 'ApolloQuarters', 'Lobby', 'DiningHall'], air: ['#7c8cf5', '#251c58', .95], sunlight: 1.05, lamps: [[-17.8, 10, 0, '#ffc890', 22], [6.2, 9, 0, '#ffc890', 20], [-7.4, 9.8, 6, '#ffd4a4', 12], [3.2, 9.8, -6, '#ffd4a4', 12], [-21.8, 17.8, 0, '#ffc890', 16], [-17, 13.6, 0, '#ff8a70', 10]],
      floor: [{ x: [-19.7, 7.6], z: [-9, 9], y: 7, hull: .3 }, { x: [7.4, 28.8], z: [-9, 9], y: 7, hull: .3 }, ...[[4.62, 6.2], [-6.2, -4.62]].flatMap(z => [{ x: [-14.85, -10.6], z, y: 11.7, y2: 7 }, { x: [-19.9, -16.15], z, y: 16, y2: 11.7 }]), { x: [-16.2, -14.8], z: [-6.2, 6.2], y: 11.7 }, { x: [-19.8, -15], z: [-4.5, 4.5], y: 11.7 }, { x: [-34.7, -19.8], z: [-9, 9], y: 16, hull: .3 }, { x: [-35, -31.4], z: [4.35, 5.65], y: 19.6, y2: 16 }, { x: [-35, -31.4], z: [-5.65, -4.35], y: 19.6, y2: 16 }, { x: [-49, -34.9], z: [-9, 9], y: 19.6, hull: .3 }, { x: [26.05, 29.05], z: [2.8, 4], y: 7, y2: 10 }, { x: [26.05, 29.05], z: [-4, -2.8], y: 7, y2: 10 }, { x: [29, 41], z: [-9, 9], y: 10, hull: .3 }],
      block: [[[-46, 7, -7.6], [-20.1, 16, 7.6]], [[-46, 16, -7.2], [-35.1, 19.6, 7.2]], [[8, 7, -5.6], [23.4, 10.3, 5.6]], [[9.6, 10.3, -4.7], [22.4, 13.5, 4.7]], [[29, 7, -8], [44, 10, 8]], [[-20, 11.35, -4.5], [-14.85, 11.7, 4.5]]] },
    library:   { name: 'Library', area: 'ship', dist: 3.3, show: ['Library', 'Globe', 'window'], close: ['LibraryClose'], tint: '#d9ddff', air: ['#4a56c4', '#0f0b2a', .42], sunlight: .25, lamps: [[-41.6, 9.6, 0, '#9dbcff', 13], [-37.4, 8.7, 1.6, '#ffcb98', 5], [-37.4, 8.7, -1.6, '#ffcb98', 5], [-30, 9.8, 0, '#ffd0a4', 6], [-23.2, 8.9, 4.4, '#ffcb98', 5], [-23.4, 8.9, -3.9, '#ffcb98', 5]],
      beams: [{ at: [-44.2, 9.5, 0], size: [4.1, 2.9], into: [6.5, -2.6, .5], k: .36 }, { at: [-44.2, 9.4, 4.3], size: [1.7, 2.4], into: [6, -2.5, .5], k: .36 }, { at: [-44.2, 9.4, -4.3], size: [1.7, 2.4], into: [6, -2.5, .5], k: .36 }, ...[-38.5, -33, -27.5].map(x => ({ at: [x, 9.75], both: 1, across: 'x', size: [1.5, 2], into: [0, -2.7, -3.2], k: .3 }))], box: [-43.2, -20.8, 7.5, 11, -6.6, 6.6],
      hull: 1, floor: [{ x: [-46, -20.4], z: [-9, 9], y: 7, hull: .5 }] },
    lobby:     { name: 'Entrance hall', area: 'ship', dist: 3.4, show: ['Lobby', 'DiningHall', 'Hallway', 'Cabins', 'Corridors', 'window'], air: ['#7f8ad0', '#141c30', .85], sunlight: .3, lamps: [[12.9, 9, 0, '#ffd6ac', 13], [19.2, 9, 0, '#ffd6ac', 11], [15.2, 5.6, 0, '#ffcb98', 7], [6, 5, 0, '#ffcb98', 9], [9, 8.6, 0, '#9dbcff', 4]],
      beams: [{ at: [15.7, 8.5, 5.45], both: 0, across: 'x', size: [15, 1.9], into: [0, -1.5, -2.4], k: .2 }, { at: [15.7, 8.5, -5.45], across: 'x', size: [15, 1.9], into: [0, -1.5, 2.4], k: .2 }], box: [8.35, 23, 3, 9.8, -5.2, 5.2], block: [[[15.1, 5.4, -1.5], [15.4, 8.1, 1.5]], [[20.5, 5, -1.1], [20.8, 8.1, 1.1]]],
      floor: [{ x: [8.3, 10.6], z: [-5.4, 5.4], y: 7 }, { x: [10.4, 15.4], z: [1.5, 5.4], y: 7 }, { x: [10.4, 15.4], z: [-5.4, -1.5], y: 7 }, { x: [15.2, 17.7], z: [-5.4, 5.4], y: 7 }, { x: [17.5, 20.8], z: [1.1, 5.4], y: 7 }, { x: [17.5, 20.8], z: [-5.4, -1.1], y: 7 }, { x: [20.6, 23.2], z: [-5.4, 5.4], y: 7 }, { x: [10.5, 14.4], z: [-1.15, 1.15], y: 7, y2: 4 }, { x: [14.35, 15.9], z: [-3.4, 3.4], y: 4 }, { x: [17.6, 21.3], z: [-.7, .7], y: 7, y2: 4.05 }] },
    dining:    { name: 'Dining hall', area: 'ship', dist: 3.8, hull: 1, show: ['DiningHall', 'Kitchen', 'Lobby', 'window'], tint: '#ffeedd', air: ['#5a7ac0', '#0c1826', .7], sunlight: .25, lamps: [[-13, 4.7, 0, '#ffd0a0', 15], [-6, 4.7, 0, '#ffd0a0', 13], [1.2, 4.7, 0, '#ffd0a0', 15], [15, 5.6, 0, '#ffd2a0', 8], [11, 3, 5.6, '#ffd0a0', 6], [11, 3, -5.6, '#ffd0a0', 6]],
      beams: Array.from({ length: 9 }, (_, i) => ({ at: [-15.7 + i * 3.7, 4.1], both: 1, across: 'x', size: [2, 2.7], into: [0, -3, -2.9], k: .2 })), box: [-17.4, 15.4, 1.5, 6.75, -6.9, 6.9],
      floor: [{ x: [-16.2, 15.95], z: [-9, 9], y: 1, hull: .5 }, { x: [10.5, 14.4], z: [-1.15, 1.15], y: 7, y2: 4 }, { x: [14.35, 15.9], z: [-3.4, 3.4], y: 4 }, { x: [10.5, 14.4], z: [2.1, 3.4], y: 1, y2: 4 }, { x: [10.5, 14.4], z: [-3.4, -2.1], y: 1, y2: 4 }] },
    kitchen:   { name: 'Kitchen', area: 'ship', dist: 2.9, show: ['Kitchen', 'DiningHall', 'window'], tint: '#fff0dc', air: ['#8f86c8', '#1c1428', .75], sunlight: .2, lamps: [[23, 2.2, 3.5, '#ff7a30', 11], [23.2, 2.7, 0, '#ff9a4a', 7], [18.6, 3.2, -2.6, '#ffd29a', 5], [18.6, 3.2, 2.6, '#ffd29a', 5]],
      beams: [17.42, 19.52, 21.76].map(x => ({ at: [x, 2.52], both: 1, across: 'x', size: [.75, .75], into: [0, -1.4, -1.8], k: .4 })), box: [16.5, 23.3, 1.5, 3.6, -4.9, 4.9], block: [[[17.9, 1, -.85], [22.3, 3.6, .85]]],
      hull: 1, floor: [{ x: [16.3, 24.9], z: [-9, 9], y: 1.03, hull: .5 }] },
    hall:      { name: 'Crew passage', area: 'ship', dist: 2.6, show: ['Hallway', 'Cabins', 'Corridors', 'Lobby'], tint: '#ffeeda', air: ['#4f5cc0', '#0c0920', .5], sunlight: .15, lamps: [[20.4, 6.3, 0, '#a8e0e8', 4], [25.6, 5.9, 0, '#ffc68e', 6], [30, 5.9, 0, '#ffc68e', 6], [34.3, 5.9, 0, '#ffc68e', 6]], box: [16.7, 37.6, 4.5, 6.65, -.8, .8],
      floor: [{ x: [21.2, 37.5], z: [-.72, .72], y: 4.05 }, { x: [17.6, 21.3], z: [-.7, .7], y: 7, y2: 4.05 }] },
    crew:      { name: 'Crew quarters', area: 'ship', dist: 2.5, show: ['CrewQuarters', 'Cabins', 'Corridors', 'Hallway', 'window'], air: ['#6260cc', '#120c2a', .65], sunlight: .15, lamps: [[22.8, 6.3, 5, '#ff9ed0', 6], [21, 5.4, 1.9, '#ffb868', 6], [24, 5.1, 2.3, '#40c8ff', 6], [22.8, 5.6, 5.6, '#9dbcff', 4]],
      beams: [21.76, 23.86].map(x => ({ at: [x, 5.1], hull: 1, across: 'x', size: [.85, .85], into: [0, -1.02, -2.7], k: .55 })), box: [20.9, 24.75, 4.5, 6.6, 1.25, 6],
      floor: [{ x: [20.7, 24.95], z: [1.1, 8], y: 4.07, hull: .4 }] },
    apollo:    { name: "Apollo's quarters", area: 'ship', dist: 3.4, show: ['ApolloQuarters', 'Aquarium', 'AquariumFish', 'window'], tint: '#cfc8f6', air: ['#7a4aa0', '#14060f', .5], sunlight: .15, lamps: [[-29.4, 13.5, -4.2, '#2f8dff', 34], [-24.6, 13.5, -4.2, '#2f8dff', 30], [-27, 14.6, -4.2, '#58c4ff', 12], [-40.4, 13.5, -1.3, '#ffa050', 8], [-37.8, 14.4, .6, '#ff8a5a', 6], [-23.6, 13.4, 3.2, '#ff8a5a', 6]],
      beams: [{ at: [-26.1, 13.35, -4.25], size: [5.1, 2.4], into: [3.6, -1.7, .4], color: '#2f9bff', k: .42, water: 1, pane: .1, pool: 1 }, { at: [-27.9, 13.35, -4.25], size: [5.1, 2.4], into: [-3.6, -1.7, .4], color: '#2f9bff', k: .42, water: 1, pane: .1, pool: 1 }, { at: [-45.2, 14, 0], size: [4.1, 2.7], into: [5, -2.4, .4], k: .3 }], box: [-43.6, -20.8, 12.2, 15.4, -6.4, 6.4],
      hull: 1, floor: [{ x: [-47, -20.4], z: [-9, 9], y: 11.7, hull: .5 }] },
    charlotte: { name: "Charlotte's quarters", area: 'ship', dist: 2.9, show: ['CharlotteQuarters', 'TarotCards', 'window'], air: ['#6a55c0', '#180b30', .6], sunlight: .15, lamps: [[-40.1, 17.75, 0, '#ffc080', 13], [-40, 18.4, 0, '#ffd0a4', 4], [-44, 18, 3.6, '#9dbcff', 7], [-44, 18, -3.6, '#9dbcff', 7], [-43, 17.4, -3.4, '#ffd0a4', 4]],
      beams: [3.6, -3.6].map(z => ({ at: [-46.1, 18, z], size: [1.6, 1.8], into: [4.6, -1.8, -z * .12], k: .5 })).concat([-40.5, -37.5].map(x => ({ at: [x, 17.85], both: 1, across: 'x', size: [1.3, 1.6], into: [0, -1.7, -2], k: .28 }))), box: [-45, -35.5, 16.5, 19, -5.4, 5.4],
      hull: 1, floor: [{ x: [-48, -35.1], z: [-9, 9], y: 16.05, hull: .4 }] },
    port:      { name: 'Opal Port', area: 'port', dist: 5, show: ['Port', 'outside'], lamps: [[-14, 5.4, 26.5], [-2, 5.4, 26.5], [24, 5.6, 30], [8, 5.6, 33]], power: 22, sun: [0, 0, 26],
      floor: [{ x: [-34, 36], z: [14.4, 41], y: 2.6 }], block: [[[-46, 0, 40], [50, 14, 60]], [[-46, 0, -9], [46, 9, 9]]] },
    island:    { name: 'Island', area: 'island', dist: 5, show: ['Island', 'outside'], lamps: [[0, 3, 95.5, '#ffb070'], [-4.5, 3.4, 92], [0, 3.4, 72], [9.6, 3.4, 98]], power: 22, sun: [0, 0, 92], fire: [0, 1, 95.5],
      floor: [{ x: [-40, 40], z: [70, 118], y: .8, round: [0, 96, 42, 26] }], block: [] },
    lab:       { name: 'F.A.T.E. Labs', area: 'lab', dist: 3, show: ['Lab'], lamps: [[397, 3, 0], [403, 3, 0], [412, 2.6, 0], [427, 3.6, 0, '#9ff7ff']], power: 9, indoor: 1, box: [393.4, 436, .5, 3.3, -9, 9], floor: [{ x: [393.6, 406.6], z: [-4.4, 3], y: 0 }] },
    home:      { name: 'Home', area: 'home', show: ['Home'], lamps: [[495.9, 1.9, -3], [501, 2.8, .5]], power: 9, indoor: 1, floor: [] },
    dream:     { name: 'Dream', area: 'dream', show: ['Dream'], lamps: [], indoor: 1, grey: 1, floor: [] },
    storm:     { name: 'Dark ocean', area: 'storm', show: [], lamps: [], storm: 1, floor: [] },
    open:      { name: 'Open waters', area: 'open', show: ['outside'], lamps: [], floor: [] }
  },
  // [room, where the door is, room beyond, where you come out, facing]. One line each way.
  DOORS: [
    ['deck', [-19.3, 7, 0], 'library', [-24, 7, .4], -1.57], ['library', [-20.9, 7, 0], 'deck', [-17.9, 7, 0], 1.57],
    ['deck', [-19.3, 11.7, 0], 'apollo', [-23.8, 11.7, .4], -1.57], ['apollo', [-20.9, 11.7, 0], 'deck', [-17.8, 11.7, 0], 1.57],
    ['deck', [-34.3, 16, 0], 'charlotte', [-37.9, 16.05, 2.2], -1.57], ['charlotte', [-35.8, 16.05, 0], 'deck', [-32.6, 16, 1.8], 1.57],
    ['deck', [7.3, 7, 0], 'lobby', [9.5, 7, 0], 1.57], ['lobby', [8.7, 7, 0], 'deck', [6.4, 7, 0], -1.57],
    // 'walk': a staircase. No button, the room changes as Alex walks past the point.
    ['lobby', [14.7, 4, 0], 'dining', [8.4, 1, 0], -1.57, 'walk'], ['dining', [13.4, 4.77, 0], 'lobby', [9.4, 7, 0], -1.57, 'walk'],
    ['lobby', [20.6, 4.6, 0], 'hall', [22, 4.05, 0], 1.57, 'walk'], ['hall', [19.5, 5.49, 0], 'lobby', [16.2, 7, 0], -1.57, 'walk'],
    ['hall', [22.81, 4.05, .7], 'crew', [22.81, 4.07, 3.6], 0], ['crew', [22.81, 4.07, 1.35], 'hall', [22.81, 4.05, 0], 1.57],
    ['dining', [15.4, 1, 3.3], 'kitchen', [19, 1.03, 2.9], 1.57], ['kitchen', [16.6, 1.03, 3.3], 'dining', [12.8, 1, 3.4], -1.57],
    ['dining', [15.4, 1, -3.3], 'kitchen', [19, 1.03, -2.9], 1.57], ['kitchen', [16.6, 1.03, -3.3], 'dining', [12.8, 1, -3.4], -1.57]
  ]
};
