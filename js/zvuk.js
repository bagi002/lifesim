// Zvuk igre: scene, koraci, vrata, tisina prostorije, dvoriste, muzika.
const C = new (window.AudioContext || window.webkitAudioContext)({latencyHint: 'interactive', sampleRate: 48000}); export const ctx = C;
const g = v => { const n = C.createGain(); n.gain.value = v; return n }, GL = g(1), KANAL = {scena: g(1), sitno: g(.55), okolina: g(.5), muzika: g(.35), sucelje: g(.5)}; const kom = C.createDynamicsCompressor(); kom.threshold.value = -10; kom.ratio.value = 3; for (const k in KANAL) KANAL[k].connect(GL); GL.connect(kom); kom.connect(C.destination);
export const jacina = (k, v) => { (k == 'sve' ? GL : KANAL[k]).gain.setTargetAtTime(v, C.currentTime, .05) }, budi = () => C.state == 'suspended' ? C.resume() : null, pauza = p => p ? C.suspend() : C.resume();
const OST = new Map(); export async function ucitaj(u) { const r = await fetch(u); if (!r.ok) throw new Error('nema zvuka ' + u); return C.decodeAudioData(await r.arrayBuffer()) }
export const stalni = u => { if (!OST.has(u)) OST.set(u, ucitaj(u).catch(() => null)); return OST.get(u) };
export function pusti(buf, {vrsta = 'sitno', jac = 1, krug = false, od = 0, bas = 0, strana = 0, ulaz = 0, brz = 1} = {}) {
 const s = C.createBufferSource(), v = g(ulaz ? 0 : jac); s.buffer = buf; s.loop = krug; s.playbackRate.value = brz; let n = s; if (bas) { const f = C.createBiquadFilter(); f.type = 'lowpass'; f.frequency.value = bas; n.connect(f); n = f } if (strana && C.createStereoPanner) { const p = C.createStereoPanner(); p.pan.value = strana; n.connect(p); n = p } n.connect(v); v.connect(KANAL[vrsta]); const t0 = C.currentTime + .005; s.start(t0, od); if (ulaz) { v.gain.setValueAtTime(0, t0); v.gain.linearRampToValueAtTime(jac, t0 + ulaz) }
 return {vrijeme: () => C.state == 'running' ? Math.max(0, C.currentTime - t0 - (C.outputLatency || 0) + od) : null, stani: (rep = .15) => { try { v.gain.cancelScheduledValues(C.currentTime); v.gain.setTargetAtTime(0, C.currentTime, rep / 3); s.stop(C.currentTime + rep + .05) } catch { } }, jac: x => v.gain.setTargetAtTime(x, C.currentTime, .3), kraj: f => s.onended = f};
}
// ---- sitni zvuci: vise snimaka istog zvuka, da se ne ponavlja isti
let SP = {}; export async function pripremi() { try { SP = await (await fetch('/w/zvuci/_spisak.json')).json() } catch { SP = {} } await Promise.all(Object.entries(SP).filter(([n]) => !/^(muz|okolina)_/.test(n)).flatMap(([n, L]) => L.map(f => stalni('/w/zvuci/' + f)))) }
const zad = {}; export async function sitno(ime, o = {}) { const L = SP[ime]; if (!L) return; let i = Math.floor(Math.random() * L.length); if (L.length > 1 && i == zad[ime]) i = (i + 1) % L.length; zad[ime] = i; const b = await stalni('/w/zvuci/' + L[i]); return b && pusti(b, {brz: .96 + Math.random() * .08, ...o}) }
// ---- okolina i muzika: polako se pretapaju
const TRAJ = {}; export async function traje(kljuc, ime, jac = 1, pretop = 1.6) {
 const s = TRAJ[kljuc]; if (!s && !ime) return; if (s && s.ime == ime) { if (s.j != jac) { s.j = jac; s.z?.jac(jac) } return } const x = TRAJ[kljuc] = {ime, j: jac}; s?.z?.stani(pretop); if (!ime || !SP[ime]) return; const b = await stalni('/w/zvuci/' + SP[ime][0]); if (TRAJ[kljuc] !== x || !b) return; x.z = pusti(b, {vrsta: kljuc == 'muzika' ? 'muzika' : 'okolina', jac: x.j, krug: true, ulaz: pretop, od: Math.random() * b.duration * .6});
}
