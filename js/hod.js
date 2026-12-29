// Hod uzivo: igrac (ili igra) kaze kuda i koliko brzo, a tijelo iz istih snimaka slozi korak. Stopalo koje je na podu ne klizi.
import {K} from './motor.js';
import * as P from '/w/pogon/pokreti.js';
import {taban, tlo, stoj, podG, ispravi, ugaoMix} from '/w/pogon/poza.js';
import * as MP from './mapa.js';
const {V, S, mix, clamp, PI} = K, NOGA0 = .7552, OSA = V(0, 1, 0);
export const ugao = (a, b) => ugaoMix(0, b - a, 1);
const FAZA = {}, faza = (ime, l) => FAZA[ime] ??= (() => { let b = -9, k = 0; const D = P.trajanje(ime) - 1 / P.FPS; for (let i = 0; i < 90; i++) { const a = P.snimak(ime, i / 90 * D), z = taban(a, l, 'l')[0].z - taban(a, l, 'r')[0].z; if (z > b) { b = z; k = i / 90 } } return k })();
const HODOVI = {obican: ['hod_spor', 'hod', 'hod_brz', 'trci'], tuzan: ['hod_tuzan', 'hod', 'hod_brz', 'trci'], slomljen: ['hod_slomljen', 'hod', 'hod_brz', 'trci'], dijete: ['hod', 'hod_brz', 'trci']};
export class Hodac {
 constructor(l, x, z, ry = 0) {
  Object.assign(this, {l: () => typeof l == 'function' ? l() : l, x, z, ry, vx: 0, vz: 0, v: 0, om: 0, f: 0, w: 0, hod: 'obican', stil: 'obicno', A: 'hod', B: null, k: 0, cilj: null, zelja_ry: ry, dn: {l: V(), r: V()}, st: {l: {}, r: {}}, t: 0, nakorak: null});
  this.seg = {tip: 'hod_zivo', t0: -1e7, t1: 1e9, fn: (g, t) => this.poza(t), vodi: () => this.zelja_ry};
 }
 postavi(x, z, ry) { Object.assign(this, {x, z, ry, zelja_ry: ry, vx: 0, vz: 0, v: 0, om: 0, w: 0, cilj: null}); for (const s of ['l', 'r']) { this.dn[s].set(0, 0, 0); this.st[s] = {} } }
 /** Sam ide putem do (x, z) i na kraju se okrene na ry. */
 idi(x, z, ry = null, v = 1.15, ljudi = [], kraj = null) { this.cilj = {put: MP.put([this.x, this.z], [x, z], ljudi), i: 1, x, z, ry, v, kraj, t: 0} }
 /** o: {dx, dz, v} zeljeni smjer i brzina, {ry} kuda da se okrene kad stoji; ljudi oko njega; zatvorena vrata */
 korak(dt, t, o = {}, ljudi = [], vrata = []) {
  this.t = t; const l = this.l(); let zx = 0, zz = 0, ry = o.ry ?? null, blizu = 0; const c = this.cilj;
  if (c) {
   c.t += dt; const dk = Math.hypot(c.x - this.x, c.z - this.z); let ost = dk; if (c.i < c.put.length - 1) { ost = Math.hypot(c.put[c.i][0] - this.x, c.put[c.i][1] - this.z); for (let i = c.i; i < c.put.length - 1; i++) ost += Math.hypot(c.put[i + 1][0] - c.put[i][0], c.put[i + 1][1] - c.put[i][1]) }
   while (c.i < c.put.length - 1 && Math.hypot(c.put[c.i][0] - this.x, c.put[c.i][1] - this.z) < .22) c.i++; const [gx, gz] = c.put[c.i], d = Math.hypot(gx - this.x, gz - this.z), v = Math.min(c.v, .12 + 1.9 * ost);
   if (ost < .32 && c.ry != null) { ry = c.ry; blizu = 1 } if (dk > .012) { zx = (gx - this.x) / Math.max(d, 1e-4) * v; zz = (gz - this.z) / Math.max(d, 1e-4) * v }
   if (dk < .035 && (c.ry == null || Math.abs(ugao(this.ry, c.ry)) < .05) || c.t > c.max) { if (dk < .3) { this.x = c.x; this.z = c.z } this.cilj = null; if (c.ry != null) this.zelja_ry = c.ry; c.kraj?.() }
  } else if (o.v > 0) { zx = o.dx * o.v; zz = o.dz * o.v }
  const zv = Math.hypot(zx, zz); if (zv > .02 && !blizu) ry = Math.atan2(zx, zz); if (ry != null) this.zelja_ry = ry;
  // okretanje: brzina okreta raste i pada, nikad trzaj
  const raz = ugao(this.ry, this.zelja_ry), brz = zv > .05 ? 9 : 5, zom = clamp(raz * brz, -(zv > .05 ? 6.5 : 3.0), zv > .05 ? 6.5 : 3.0); this.om += (zom - this.om) * (1 - Math.exp(-dt * 16)); this.ry = ugao(0, this.ry + this.om * dt);
  const ko = zv > .02 && !blizu ? Math.max(.30, Math.cos(clamp(raz, -1.5, 1.5))) : 1, kv = 1 - Math.exp(-dt * (zv > this.v ? 5.5 : c ? 12 : 8)); this.vx += (zx * ko - this.vx) * kv; this.vz += (zz * ko - this.vz) * kv; if (zv < .01 && Math.hypot(this.vx, this.vz) < .02) this.vx = this.vz = 0;
  const x0 = this.x, z0 = this.z; let x = x0 + this.vx * dt, z = z0 + this.vz * dt; if (!c || o.sudar) [x, z] = MP.guraj(x, z, .19, ljudi, vrata); this.x = x; this.z = z;
  const pv = Math.min(Math.hypot(x - x0, z - z0) / Math.max(dt, 1e-3), 3.2); this.v += (pv - this.v) * (1 - Math.exp(-dt * 14)); this.stil = this.v < .05 ? o.stil || 'obicno' : 'obicno';
  // koji snimak hoda i koliko brzo teku koraci
  const m = l.g.scale.x, nog = m * (l.len.gl[0] + l.len.gl[1]) / NOGA0, H = HODOVI[this.hod] || HODOVI.obican, b = H.map(n => P.SNIMCI[n].brzina * nog); let i = 0; while (i < H.length - 2 && this.v > b[i + 1]) i++; this.A = H[i]; this.B = H[i + 1]; this.k = S(clamp((this.v - b[i]) / (b[i + 1] - b[i])), .08, .92);
  const kr = mix(P.SNIMCI[this.A].korak, P.SNIMCI[this.B].korak, this.k) * nog, v0 = b[0], am = clamp(.30 + .70 * this.v / v0, .3, 1), okr = clamp(Math.abs(this.om) / 2.4) * (1 - clamp(this.v / .3)); const wz = Math.max(clamp(this.v / (v0 * .75)), .55 * okr);
  this.w += (wz - this.w) * (1 - Math.exp(-dt * (wz > this.w ? 14 : 7))); if (this.w < .002 && wz == 0) this.w = 0; if (this.w == 0 && this.v < .02) this.f = Math.round(this.f * 2) / 2; this.f += dt * Math.max(this.v / (kr * am), okr * .95);
  // stopala: dok je noga na podu, ostaje gdje je
  const R = this.poza(t, true); for (const s of ['l', 'r']) {
   const T = taban(R.P, l, s).map(q => q.multiplyScalar(m).applyAxisAngle(OSA, R.ry).add(V(R.x, 0, R.z))), q = this.st[s], y = Math.min(T[0].y, T[1].y), p = clamp(.5 + (T[0].y - T[1].y) / (.02 * m)), D = this.dn[s]; let na = false;
   if (q.T && dt > 0) { const a = T[0].clone().sub(q.T[0]).setY(0), e = T[1].clone().sub(q.T[1]).setY(0), kl = a.multiplyScalar(1 - p).addScaledVector(e, p), br = kl.length() / dt; na = y < (.022 + .05 * (1 - this.w)) * m && br < .55 * this.v + .12 + .22 * Math.abs(this.om) && !q.pusti && this.w > 0; if (na) { D.sub(kl); if (D.length() > .17) q.pusti = 1 } }
   if (!na) { D.multiplyScalar(Math.exp(-dt / .085)); if (y > .03 * m || this.w == 0) q.pusti = 0 } if (na && !q.na && (q.zr || 0) > .10) { this.nakorak?.(s, this.v); q.zr = 0 } if (!na) q.zr = (q.zr || 0) + dt; q.na = na; q.T = T;
  }
 }
 poza(t, bez) {
  const l = this.l(), b = stoj(this.stil, l, t), R = {x: this.x, z: this.z, ry: this.ry, y: podG(this.x, this.z), noge: null, kn: 0, w: this.w}; if (this.w > 0) {
   const kl = (ime, f) => { const n = P.trajanje(ime) - 1 / P.FPS, q = o => P.snimak(ime, (((f + faza(ime, l) + o) % 1 + 1) % 1) * n), a = q(0); ispravi(ime, a.q); a.p.y -= tlo(ime, l); if (!bez) { const z = q(-.045); for (const s of ['_l', '_r']) { const u = 'upperarm' + s, d = 'lowerarm' + s, W = a.q[u].clone().multiply(a.q[d]), Z = z.q[u].clone().multiply(z.q[d]); a.q['hand' + s].premultiply(W.invert().multiply(Z)) } } return a };
   const a = this.k < .999 ? kl(this.A, this.f) : kl(this.B, this.f); if (this.k > .001 && this.k < .999) P.pomijesaj(a, kl(this.B, this.f), this.k); R.P = P.pomijesaj(b, a, this.w); R.P.p.y -= .012 * (1 - this.w) * this.w;
  } else R.P = b; if (!bez) R.dn = {l: this.dn.l.clone(), r: this.dn.r.clone()}; return R;
 }
}
