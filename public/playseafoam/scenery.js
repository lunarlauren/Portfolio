// Painted backdrops for the story scenes: flat shapes and hard-edged light, like the show.
// Each one is a 1600x900 drawing. Phones see only the middle ~550 units, so what matters sits there.
const Scenery = (() => {
  const sky = (x = 0, y = 0, w = 1600, h = 900) => `<image href="art/moons.webp" x="${x}" y="${y}" width="${w}" height="${h}" preserveAspectRatio="xMidYMid slice"/>`;
  const rect = (x, y, w, h, f, r = 0) => `<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${f}"${r ? ` rx="${r}"` : ''}/>`;
  const poly = (p, f, o = 1) => `<polygon points="${p}" fill="${f}" opacity="${o}"/>`;
  const path = (d, f, o = 1) => `<path d="${d}" fill="${f}" opacity="${o}"/>`;
  const line = (d, s, w, o = 1) => `<path d="${d}" fill="none" stroke="${s}" stroke-width="${w}" stroke-linecap="round" opacity="${o}"/>`;
  const each = (n, f) => Array.from({ length: n }, (_, i) => f(i)).join('');
  // Same "random" numbers every time, so a room never changes between lines
  const dice = seed => () => (seed = (seed * 16807) % 2147483647) / 2147483647;

  // Ship rooms share one build; the colours say whose room it is
  const rooms = {
    crew: ['#1b2566', '#141a4d', '#2a3a8c', '#0d1138', '#5b4bb5', '#8a6fe0', '#56d8f0'],
    apollo: ['#5e1238', '#430c2c', '#8a1d46', '#260619', '#a3264a', '#e0486a', '#ff9d8a'],
    captain: ['#37205f', '#281747', '#53338a', '#160b2d', '#8c3f97', '#ff6ad5', '#ffc0ee'],
    dining: ['#123f5c', '#0d2f49', '#1c5f7d', '#071c30', '#2b8b95', '#ffd98a', '#a9fff0']
  };
  function room(k) {
    const [wall, dark, trim, floor, cloth, accent, light] = rooms[k];
    return rect(0, 0, 1600, 900, wall) +
      each(9, i => rect(i * 200 - 10, 0, 20, 660, dark)) + rect(0, 90, 1600, 18, trim) + rect(0, 520, 1600, 14, trim) + rect(0, 534, 1600, 130, dark) +
      `<clipPath id="port"><circle cx="800" cy="330" r="188"/></clipPath><circle cx="800" cy="330" r="226" fill="${dark}"/><circle cx="800" cy="330" r="212" fill="${trim}"/><g clip-path="url(#port)">${sky(380, 140, 960, 540)}</g>` +
      line('M660 250A162 162 0 0 1 800 168', '#fff', 8, .35) +
      each(8, i => { const a = i * Math.PI / 4 + .4; return `<circle cx="${800 + 212 * Math.cos(a)}" cy="${330 + 212 * Math.sin(a)}" r="9" fill="${light}" opacity=".7"/>`; }) +
      rect(0, 660, 1600, 240, floor) + poly('680,660 920,660 1130,900 470,900', light, .16) + poly('800,518 1010,660 590,660', light, .07) +
      // left: a bunk (a laid table in the dining hall). right: desk with a lamp
      (k === 'dining' ? rect(20, 560, 470, 24, accent, 6) + poly('20,584 490,584 470,650 40,650', light, .55) + rect(70, 650, 24, 90, cloth) + rect(416, 650, 24, 90, cloth) + each(3, i => rect(80 + i * 140, 548, 90, 12, light, 6) + poly(`${176 + i * 140},510 ${204 + i * 140},510 ${190 + i * 140},536`, light, .8) + rect(188 + i * 140, 534, 4, 26, light)) :
        rect(40, 500, 400, 170, cloth, 26) + rect(40, 560, 400, 170, accent, 22) + rect(40, 600, 400, 130, cloth) + rect(70, 480, 130, 74, light, 20)) +
      rect(1170, 540, 380, 22, accent) + rect(1200, 562, 22, 170, cloth) + rect(1500, 562, 22, 170, cloth) + rect(1240, 510, 120, 30, light, 4) + rect(1250, 490, 96, 22, accent, 4) +
      poly('1430,400 1500,400 1530,460 1400,460', light) + rect(1460, 460, 8, 80, accent) + poly('1400,460 1530,460 1640,660 1290,660', light, .13);
  }
  function library() {
    const r = dice(77), books = ['#8a5cff', '#3a5bd0', '#16b4c4', '#c94fa8', '#5b3fa8', '#223a8f', '#e88bc0', '#2b7f96'];
    const shelf = x0 => rect(x0, 40, 460, 640, '#1a1147') + each(5, k => {
      const base = 160 + k * 122; let x = x0 + 18, s = rect(x0 + 14, 58 + k * 122, 432, 104, '#0c0828');
      while (x < x0 + 418) { const w = 14 + r() * 22, h = 58 + r() * 38; s += r() < .1 ? '' : rect(x, base - h, w, h, books[r() * 8 | 0]) + (r() < .5 ? rect(x, base - h + 12, w, 6, '#fff6a8') : ''); x += w + 2; }
      return s + rect(x0, base, 460, 18, '#33227a');
    });
    return rect(0, 0, 1600, 900, '#1b1650') + shelf(-360) + shelf(100) + shelf(1040) + shelf(1500) +
      `<clipPath id="win"><path d="M600 640V260a200 200 0 0 1 400 0v380z"/></clipPath>` + path('M572 662V260a228 228 0 0 1 456 0v402z', '#4a35a0') + `<g clip-path="url(#win)">${sky(330, 70, 1140, 642)}</g>` +
      line('M800 60V640M600 300H1000M600 470H1000', '#4a35a0', 14) + rect(560, 640, 480, 26, '#6a4fd0') +
      rect(0, 680, 1600, 220, '#0c0830') + poly('610,680 790,680 730,900 400,900', '#6fe9ff', .17) + poly('810,680 990,680 1200,900 870,900', '#6fe9ff', .17) +
      line('M455 690L540 50M515 690L590 50', '#e88bc0', 11) + each(8, i => line(`M${464 + i * 9.6} ${630 - i * 74}h62`, '#e88bc0', 9)) +
      rect(1090, 640, 90, 24, '#16b4c4', 3) + rect(1098, 616, 78, 24, '#c94fa8', 3) + rect(1086, 594, 84, 22, '#fff6a8', 3);
  }
  function lab() {
    return rect(0, 0, 1600, 900, '#2f7f96') + each(9, i => rect(i * 200 - 100, 0, 6, 640, '#25697f')) + rect(0, 0, 1600, 70, '#1d5468') + rect(180, 26, 1240, 18, '#eaffff', 9) +
      // watching screen: the sea, seen as data
      rect(560, 130, 480, 330, '#12384a', 30) + `<clipPath id="scr"><rect x="582" y="152" width="436" height="286" rx="16"/></clipPath><g clip-path="url(#scr)">${sky(500, 130, 600, 338)}<g stroke="#8ffcf0" stroke-width="2" opacity=".4">${each(9, i => `<path d="M${590 + i * 54} 150v290M580 ${160 + i * 36}h440"/>`)}</g></g>` +
      line('M610 380L690 330L750 360L840 260L910 300L990 210', '#ff6ad5', 7) + `<circle cx="840" cy="260" r="13" fill="#fff6a8"/>` +
      // tanks
      each(2, k => { const x = 210 + k * 960; return rect(x - 20, 120, 260, 40, '#dffcff', 14) + rect(x, 160, 220, 440, '#66dbe8') + rect(x, 250, 220, 350, '#24a5bd') + rect(x + 20, 170, 22, 420, '#dffcff', 11) + each(6, i => `<circle cx="${x + 80 + (i * 47) % 110}" cy="${560 - i * 52}" r="${7 + i % 3 * 5}" fill="#c9fbff" opacity=".7"/>`) + rect(x - 20, 600, 260, 50, '#dffcff', 14); }) +
      rect(0, 650, 1600, 250, '#174558') + poly('180,650 1420,650 1600,740 0,740', '#bff9ff', .16) + rect(600, 520, 400, 26, '#dffcff', 8) + rect(640, 546, 320, 104, '#7fb9c6') + each(6, i => rect(664 + i * 48, 570, 30, 14, i % 3 ? '#12384a' : '#ff6ad5', 4));
  }
  function home() {
    return rect(0, 0, 1600, 900, '#8d4a6b') + each(20, i => rect(i * 80, 0, 38, 640, '#985372')) + rect(0, 600, 1600, 40, '#6b3155') +
      rect(590, 90, 420, 400, '#5a2748') + rect(612, 112, 376, 356, '#ffb58a') + rect(612, 112, 376, 120, '#ff8f8a') + `<circle cx="850" cy="300" r="62" fill="#fff6c9"/>` +
      `<clipPath id="hw"><rect x="612" y="112" width="376" height="356"/></clipPath><g clip-path="url(#hw)">` + path('M600 400q90-60 190-10t210-20v110H600z', '#6d8a6a') + rect(690, 250, 20, 180, '#4a3040') + `<circle cx="700" cy="250" r="66" fill="#47704f"/><circle cx="744" cy="284" r="42" fill="#5b8a5c"/></g>` + line('M800 112V468M612 290H988', '#5a2748', 14) +
      path('M560 70h100q-10 220-90 440h-40z', '#e9728a') + path('M1040 70H940q10 220 90 440h40z', '#e9728a') + rect(520, 58, 560, 18, '#fff0d8', 9) +
      rect(0, 640, 1600, 260, '#4b2140') + poly('640,640 960,640 1180,900 420,900', '#ffcf9a', .28) +
      rect(1120, 470, 440, 200, '#3f6f8f', 40) + rect(1090, 540, 90, 150, '#5490b0', 26) + rect(1500, 540, 90, 150, '#5490b0', 26) + rect(1170, 580, 340, 90, '#5490b0', 16) +
      rect(150, 150, 130, 160, '#fff0d8') + rect(166, 166, 98, 128, '#4a7d9a') + rect(320, 190, 100, 120, '#fff0d8') + rect(334, 204, 72, 92, '#e9728a') +
      rect(100, 520, 330, 24, '#c98a5a') + rect(120, 544, 24, 130, '#8f5a3c') + rect(386, 544, 24, 130, '#8f5a3c') + rect(236, 470, 50, 50, '#ffcf9a', 8) + line('M260 470q-30-50-10-90M262 470q30-40 34-76', '#5b8a5c', 9);
  }
  function port() {
    const r = dice(41), town = (y, f, lit, n, min, max) => each(n, i => { const w = 1600 / n, h = min + r() * (max - min); return rect(i * w, y - h, w + 1, h, f) + (r() < .45 ? poly(`${i * w},${y - h} ${i * w + w / 2},${y - h - 46} ${i * w + w},${y - h}`, f) : '') + each(6, j => r() < .5 ? rect(i * w + 16 + (j % 2) * w * .45, y - h + 20 + (j >> 1) * 44, 16, 22, lit, 3) : ''); });
    return `<linearGradient id="dusk" x2="0" y2="1"><stop offset="0" stop-color="#1a2470"/><stop offset=".45" stop-color="#7a3fae"/><stop offset=".8" stop-color="#ff86b8"/><stop offset="1" stop-color="#ffd0a8"/></linearGradient>` + rect(0, 0, 1600, 640, 'url(#dusk)') +
      `<circle cx="900" cy="210" r="92" fill="#ffe9f2"/><circle cx="866" cy="196" r="84" fill="#6a3ba6"/><circle cx="690" cy="130" r="34" fill="#ffe9f2"/><circle cx="677" cy="125" r="31" fill="#3f2f90"/>` +
      town(600, '#5a3a9a', '#ffd98a', 15, 60, 190) + town(640, '#2e1f66', '#fff6a8', 11, 50, 170) +
      rect(0, 640, 1600, 260, '#1a2f6e') + each(26, i => rect(r() * 1600, 655 + r() * 110, 40 + r() * 130, 5, i % 3 ? '#ff9fc0' : '#56d8f0', 3)) +
      poly('0,760 1600,760 1600,900 0,900', '#160c3a') + each(14, i => rect(i * 120, 760, 5, 140, '#2e1f66')) + each(5, i => rect(120 + i * 340, 690, 34, 90, '#2e1f66', 6) + `<circle cx="${137 + i * 340}" cy="678" r="15" fill="#fff6a8"/>`) + line('M137 720q170 60 340 0t340 0t340 0t340 0', '#c94fa8', 7);
  }
  function island(k) {
    const palm = (x, y, s, f) => `<g transform="translate(${x} ${y}) scale(${s} ${Math.abs(s)})">${path('M-14 0Q-6-170 40-300l22 8Q22-160 22 0z', f)}${[[-190, -330], [-140, -430], [40, -470], [210, -420], [250, -300]].map(([a, b]) => path(`M50-300Q${a * .5} ${b - 40} ${a} ${b + 70}Q${a * .4 + 20} ${b + 40} 50-300z`, f)).join('')}</g>`;
    return sky(0, -20, 1600, 900) + path('M0 610q260-90 520-30t420 0t660-20v340H0z', '#0d3f66') + line('M0 640q260-60 520-20t420 0t660-14', '#8ffcf0', 6, .7) +
      path('M0 700q380-70 800-30t800-20v250H0z', '#4a3a86') + path('M0 760q420-60 860-20t740-20v180H0z', '#33276a') +
      palm(150, 760, 1.25, '#0b1238') + palm(1440, 750, -1.4, '#0b1238') + palm(1230, 720, -.8, '#141c55') +
      (k === 'camp' ? poly('930,690 1060,520 1190,690', '#c94fa8') + poly('1060,520 1190,690 1240,670', '#8a2f86') + poly('1020,690 1060,580 1100,690', '#2a0f4d') +
        `<ellipse cx="800" cy="720" rx="260" ry="50" fill="#ffb15a" opacity=".25"/>` + path('M800 590q56 66 34 118h-68q-22-52 34-118z', '#ff7a4a') + path('M800 636q30 40 18 74h-36q-12-34 18-74z', '#fff6a8') + line('M752 722L850 702M752 702L850 722', '#1a0d38', 15) : '');
  }
  function ocean(k) {
    return sky(0, -25, 1600, 900) + each(7, i => line(`M${(i * 331) % 1300} ${545 + i * 14}h${120 + (i * 67) % 160}`, '#6ff0ea', 4, .5)) + (k === 'open' ? path('M0 640q200-50 400 0t400 0t400 0t400 0v260H0z', '#0d3a78') + path('M0 730q200-50 400 0t400 0t400 0t400 0v170H0z', '#0a2459') + line('M0 640q200-50 400 0t400 0t400 0t400 0', '#9ff7e4', 6, .8) :
      // the Sunset's deck
      line('M250 0L120 640M360 0L300 640M1350 0L1480 640M1240 0L1300 640', '#23134f', 9) + each(6, i => line(`M${232 - i * 21} ${90 + i * 100}h${112 + i * 11}M${1258 + i * 9} ${90 + i * 100}h${112 + i * 11}`, '#23134f', 6)) +
      rect(0, 590, 1600, 26, '#a04dbf') + rect(0, 590, 1600, 8, '#ff9fe3') + each(17, i => path(`M${i * 100 - 10} 616h26q-4 24 6 46t0 58h-38q-10-36 0-58t6-46z`, '#5a2f96')) + rect(0, 716, 1600, 24, '#43207c') +
      rect(0, 740, 1600, 160, '#1d0f45') + each(15, i => line(`M${800 + (i - 7) * 90} 740L${800 + (i - 7) * 180} 900`, '#33206e', 5)));
  }
  function storm() {
    const r = dice(9);
    return `<linearGradient id="gloom" x2="0" y2="1"><stop offset="0" stop-color="#0a1030"/><stop offset="1" stop-color="#2e4a86"/></linearGradient>` + rect(0, 0, 1600, 900, 'url(#gloom)') +
      path('M0 0h1600v120q-90 80-210 30t-240 30t-260-20t-250 20t-260-30T0 170z', '#1a2156') + path('M0 0h1600v60q-110 70-240 20t-270 24t-290-16t-270 14T0 90z', '#0d1236') +
      poly('860,130 790,300 842,300 770,470 930,260 872,260 940,130', '#fff6c9') +
      // the serpent's back, breaking the surface
      path('M430 660q20-260 170-250t130 250h-56q0-180-84-180t-90 180z', '#14806f') + path('M980 670q20-180 130-176t110 176h-52q-4-120-62-120t-68 120z', '#14806f') + each(5, i => poly(`${500 + i * 38},${446 - [0, 26, 32, 20, -8][i]} ${524 + i * 38},${400 - [0, 26, 32, 20, -8][i]} ${540 + i * 38},${448 - [0, 26, 32, 20, -8][i]}`, '#3ff0c4')) +
      path('M0 640q100-90 200 0t200 0t200 0t200 0t200 0t200 0t200 0t200 0v260H0z', '#1a5a9a') + line('M0 640q100-90 200 0t200 0t200 0t200 0t200 0t200 0t200 0t200 0', '#c9fbff', 9) + path('M-100 740q100-90 200 0t200 0t200 0t200 0t200 0t200 0t200 0t200 0t200 0v160H-100z', '#0d3270') + line('M-100 740q100-90 200 0t200 0t200 0t200 0t200 0t200 0t200 0t200 0t200 0', '#6fd9f0', 8) +
      each(70, () => { const x = r() * 1650, y = r() * 760; return line(`M${x | 0} ${y | 0}l-16 58`, '#c9f7ff', 3, .35); });
  }
  const themes = { cabin: () => room('crew'), library, lab, home, port, island, storm, ocean };
  // Places with their own version of a theme
  const places = {
    "Apollo's quarters": ['cabin', () => room('apollo')], "Captain's quarters": ['cabin', () => room('captain')], 'Dining hall': ['cabin', () => room('dining')],
    'Island campsite': ['island', () => island('camp')], 'Open waters': ['ocean', () => ocean('open')]
  };
  return (theme, place) => {
    const own = places[place], draw = own && own[0] === theme ? own[1] : themes[theme] || ocean;
    return `<svg viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice" aria-hidden="true">${draw()}</svg>`;
  };
})();
