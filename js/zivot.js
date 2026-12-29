// Ukucani izmedju scena: hodaju, sjedaju, liježu i nesto rade. Sve je „traka“ (ko gdje sjedi, sta radi, kud gleda), koja se pravi dok igra tece.
import {F, K, M, zaboraviKosu} from './motor.js';
import {Hodac, ugao} from './hod.js';
import * as MP from './mapa.js';
const {V, S, MJ, clamp, PI} = K, RAD = PI / 180, OO = 1e8;
export const traka = () => ({baza: [], radnje: [], govor: [], pogled: [], osjecaj: [], place: [], jecaji: [], dah: [], vidljiv: [[-1e9, 1e9]], spava: [], zmuri: [], uplakana: 0});
export const mjesto = n => M.mjesta[n] || (() => { throw new Error('nepoznato mjesto ' + n) })();
export function sjediste(n) {
 const m = mjesto(n), ry = m.ry * RAD, sj = {x: m.x, z: m.z, y: m.y ?? (n.startsWith('klup') ? -.02 : n == 'stepenik' ? -.09 : M.nivo[m.soba] || 0), h: m.h, ry, pr: m.prilaz, naslon: m.naslon || 0, mj: n}; if (typeof m.sa == 'number') { const a = m.sa * RAD; sj.ax = m.x + Math.sin(a) * m.prilaz; sj.az = m.z + Math.cos(a) * m.prilaz } return sj;
}
export const ispred = n => { const m = mjesto(n); if (m.tip == 'lezi') return ispred(m.sa); if (m.tip == 'sjedi') { const s = sjediste(n); return [s.ax ?? s.x + Math.sin(s.ry) * s.pr, s.az ?? s.z + Math.cos(s.ry) * s.pr, s.ry] } return [m.x, m.z, m.ry * RAD] };
// kljucevi koji u planu znace vrijeme: kad se radnja ponavlja u krug, samo se oni pomjere
const VR = new Set(['t0', 't1', 'uz', 'daj', 'uzme', 'pusti']);
const pomjeri = (o, d) => { const n = {...o}; for (const k of VR) if (typeof n[k] == 'number') n[k] += d; if (n._glava != null) n._glava = 0; return n };
export class Zivi {
 constructor(ime, odj = '') { Object.assign(this, {ime, odj, tr: traka(), h: new Hodac(() => F.LIK[ime], 0, 0), stanje: 'nema', mj: null, soba: null, red: [], petlja: null, od: 0, brz: 1.05}); this.tr.baza = [this.h.seg]; if (odj) this.tr.odj = odj; if (/dje/.test(ime)) this.h.hod = 'dijete' }
 get x() { return /sjedi|lezi/.test(this.stanje) && this.sj ? this.sj.x : this.h.x } get z() { return /sjedi|lezi/.test(this.stanje) && this.sj ? this.sj.z : this.h.z } get tu() { return this.stanje != 'nema' }
 get miran() { return !this.red.length && !this.h.cilj && this.stanje != 'nema' }
 obuci(odj) { if (this.odj == odj) return; this.odj = odj; if (odj) this.tr.odj = odj; else delete this.tr.odj; this.novo = 1 }
 nestani() { this.stanje = 'nema'; this.red = []; this.petlja = null; this.h.cilj = null; this.mj = null; this.soba = null; this.cisti() }
 cisti() { for (const k of ['radnje', 'govor', 'pogled', 'osjecaj', 'place', 'jecaji', 'dah', 'spava', 'zmuri']) this.tr[k] = []; this.petlja = null }
 /** Odmah na mjesto, bez hodanja (kad ga niko ne vidi). */
 stavi(n, t) {
  this.red = []; this.h.cilj = null; this.cisti(); this.mj = n; const m = mjesto(n), [x, z, ry] = ispred(n); this.h.postavi(x, z, ry); this.soba = m.soba; const s = this.h.seg; s.t0 = -OO;
  if (m.tip == 'stoji') { this.stanje = 'stoji'; this.sj = null; this.tr.baza = [s] } else if (m.tip == 'sjedi') { this.stanje = 'sjedi'; this.sj = sjediste(n); this.tr.baza = [this.segSjedi(-OO)] }
  else if (m.tip == 'lezi') { this.stanje = 'lezi'; this.sj = sjediste(m.sa); this.tr.baza = [this.segLezi(n, -OO)] } else { this.stanje = 'sjedi'; this.sj = {x: m.x, z: m.z}; this.tr.baza = [{tip: 'pod', t0: -OO, t1: OO, x: m.x, z: m.z, ry: m.ry * RAD}] } this.novo = 1;
 }
 staniNa(x, z, ry, soba) { this.red = []; this.cisti(); this.h.postavi(x, z, ry); this.h.seg.t0 = -OO; this.tr.baza = [this.h.seg]; this.stanje = 'stoji'; this.sj = null; this.mj = null; this.soba = soba || MP.soba(x, z); this.novo = 1 }
 segSjedi(t) { return {tip: 'sjedi', t0: t, t1: OO, sj: this.sj, stil: /stolic/.test(this.sj.mj) || this.ime == 'djevojcica' ? 'uspravno' : 'obicno', nasl: null, trese: null} }
 segLezi(n, t) { const m = mjesto(n); return {tip: 'lezi', t0: t, t1: OO, x: m.x, z: m.z, ry: m.ry * RAD, h: m.h} }
 /** Ode na mjesto i sjedne ili legne. kraj: sta poslije. */
 idiNa(n, t, ljudi = [], kraj = null) {
  if (this.stanje == 'nema') { this.stavi(n, t); kraj?.(); return } if (this.mj == n && this.miran) { kraj?.(); return }
  const m = mjesto(n), leg = m.tip == 'lezi' ? m.sa : n;
  if (m.tip == 'lezi' && this.stanje == 'sjedi' && this.sj?.mj == leg && !this.red.length) { /* vec sjedi na tom krevetu: samo legne (310) */ this.cisti(); this.mj = n; this.red.push(q => { this.dio(this.segLezi(n, q)); this.stanje = 'lezi'; this.zvuk?.('sustanje', .4); return q + 2.1 }); if (kraj) this.red.push(q => { kraj(); return q }); this.dalje = t; return }
  this.red = []; this.ustani(t); this.mj = n; const [x, z, ry] = ispred(leg);
  this.red.push(q => { this.stanje = 'hoda'; this.h.idi(x, z, ry, this.brz, ljudi, () => { this.stanje = 'stoji'; this.dalje = this.t + .05 }); return OO });
  if (m.tip == 'sjedi' || m.tip == 'lezi') { this.red.push(q => { this.sj = sjediste(leg); this.dio({tip: 'sjeda', t0: q, t1: q + 1.9, sj: this.sj, stil: 'obicno'}); this.stanje = 'sjedi'; this.zvuk?.('sjeda', 1.0); return q + 1.9 }); this.red.push(q => { this.dio(this.segSjedi(q)); return q + (m.tip == 'lezi' ? .5 : .05) }) }
  if (m.tip == 'lezi') this.red.push(q => { this.dio(this.segLezi(n, q)); this.stanje = 'lezi'; this.zvuk?.('sustanje', .4); return q + 2.1 });
  if (kraj) this.red.push(q => { kraj(); return q }); this.dalje = Math.max(this.dalje || 0, t);
 }
 /** Dodje na tacku (x, z) i okrene se na ry; ako sjedi, prvo ustane. */
 idiDo(x, z, ry, t, ljudi = [], kraj = null) { this.red = []; this.ustani(t); this.mj = null; this.red.push(q => { this.stanje = 'hoda'; this.h.idi(x, z, ry, this.brz, ljudi, () => { this.stanje = 'stoji'; this.dalje = this.t + .05 }); return OO }); if (kraj) this.red.push(q => { kraj(); return q }); this.dalje = Math.max(this.dalje || 0, t) }
 ustani(t) {
  this.cisti(); if (this.stanje == 'lezi') { this.red.push(q => { if (this.stanje != 'lezi') return q; /* trazeno je dvaput */ if (!this.sj) return this.saPoda(q); this.dio({...this.segSjedi(q), t1: q + 2.1}); this.stanje = 'sjedi'; return q + 2.1 }) }
  if (/lezi|sjedi/.test(this.stanje) && this.sj?.mj) this.red.push(q => { const s = this.sj; if (!s) return q; /* vec je ustala, a trazeno je dvaput */ this.dio({tip: 'ustaje', t0: q, t1: q + 1.55, sj: s, stil: 'obicno'}); this.zvuk?.('sustanje_tiho', .3); this.h.postavi(s.ax ?? s.x + Math.sin(s.ry) * s.pr, s.az ?? s.z + Math.cos(s.ry) * s.pr, s.ry); return q + 1.55 }, q => { if (this.sj) this.uspravno(q); return q });
  else if (this.stanje == 'sjedi') this.red.push(q => this.saPoda(q)); this.dalje = t;
 }
 /** Ustane tu gdje sjedi ili lezi. Ako je vec ustala (trazeno dvaput), ne radi nista: inace bi joj mjesto postalo neispravan broj. */
 saPoda(q) { if (!/sjedi|lezi/.test(this.stanje)) return q; const g = this.tr.baza[this.tr.baza.length - 1] || {}, u = Number.isFinite; this.h.postavi(u(g.x) ? g.x : this.sj?.x ?? this.h.x, u(g.z) ? g.z : this.sj?.z ?? this.h.z, u(g.ry) ? g.ry : this.h.ry); this.uspravno(q); return q + 1.4 }
 /** Sjedne na pod tu gdje stoji. odmah: bez pokreta, kad se vrati iz scene. */
 naPod(t, odmah) { const g = {tip: 'pod', t0: odmah ? -OO : t, t1: OO, x: this.h.x, z: this.h.z, ry: this.h.ry}; this.red = []; this.h.cilj = null; this.cisti(); this.mj = null; this.stanje = 'sjedi'; this.sj = {x: g.x, z: g.z}; if (odmah) { this.tr.baza = [g]; this.novo = 1 } else { this.dio(g); this.zvuk?.('sjeda', .5) } }
 /** Okrene se pa sjedne na pod. */
 okrenutaNaPod(t, ry, ljudi) { this.red = []; this.red.push(q => { this.stanje = 'hoda'; this.h.idi(this.h.x, this.h.z, ry, this.brz, ljudi, () => { this.stanje = 'stoji'; this.dalje = this.t + .05 }); return OO }, q => { this.naPod(q); return q + 1.4 }); this.dalje = t }
 uspravno(t) { this.stanje = 'stoji'; this.sj = null; this.h.seg = {...this.h.seg, t0: t}; this.dio(this.h.seg) }
 dio(g) { const B = this.tr.baza; if (B.length) B[B.length - 1] = Object.assign(B[B.length - 1], {t1: g.t0}); B.push(g); if (B.length > 5) B.splice(0, B.length - 5) }
 /** Radi u krug ono sto je u napravljenoj sceni (samo njegova traka). */
 radi(P, t) { const L = P.scene[0].likovi[this.ime]; if (!L) return; this.petlja = {L, T: P.traje, od: t - P.scene[0].t0, k: -1}; this.tr.spava = []; this.dopuni(t) }
 dopuni(t) {
  const p = this.petlja; if (!p) return; const k = Math.floor((t - p.od) / p.T); if (k == p.k && (t - p.od) % p.T < p.T - 3) return; if (p.dodato == k + 1) return; if (p.k < 0) p.dodato = k - 1; p.k = k;
  for (let i = Math.max(p.dodato + 1, k); i <= k + 1; i++) { const d = p.od + i * p.T, zr = p.L; for (const a of zr.radnje) if (a.t0 < p.T) this.tr.radnje.push(pomjeri(a, d)); for (const q of ['pogled', 'osjecaj', 'dah']) for (const a of zr[q] || []) this.tr[q].push([a[0] + d, ...a.slice(1)]); for (const q of ['spava', 'zmuri']) for (const a of zr[q] || []) this.tr[q].push([a[0] + d, Math.min(a[1], p.T) + d]); p.dodato = i }
  this.tr.radnje = this.tr.radnje.filter(a => a.t1 > t - 2); for (const q of ['pogled', 'osjecaj', 'dah']) if (this.tr[q].length > 60) this.tr[q].splice(0, 30);
 }
 gledaj(c, t) { const g = this.tr.pogled, z = g[g.length - 1]; if (JSON.stringify(z?.[1] || null) == JSON.stringify(c)) return; g.push([t, c]); if (g.length > 8) g.splice(0, 4) }
 korak(dt, t, vidi, ljudi, vrata) {
  this.t = t; if (this.stanje == 'nema') return; while (this.red.length && t >= (this.dalje || 0)) { const f = this.red.shift(); this.dalje = f(t); } if (!this.red.length && this.petlja) this.dopuni(t);
  if (this.stanje == 'stoji' || this.stanje == 'hoda') { if (vidi || !this.h.cilj) { if (vidi) this.h.korak(dt, t, {}, ljudi, vrata) } else this.skriveno(dt, t); this.soba = MP.soba(this.h.x, this.h.z, this.soba) } else if (this.sj) this.soba = MP.soba(this.sj.x, this.sj.z, this.soba);
 }
 skriveno(dt, t) { const h = this.h, c = h.cilj; h.t = t; let d = c.v * dt; while (d > 0 && c.i < c.put.length) { const [gx, gz] = c.put[c.i], e = Math.hypot(gx - h.x, gz - h.z); if (e <= d) { h.x = gx; h.z = gz; d -= e; c.i++ } else { h.x += (gx - h.x) / e * d; h.z += (gz - h.z) / e * d; h.ry = h.zelja_ry = Math.atan2(gx - h.x, gz - h.z); d = 0 } } if (c.i >= c.put.length) { h.postavi(c.x, c.z, c.ry ?? h.ry); c.kraj?.() } }
}
// ---- vrata: otvore se sama kad im neko pridje, i zatvore za njim
export const VR_ = {}; for (const n in M.vrata) VR_[n] = {k: 0, u: 0, otv: false, zakljucana: false, zv: null};
export const sredinaVrata = n => { const v = M.vrata[n], s = (v.a + v.b) / 2, d = v.na + v.deb / 2; return v.osa == 'z' ? [s, d] : [d, s] };
export function vrata(dt, hodaci, zvuk) {
 const O = {}; for (const n in VR_) { const q = VR_[n], [x, z] = sredinaVrata(n); let treba = false; if (!q.zakljucana) for (const h of hodaci) { const dx = x - h.x, dz = z - h.z, d = Math.hypot(dx, dz); if (d > 1.4) continue; const br = Math.hypot(h.vx, h.vz), ka = br > .15 ? (dx * h.vx + dz * h.vz) / d / br : 0; if (d < .55 || d < 1.25 && ka > .45 || q.otv && d < 1.15) treba = true }
  if (treba != q.otv) { q.otv = treba; zvuk?.(treba ? 'vrata_otvori' : 'vrata_zatvori', x, z) } q.u = clamp(q.u + (q.otv ? dt / .50 : -dt / .80)); q.k = q.u * q.u * (3 - 2 * q.u); O[n] = q.k } return O;
}
export const zatvorene = () => Object.keys(VR_).filter(n => VR_[n].k < .5).map(n => MP.ZATVORENA[n]);
