/* Sound for the game: sea, wind, rain, fire, crowd, footsteps and doors, all made in the browser, so there are no sound files.
   MIX says how loud each layer is in each room (0 to 1). To add your own music, see MUSIC in overworld.js. */
{
const MIX = {
  open: { sea: .8, wind: .35 }, deck: { sea: .75, wind: .45 }, library: { hull: .7, sea: .1 }, lobby: { hull: .5, sea: .15, crowd: .15 }, dining: { hull: .6, crowd: .3 }, kitchen: { hull: .5, sizzle: .35, fire: .25 }, hall: { hull: .9 }, crew: { hull: .8, sea: .08 },
  apollo: { hull: .5, bubbles: .7, sea: .08 }, charlotte: { hull: .5, sea: .16, wind: .1 }, port: { sea: .4, crowd: .75 }, island: { sea: .55, wind: .2, fire: .5 }, lab: { hum: .6, bubbles: .3 }, home: { wind: .12 }, dream: { chord: .5, wind: .25 }, storm: { rain: .6, wind: .7, sea: .7, rumble: .7 }
};
const KEY = 'seafoam-sound'; let on = true; try { on = localStorage.getItem(KEY) !== 'off'; } catch {}
let ctx = null, out, layers = {}, room = '', noise, brown, creak = 0, music = null, track = '';
const loop = (seconds, fill) => { const b = ctx.createBuffer(1, ctx.sampleRate * seconds, ctx.sampleRate); fill(b.getChannelData(0), ctx.sampleRate); return b; };
const play = (buffer, to, rate = 1) => { const s = ctx.createBufferSource(); s.buffer = buffer; s.loop = true; s.playbackRate.value = rate; s.connect(to); s.start(0, Math.random() * buffer.duration); return s; };
const filter = (type, f, q = .7) => { const n = ctx.createBiquadFilter(); n.type = type; n.frequency.value = f; n.Q.value = q; return n; };
const swell = (gain, speed, depth) => { const o = ctx.createOscillator(), g = ctx.createGain(); o.frequency.value = speed; g.gain.value = depth; o.connect(g).connect(gain.gain); o.start(); };
function start() {
  ctx = new (window.AudioContext || window.webkitAudioContext)(); out = ctx.createGain(); out.gain.value = 0; const limit = ctx.createDynamicsCompressor(); out.connect(limit).connect(ctx.destination); out.gain.setTargetAtTime(on ? .5 : 0, ctx.currentTime, .6);
  noise = loop(3, d => { for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1; }); brown = loop(6, d => { let v = 0; for (let i = 0; i < d.length; i++) { v = (v + .02 * (Math.random() * 2 - 1)) / 1.02; d[i] = v * 3.2; } const n = 9000; for (let i = 0; i < n; i++) { const k = i / n; d[d.length - n + i] = d[d.length - n + i] * (1 - k) + d[i] * k; } });
  const layer = (name, build) => { const g = ctx.createGain(); g.gain.value = 0; g.connect(out); build(g); layers[name] = g; };
  const sub = (g, v) => { const n = ctx.createGain(); n.gain.value = v; n.connect(g); return n; };
  layer('sea', g => { const a = sub(g, .8), f = filter('lowpass', 480); play(brown, f); f.connect(a); swell(a, .11, .35); const b = sub(g, .035), h = filter('bandpass', 1500, .5); play(noise, h, .7); h.connect(b); swell(b, .083, .03); });
  layer('wind', g => { const a = sub(g, .09), f = filter('bandpass', 420, 1.1); play(noise, f, .5); f.connect(a); swell(a, .07, .055); });
  layer('hull', g => { const a = sub(g, .55), f = filter('lowpass', 170); play(brown, f); f.connect(a); swell(a, .09, .2); });
  layer('rain', g => { const f = filter('highpass', 1700); play(noise, f); f.connect(sub(g, .13)); });
  layer('rumble', g => { const a = sub(g, .9), f = filter('lowpass', 75); play(brown, f, .6); f.connect(a); swell(a, .05, .6); });
  layer('sizzle', g => { const f = filter('highpass', 4200); play(noise, f); const a = sub(g, .035); f.connect(a); swell(a, .31, .014); });
  layer('fire', g => { const b = loop(5, (d, r) => { for (let k = 0; k < 70; k++) { const at = Math.random() * (d.length - 900) | 0, a = Math.random() ** 2; for (let i = 0; i < 800; i++) d[at + i] += (Math.random() * 2 - 1) * a * Math.exp(-i / 90); } }), f = filter('bandpass', 1300, .6); play(b, f); f.connect(sub(g, .55)); const l = filter('lowpass', 220); play(brown, l, 1.5); l.connect(sub(g, .22)); });
  layer('crowd', g => { const b = loop(9, (d, r) => { for (let v = 0; v < 9; v++) { let env = 0, goal = 0, p = 0; const pitch = 105 + v * 17; for (let i = 0; i < d.length; i++) { if (i % 2600 === 0) goal = Math.random() < .5 ? Math.random() : 0; env += (goal - env) * .0009; p += pitch * (1 + .06 * Math.sin(i / 5200 + v)) / r; d[i] += env * ((p % 1) * 2 - 1) * .09; } } for (let i = 0; i < 6000; i++) { const k = i / 6000; d[i] *= k; d[d.length - 1 - i] *= k; } }), f = filter('bandpass', 560, 1.1), h = filter('lowpass', 1300); play(b, f); f.connect(h).connect(sub(g, .34)); });
  layer('bubbles', g => { const b = loop(7, (d, r) => { for (let k = 0; k < 34; k++) { const at = Math.random() * (d.length - 4000) | 0, f = 380 + Math.random() * 700, a = .1 + Math.random() * .2; let p = 0; for (let i = 0; i < 3000; i++) { p += (f + i * .28) / r; d[at + i] += Math.sin(p * 6.283) * a * Math.exp(-i / 700) * Math.min(1, i / 60); } } }); play(b, sub(g, .22)); const l = filter('lowpass', 320); play(brown, l); l.connect(sub(g, .12)); });
  layer('hum', g => { for (const [f, v] of [[110, .035], [165.4, .02], [220.7, .012]]) { const o = ctx.createOscillator(); o.frequency.value = f; const a = sub(g, v); o.connect(a); o.start(); swell(a, .13 + f / 2000, v * .4); } });
  layer('chord', g => { for (const [f, v] of [[196, .035], [246.9, .025], [293.7, .025], [440, .01]]) { const o = ctx.createOscillator(); o.type = 'triangle'; o.frequency.value = f; const a = sub(g, v); o.connect(a); o.start(); swell(a, .05 + f / 6000, v * .7); } });
  mix(); setInterval(() => { if (on && !document.hidden && layers.hull.gain.value > .3 && Math.random() < .13) groan(); }, 1500);
}
function mix() { if (!ctx) return; const m = MIX[room] || {}; for (const n in layers) layers[n].gain.setTargetAtTime(m[n] || 0, ctx.currentTime, .9); }
// one short filtered burst of noise
function hit(freq, len, vol, type = 'bandpass', q = 1, when = 0) { if (!ctx || !on || ctx.state !== 'running') return; const t = ctx.currentTime + when, s = ctx.createBufferSource(), f = filter(type, freq, q), g = ctx.createGain(); s.buffer = noise; g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(vol, t + .006); g.gain.exponentialRampToValueAtTime(.0008, t + len); s.connect(f).connect(g).connect(out); s.start(t, Math.random() * 2, len + .05); }
function groan() { const t = ctx.currentTime, o = ctx.createOscillator(), g = ctx.createGain(), f = filter('bandpass', 330, 5), p = 62 + Math.random() * 30; o.type = 'sawtooth'; o.frequency.setValueAtTime(p, t); o.frequency.linearRampToValueAtTime(p * (1.12 + Math.random() * .15), t + .7); o.frequency.linearRampToValueAtTime(p * .95, t + 1.3); g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(.05, t + .35); g.gain.linearRampToValueAtTime(0, t + 1.3); o.connect(f).connect(g).connect(out); o.start(t); o.stop(t + 1.4); }
// your own music, if a file is named for this part of the game
function tune(name) { const file = (window.OVERWORLD?.MUSIC || {})[name] || ''; if (file === track) return; track = file; const old = music; music = null; if (old) { const t = setInterval(() => { old.volume = Math.max(0, old.volume - .05); if (!old.volume) { old.pause(); clearInterval(t); } }, 60); } if (!file) return; const m = music = new Audio(file); m.loop = true; m.volume = 0; m.muted = !on; m.play().catch(() => {}); const t = setInterval(() => { if (music !== m) return clearInterval(t); m.volume = Math.min(.55, m.volume + .02); if (m.volume >= .55) clearInterval(t); }, 60); }
const wake = () => { try { if (!ctx) start(); else if (ctx.state === 'suspended' && !document.hidden) ctx.resume(); if (music?.paused) music.play().catch(() => {}); } catch (e) { console.warn('No sound', e); } };
for (const t of ['pointerup', 'keydown', 'touchend']) addEventListener(t, wake, { capture: true, passive: true });
document.addEventListener('visibilitychange', () => { if (!ctx) return; if (document.hidden) { ctx.suspend(); music?.pause(); } else { ctx.resume(); if (on) music?.play().catch(() => {}); } });
window.Sound = {
  get on() { return on; }, get state() { return { room, ctx: ctx?.state, levels: Object.fromEntries(Object.entries(layers).map(([k, g]) => [k, +g.gain.value.toFixed(2)])) }; },
  toggle() { on = !on; try { localStorage.setItem(KEY, on ? 'on' : 'off'); } catch {} if (ctx) out.gain.setTargetAtTime(on ? .5 : 0, ctx.currentTime, .15); if (music) music.muted = !on; return on; },
  room(name, part) { if (name !== room) { room = name; mix(); } tune(part || window.OVERWORLD?.ROOMS[name]?.area || ''); },
  step(area) { if (area === 'island') hit(900 + Math.random() * 300, .11, .1, 'bandpass', .6); else if (area === 'port') hit(1500 + Math.random() * 400, .05, .12, 'bandpass', 1.6); else { hit(170 + Math.random() * 50, .09, .5, 'lowpass', 1); hit(1100 + Math.random() * 300, .03, .06); } },
  door() { hit(120, .16, .9, 'lowpass'); hit(2200, .03, .1, 'bandpass', 3, .02); hit(95, .2, .8, 'lowpass', 1, .3); }, talk() { hit(760, .05, .12, 'bandpass', 6); }
};
}
