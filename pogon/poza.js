// Cijelo tijelo: stoji, hoda, okrece se, sjeda, sjedi, ustaje, lezi, sjedi na podu. Sve je funkcija vremena.
import {THREE, V, S, MJ, mix, clamp, sum, sum1, hs, PI} from './jezgro.js';
import * as P from './pokreti.js';
import {qe} from './tijelo.js';
const Qt = () => new THREE.Quaternion(), RAD = PI / 180;
export const ugaoMix = (a, b, k) => { let d = (b - a) % (2 * PI); if (d > PI) d -= 2 * PI; if (d < -PI) d += 2 * PI; return a + d * k };
/** Visina poda: kuca i koliba 0, terasa, stepenik, dvoriste. */
const GAZ = .28, RAMPE = []; /** Stepenice u zgradama: [x0, z0, x1, z1, visina na z0, visina na z1]; ista visina na oba kraja znaci odmoriste. */
export const postaviRampe = L => { RAMPE.length = 0; for (const [x0, z0, x1, z1, a, b] of L) RAMPE.push({x0, z0, x1, z1, a, b, n: a == b ? 0 : Math.round((z1 - z0) / GAZ) + 1, lo: Math.min(a, b), R: a == b ? 0 : Math.abs(a - b) / (Math.round((z1 - z0) / GAZ) + 1), gore: a > b ? -1 : 1}) };
const rampa = (x, z) => RAMPE.find(r => x >= r.x0 && x <= r.x1 && z >= r.z0 && z <= r.z1), naRampi = (r, z) => r.n ? r.lo + Math.min(r.n, Math.floor((r.gore < 0 ? r.z1 - z : z - r.z0) / GAZ + 1e-6) + 1) * r.R : r.a;
/** Krak stepenica na kom je ili kom prilazi tacka: u je koliko je gazista presao od dna (0 je prva ivica), n broj stepenika, gore je smjer po z osi (+1, -1). */
export function krak(x, z, d = .36) { for (const r of RAMPE) if (r.n && x > r.x0 - .06 && x < r.x1 + .06 && z > r.z0 - d && z < r.z1 + d) return {r, u: (r.gore < 0 ? r.z1 - z : z - r.z0) / GAZ, n: r.n, R: r.R, lo: r.lo, gore: r.gore, z: u => r.gore < 0 ? r.z1 - u * GAZ : r.z0 + u * GAZ, y: i => r.lo + clamp(i + 1, 0, r.n) * r.R}; return null }
export function pod(x, z) {
 if (x > 120 && z > 40) { const r = RAMPE.length && rampa(x, z); return r ? naRampi(r, z) : 0 }          // unutrasnjost zgrada
 if (x > 120) return z > 10.4 && z < 17.1 ? -.11 : 0;          // grad: kolovoz je nizi od trotoara
 if (x > 82 && z > 12.15) return x > 93.3 && x < 97.1 && z > 14.0 && z < 15.9 ? .35 : -.14;          // kod bake: trava i put iza kapije, pod u vozilu hitne
 if (x > 26) return 0;                    // bolnica, prodavnica, put
 const u = (a, b, c, d) => x > a && x < c && z > b && z < d; if (u(-.25, -.25, 12.85, 5.45) || u(15.5, 8.5, 18.9, 11.7)) return 0;
 if (u(4.8, 5.4, 9.2, 7.19)) return -.02; if (u(6.11, 7.1, 7.61, 7.65)) return -.09; return -.155;
}
const KRUG = [-.24, -.18, -.12, -.06, 0, .06, .12, .18, .24].map(a => [a, .5 + .5 * Math.cos(PI * a / .30)]); /** Ista visina, ali prelaz preko stepenika je gladak. */
const podG = (x, z) => { let s = 0, w = 0; if (x > 120 && z > 40) { const r = rampa(x, z) || RAMPE.find(r => x > r.x0 - .06 && x < r.x1 + .06 && z > r.z0 - .3 && z < r.z1 + .3); if (!r) return 0; const X = clamp(x, r.x0 + .01, r.x1 - .01); for (const [b, v] of KRUG) { s += pod(X, z + b) * v; w += v } return s / w } for (const [a, u] of KRUG) for (const [b, v] of KRUG) { s += pod(x + a, z + b) * u * v; w += u * v } return s / w };

// ---- hod: put sa zaobljenim uglovima, brzina koja raste i pada, faza koraka po predjenom putu
const NOGA0 = .7552;                       // duzina noge za koju su snimci izmjereni; duza noga pravi duzi korak
function pripremiHod(g, l) {
 const T = g.t1 - g.t0; let p = g.put.map(a => V(a[0], 0, a[1])); const gusto = [p[0]]; for (let i = 1; i < p.length; i++) { const n = Math.max(1, Math.round(p[i].distanceTo(p[i - 1]) / .05)); for (let k = 1; k <= n; k++) gusto.push(p[i - 1].clone().lerp(p[i], k / n)) }
 for (let q = 0; q < (g.stil == 'trci' ? 130 : 30); q++) { const c = gusto.map(a => a.clone()); for (let i = 1; i < gusto.length - 1; i++) gusto[i].copy(c[i]).multiplyScalar(.5).addScaledVector(c[i - 1], .25).addScaledVector(c[i + 1], .25) }
 const d = [0]; for (let i = 1; i < gusto.length; i++) d.push(d[i - 1] + gusto[i].distanceTo(gusto[i - 1])); const L = d[d.length - 1];
 const ta = Math.min(.55, T * .3), tb = Math.min(.60, T * .3), v = L / (T - ta / 2 - tb / 2), sn = P.SNIMCI[g.stil], nog = l.g.scale.x * (l.len.gl[0] + l.len.gl[1]) / NOGA0, kr = sn.korak * nog, v0 = sn.brzina * nog;
 const n = Math.ceil(T * 120) + 1, s = new Float32Array(n), f = new Float32Array(n), w = new Float32Array(n); let a = 0, ph = hs(g.t0 * 7) > .5 ? .5 : 0;
 for (let i = 0; i < n; i++) { const t = i / 120, u = v * S(t, 0, ta) * (1 - S(t, T - tb, T)), ampl = clamp(.30 + .70 * u / v0, .3, 1.12); s[i] = a; f[i] = ph; w[i] = clamp(u / (v0 * .75)); a += u / 120; ph += u / 120 / (kr * Math.min(1, ampl)) } const k = L / a; for (let i = 0; i < n; i++) s[i] *= k;
 const tacka = q => { q = clamp(q, 0, L); let i = 1; while (i < d.length - 1 && d[i] < q) i++; return gusto[i - 1].clone().lerp(gusto[i], clamp((q - d[i - 1]) / (d[i] - d[i - 1] + 1e-9))) };
 g._h = {T, L, tacka, uz: (A, t) => { const x = clamp(t, 0, T) * 120, i = Math.min(Math.floor(x), n - 2); return mix(A[i], A[i + 1], x - i) }, s, f, w}; g._h.dn = prikuj(g, l);
}
/** Donja strana pete i prednjeg dijela stopala, u mjerama lika. */
function taban(P, l, s) {
 const q = P.q, h = -l.noga0[s].y; return [V(0, h, -.045), l.b['ball_' + s].position.clone().setY(h)].map(o => o.applyQuaternion(q['foot_' + s]).add(l.b['foot_' + s].position).applyQuaternion(q['calf_' + s]).add(l.b['calf_' + s].position).applyQuaternion(q['thigh_' + s]).add(l.b['thigh_' + s].position).applyQuaternion(q.pelvis).add(P.p));
}
/** Koliko snimak na ovom liku lebdi iznad poda (noge nisu iste duzine kao u snimljenog covjeka). */
function tlo(ime, l) {
 const kl = l.ime + ime; if (TLO[kl] != null) return TLO[kl]; const D = P.trajanje(ime), Y = []; for (let i = 0; i < 60; i++) { const a = P.snimak(ime, (i + .5) / 60 * D); Y.push(Math.min(...['l', 'r'].flatMap(s => taban(a, l, s).map(v => v.y)))) } Y.sort((a, b) => a - b); return TLO[kl] = Y[ime == 'trci' ? 5 : 18];
}
const TLO = {};
/** Stopalo koje je na podu ne smije da klizi: za svaki oslonac nadje se jedno mjesto, a razlika se polako prenosi dok je noga u vazduhu. */
const HZ = 60;
function prikuj(g, l) {
 const n = Math.ceil((g.t1 - g.t0) * HZ) + 1, m = l.g.scale.x, O = {}; const R = Array.from({length: n}, (_, i) => dio(g, Math.min(g.t1, g.t0 + i / HZ), l));
 for (const s of ['l', 'r']) {
  // peta i prednji dio stopala: ko je nizi, taj stoji na podu, i njegova brzina je klizanje
  const T = R.map(r => taban(r.P, l, s).map(o => o.multiplyScalar(m).applyAxisAngle(V(0, 1, 0), r.ry).add(V(r.x, 0, r.z))));
  const y = T.map(q => Math.min(q[0].y, q[1].y)), niz = y.slice().sort((a, b) => a - b)[Math.floor(n * .12)], brz = i => { const a = Math.max(0, i - 1), b = Math.min(n - 1, i + 1), k = T[i][0].y < T[i][1].y ? 0 : 1; return Math.hypot(T[b][k].x - T[a][k].x, T[b][k].z - T[a][k].z) / (b - a) * HZ }, koren = (i, a = Math.max(0, i - 1), b = Math.min(n - 1, i + 1)) => Math.hypot(R[b].x - R[a].x, R[b].z - R[a].z) / (b - a) * HZ, na = y.map((v, i) => v < niz + (.022 + .05 * (1 - R[i].w)) * m && brz(i) < .55 * koren(i) + .12 || i < 2 || i > n - 3), D = T.map(() => V()), I = [];
  for (let i = 0; i < n; i++) if (na[i]) { let j = i; while (j < n - 1 && na[j + 1]) j++; if (j - i >= 5 || !i || j == n - 1) I.push([i, j]); i = j }
  for (const [a, b] of I) {
   for (let i = a + 1; i <= b; i++) { const d = [0, 1].map(k => T[i][k].clone().sub(T[i - 1][k]).setY(0)), w = clamp(.5 + (T[i][0].y - T[i][1].y) / (.02 * m)); D[i].copy(D[i - 1]).addScaledVector(d[0], -(1 - w)).addScaledVector(d[1], -w) }
   const o = (a == 0 ? V() : b == n - 1 ? D[b].clone() : D[Math.round((a + b) / 2)].clone()); for (let i = a; i <= b; i++) { D[i].sub(o); if (D[i].length() > .2) D[i].setLength(.2) }
  }
  for (let k = 0; k < I.length - 1; k++) { const a = I[k][1], b = I[k + 1][0]; for (let i = a + 1; i < b; i++) { D[i] = D[a].clone().lerp(D[b], S(i, a, b)); D[i].y = .05 * m * Math.sin(PI * (i - a) / (b - a)) * (1 - R[i].w) } }          // dok staje, noga se malo digne umjesto da se vuce
  O[s] = D.map((_, i) => { const v = V(); let w = 0; for (let k = -3; k <= 3; k++) { const j = clamp(i + k, 0, n - 1), u = 4 - Math.abs(k); v.addScaledVector(D[j], u); w += u } return v.multiplyScalar(1 / w) });
 } return O;
}
const STOJI = {obicno: ['stoji', 'stoji2', 'stoji3'], tuzno: ['tuzna'], nervozno: ['uznemirena'], prekrstene: ['prekrstene'], prozor: ['prozor']};
const NOGA_X = .105;
/** U nekim snimcima ruke idu do lica ili se ispruze naprijed kao u mjesecara. Sto snimak dize saku vise, to je cijeli snimak blizi mirnoj ruci. Isto za svaki trenutak, pa nema trzaja. */
const MIR = {}; export function smiri(ime, P_, l) {
 const m = P.prosjek('stoji'), W = MIR[l.ime + ime] ??= Object.fromEntries(['l', 'r'].map(s => { const D = P.trajanje(ime), H = []; for (let i = 0; i < 48; i++) { const q = P.snimak(ime, (i + .5) / 48 * D).q; H.push(l.b['hand_' + s].position.clone().applyQuaternion(q['lowerarm_' + s]).add(l.b['lowerarm_' + s].position).applyQuaternion(q['upperarm_' + s]).applyQuaternion(q['clavicle_' + s]).y / (l.len[s][0] + l.len[s][1])) } H.sort((a, b) => a - b); return [s, .72 * S(H[42], -.62, .10)] }));
 for (const s of ['l', 'r']) if (W[s] > 0) for (const n of ['upperarm_', 'lowerarm_', 'hand_']) P_.q[n + s].slerp(m.q[n + s], W[s]); return P_;
}
window.MIR = MIR;
/** Neki snimljeni ljudi se cijelo vrijeme naslanjaju na jednu stranu. Prosjecan nagib trupa u stranu se skine, naprijed ostane dio. */
const NAGIB = {}; function USPRAVI(s, n) { const Q0 = NAGIB[n] ??= (() => { const m = P.prosjek(n), v = V(0, 1, 0).applyQuaternion(m.q.pelvis.clone().multiply(m.q.spine_01).multiply(m.q.spine_02).multiply(m.q.spine_03)), c = V(v.x * .12, Math.sqrt(Math.max(.01, 1 - v.x * v.x * .0144 - Math.pow(clamp(v.z, -.05, .16), 2))), clamp(v.z, -.05, .16)).normalize(); return Qt().setFromUnitVectors(v, c) })(); s.q.pelvis.premultiply(Q0); return s }
/** Glumci na snimku drze ruke malo rasirene. Ruka se spusti uz tijelo, taman koliko su sirok kuk i saka tog lika. */
const UZ = {}; function uzTijelo(ime, P_, l) {
 const A = UZ[l.ime + ime] ??= Object.fromEntries(['l', 'r'].map(s => { const g = s == 'l' ? 1 : -1, D = P.trajanje(ime), L = l.len[s][0] + l.len[s][1], W = MIR[l.ime + ime]?.[s] || 0, m = P.prosjek('stoji'); let x = 0; for (let i = 0; i < 48; i++) { const p = P.snimak(ime, (i + .5) / 48 * D), q = n => p.q[n + s].clone().slerp(m.q[n + s], W); x += g * l.b['hand_' + s].position.clone().applyQuaternion(q('lowerarm_')).add(l.b['lowerarm_' + s].position).applyQuaternion(q('upperarm_')).applyQuaternion(p.q['clavicle_' + s]).x / L / 48 } const rame = Math.abs(l.b['upperarm_' + s].position.x + l.b['clavicle_' + s].position.x), cilj = (Math.max(...[0, .06].map(y => l.dubina('pelvis', 'x', g, y, 0, .03)), Math.abs(l.b['thigh_' + s].position.x) + l.dubina('thigh_' + s, 'x', g, -.08, 0, .03)) + .045 - rame) / L; return [s, clamp(x - cilj, -.10, .34)] }));
 for (const s of ['l', 'r']) P_.q['upperarm_' + s].premultiply(qe(0, 0, (s == 'l' ? -1 : 1) * A[s])); return P_;
}
window.UZ = UZ;
/** Koliko se grudi naginju (naprijed, u stranu), u radijanima. */
export const nagib = q => { const v = V(0, 1, 0); for (const n of ['spine_03', 'spine_02', 'spine_01', 'pelvis']) v.applyQuaternion(q[n]); return [Math.atan2(v.z, v.y), Math.atan2(v.x, v.y)] };
/** Neki ljudi su na snimku hodali stalno nakrivljeni na jednu stranu: taj stalni dio se ispravi, a njihanje ostaje. */
const KRIVO = {}, ispravi = (ime, q) => { const k = KRIVO[ime] ??= (() => { let z = 0; const D = P.trajanje(ime); for (let i = 0; i < 48; i++) z += nagib(P.snimak(ime, (i + .5) / 48 * D).q)[1] / 48; return z })(); if (Math.abs(k) > .03) q.spine_01.premultiply(qe(0, 0, .75 * k)) };
const NAG = .17;                           // oko 10 stepeni: tuzan covjek se pogrbi, ali se ne presavije
function stoj(stil, l, t, jac = 1) { const L = STOJI[stil] || STOJI.obicno, n = L[l.sjeme % L.length], s = P.snimak(n, t + l.sjeme * 2.3, 'krug', {brzina: .8}), m = P.prosjek(n); s.p.x -= m.p.x; s.p.z -= m.p.z; s.p.y -= tlo(n, l); if (stil != 'prekrstene') { smiri(n, s, l); uzTijelo(n, s, l) }
 if (!STOJI.obicno.includes(n)) { const o = stoj('obicno', l, t); USPRAVI(s, n); s.q.spine_01.premultiply(o.q.pelvis.clone().invert().multiply(s.q.pelvis)); for (const k of [...P.NOGE, 'pelvis']) if (s.q[k]) s.q[k].copy(o.q[k]); s.p.copy(o.p);      // drugo drzanje mijenja samo trup i ruke, noge ostaju gdje su
  const [a, b] = nagib(s.q), u = Math.hypot(a, 2 * b), k = jac * (u > NAG ? (NAG + (u - NAG) * .22) / u : 1); if (k < 1) for (const n of [...P.TRUP, ...P.RUKE]) if (s.q[n]) s.q[n].slerp(o.q[n], (1 - k) * (P.TRUP.includes(n) ? 1 : .6)) }
 return s }

/** Jedan dio (segment) u vremenu t -> poza, polozaj, ugao, stopala. */
function dio(g, t, l) {
 const u = clamp((t - g.t0) / (g.t1 - g.t0 || 1)), k = l.g.scale.x, R = {x: g.x, z: g.z, y: g.y, ry: g.ry, noge: null, kn: 0};
 const stopala = (x, z, ry, y, sir = NOGA_X, pr = .02, iz = .10) => Object.fromEntries(['l', 'r'].map(s => { const g_ = s == 'l' ? 1 : -1, a = sir * g_ * k, c = Math.cos(ry), q = Math.sin(ry); return [s, {p: V(x + a * c + pr * q, y + l.noga0.l.y * k, z - a * q + pr * c), ry: ry + g_ * iz}] }));
 if (g.tip == 'stoji') { R.P = stoj(g.stil, l, t, .25 + .75 * S(g.t1 - g.t0, 1.2, 4.5));      /* ko zastane samo na tren, ne stigne da se pogrbi */ R.y = podG(g.x, g.z); return R }
 if (g.tip == 'okret') {                  // okret u mjestu, ili korak-dva u stranu ili unazad (x1, z1)
  const q = MJ(t, g.t0, g.t1 - .1), dx = (g.x1 ?? g.x) - g.x, dz = (g.z1 ?? g.z) - g.z; R.P = stoj(g.stil, l, t); R.ry = ugaoMix(g.ry0, g.ry1, q); R.x = g.x + dx * q; R.z = g.z + dz * q; R.y = podG(R.x, R.z); const a = stopala(g.x, g.z, g.ry0, R.y), b = stopala(g.x + dx, g.z + dz, g.ry1, R.y), n = Math.max(1, Math.round(Math.abs(ugaoMix(0, g.ry1 - g.ry0, 1)) / 1.5), Math.round(Math.hypot(dx, dz) / .34)); R.noge = {}; R.kn = S(u, 0, .12) * (1 - S(u, .88, 1));
  const prva = ugaoMix(0, g.ry1 - g.ry0, 1) > 0 ? 'l' : 'r'; for (const s of ['l', 'r']) { let w = 0, h = 0; for (let i = 0; i < n; i++) { const c = (i + (s == prva ? .02 : .48)) / n, e = c + .46 / n, x = clamp((u - c) / (e - c)); w += S(x, 0, 1) / n; h += Math.sin(PI * x) } const F = ugaoMix(a[s].ry, b[s].ry, w), c0 = stopala(g.x + dx * w, g.z + dz * w, ugaoMix(g.ry0, g.ry1, w), R.y)[s].p; c0.y += .045 * h * k; R.noge[s] = {p: c0, ry: F} }
  return R;
 }
 if (g.tip == 'hod') {
  if (!g._h) pripremiHod(g, l); const h = g._h, tt = t - g.t0, s = h.uz(h.s, tt), w = h.uz(h.w, tt), f = h.uz(h.f, tt), p = h.tacka(s), pr = h.tacka(s + .22).sub(h.tacka(s - .16)); let ry = pr.length() > .02 ? Math.atan2(pr.x, pr.z) : g.ry0; const q0 = Math.atan2(h.tacka(.3).x - h.tacka(0).x, h.tacka(.3).z - h.tacka(0).z);
  if (g.ry0 != null) ry = ugaoMix(ry + ugaoMix(0, g.ry0 - q0, 1) * (1 - S(tt, 0, .7)), ry, 0); if (g.ry1 != null) ry = ugaoMix(ry, g.ry1, S(s, h.L - Math.min(.7, h.L * .5), h.L));
  const n = P.trajanje(g.stil) - 1 / P.FPS, a = P.snimak(g.stil, (f % 1) * n), b = stoj('obicno', l, t); ispravi(g.stil, a.q); a.p.y -= tlo(g.stil, l); { const z = P.snimak(g.stil, ((f - .045 + 1) % 1) * n); for (const s of ['_l', '_r']) { const u = 'upperarm' + s, d = 'lowerarm' + s, W = a.q[u].clone().multiply(a.q[d]), Z = z.q[u].clone().multiply(z.q[d]); a.q['hand' + s].premultiply(W.invert().multiply(Z)) } } R.P = P.pomijesaj(b, a, w); R.P.p.y -= .012 * (1 - w) * w; R.x = p.x; R.z = p.z; R.y = podG(p.x, p.z); R.ry = ry; R.w = w; if (h.dn) { const e = clamp(tt * HZ, 0, h.dn.l.length - 1.001), i = Math.floor(e); R.dn = {l: h.dn.l[i].clone().lerp(h.dn.l[i + 1], e - i), r: h.dn.r[i].clone().lerp(h.dn.r[i + 1], e - i)} } return R;
 }
 if (g.tip == 'hod_zivo') return g.fn(g, t, l, {stoj, podG, tlo, taban, ispravi, ugaoMix});          // samo u igri: igrac vodi lika (igra/hod.js)
 // sjedi: stopala ostaju na podu gdje je lik stao, kukovi idu do sjedista
 const sj = g.sj, sx = sj && Math.sin(sj.ry), sz = sj && Math.cos(sj.ry);
 const sax = sj && (sj.ax ?? sj.x + sx * sj.pr), saz = sj && (sj.az ?? sj.z + sz * sj.pr);      // gdje stoji prije sjedanja (sa strane kod stolice uz sto)
 const noge = (q = 1) => { const N = nogeSj(); if (sj.ax == null || q >= 1) return N; const A = stopala(sax, saz, sj.ry, podG(sax, saz)); for (const s of ['l', 'r']) { const z = clamp((q - (s == 'l' ? .05 : .30)) / .32), w = S(z, 0, 1); N[s].p = A[s].p.clone().lerp(N[s].p, w); N[s].p.y += .05 * Math.sin(PI * z) * k; N[s].ry = ugaoMix(A[s].ry, N[s].ry, w) } return N };
 const nogeSj = () => { const y = sj.auto ? sj.y : pod(sj.x + sx * sj.pr, sj.z + sz * sj.pr), but = l.len.gl[0] * k, pot = l.len.gl[1] * k, hy = sj.y + sj.h + .085 * k, doPoda = hy - y - l.noga0.l.y * k, visi = doPoda > pot + .05; const d = visi ? but * .96 + .05 : Math.min(sj.pr + .02, but + .10), N = stopala(sj.x + sx * d, sj.z + sz * d, sj.ry, visi ? hy - pot * .98 - l.noga0.l.y * k : y, sj.sir || .10, 0, .14); if (g.trese) { const q = .20 * (.5 + .5 * Math.sin(t * 19)) * S(t, g.t0, g.t0 + .4) * (1 - S(t, g.t1 - .4, g.t1)); N.r.p.y += .15 * Math.sin(q) * k; N.r.nag = q } if (visi) for (const s of ['l', 'r']) N[s].p.addScaledVector(V(sx, 0, sz), .03 * sum1(t * .7, s == 'l' ? 3 : 8) + (s == 'l' ? .03 : 0)); return N };
 const sjediPoza = () => { const n = {obicno: 'sjedi_opusteno', tuzno: 'sjedi_tuzno', uspravno: 'sjedi'}[g.stil] || 'sjedi_opusteno', a = P.snimak(n, t + l.sjeme * 1.7, 'krug', {brzina: .8}), m = P.prosjek(n); a.p.set((a.p.x - m.p.x) * .4, a.p.y, (a.p.z - m.p.z) * .4); if (n == 'sjedi_opusteno') P.pomijesaj(a, P.snimak('sjedi', t * .6, 'krug'), .55, P.TRUP); return a };
 if (g.tip == 'sjedi') { R.P = sjediPoza(); R.P.p.y = (sj.h + .085 * k) / k; R.x = sj.x; R.z = sj.z; R.y = sj.y; R.ry = sj.ry; R.noge = noge(); R.kn = 1; if (sj.naslon) R.nagib = -.05; if (sj.auto) { const mus = /tata|komsija|doktor$/.test(l.ime); R.nagib = (mus ? -.17 : -.12) - nagib(R.P.q)[0]; if (mus) R.P.p.y -= .045 } if (g.nasl) { R.nagib = (g.nasl > 1 ? -.52 : -.24) - nagib(R.P.q)[0]; R.zv = 1; R.nz = g.nasl > 1 ? -.06 : .16; const p = g.nasl > 1 ? .15 : .03; R.x += sx * p; R.z += sz * p } return R }          // nasl: 1 naslonila glavu, 2 zavaljena
 if (g.tip == 'sjeda' || g.tip == 'ustaje') {
  const D = P.trajanje('sjeda'), x = g.tip == 'sjeda' ? u : 1 - u, e = x * D, a = P.snimak('sjeda', e), a0 = P.snimak('sjeda', 0), a1 = P.snimak('sjeda', D), w = clamp((a.p.z - a0.p.z) / (a1.p.z - a0.p.z)), wy = clamp((a.p.y - a0.p.y) / (a1.p.y - a0.p.y)), sP = sjediPoza(), hy = (sj.h + .085 * k) / k, st = stoj('obicno', l, t);
  P.pomijesaj(a, st, 1 - S(x, 0, .22)); a.p.set(0, mix(mix(a0.p.y, st.p.y, .5), hy, wy) , 0); P.pomijesaj(a, sP, S(x, .72, 1)); a.p.set(0, mix(st.p.y, hy, S(wy, 0, 1)), 0);
  R.P = a; R.x = mix(sax, sj.x, w); R.z = mix(saz, sj.z, w); R.y = mix(podG(sax, saz), sj.y, S(x, 0, 1)); R.ry = sj.ry; R.noge = noge(x); R.kn = S(x, .05, .4); return R;
 }
 if (g.tip == 'lezi') { const a = P.snimak('lezi', t, 'krug', {brzina: .5}), m = P.prosjek('lezi'); a.p.set((a.p.x - m.p.x) * .3, (g.h + .10 * k) / k, (a.p.z - m.p.z) * .3); a.p.x *= -1; a.p.z *= -1; a.q.pelvis.premultiply(new THREE.Quaternion(0, 1, 0, 0)); R.P = a; R.y = 0; R.ry = g.ry; R.lezi = 1; R.h = g.h; return R }          // naprijed = prema nogama kreveta, pa se tijelo cisto uspravlja
 if (g.tip == 'pod') { const a = P.snimak('pod', t + l.sjeme, 'krug', {brzina: .7}), m = P.prosjek('pod'); a.p.x = (a.p.x - m.p.x) * .4; a.p.z = (a.p.z - m.p.z) * .4; R.P = a; R.y = g.y ?? pod(g.x, g.z); if (g.nasl) { R.nagib = -.12; R.nz = .42 } return R }
 if (g.tip == 'cuci') { const a = P.snimak('cucne', g.gore ? 2.2 * (1 - S(t, g.t0, g.t1)) : Math.min(t - g.t0, 2.2)), m = P.snimak('cucne', 0); a.p.x -= m.p.x; a.p.z -= m.p.z; a.p.y -= Math.min(...['l', 'r'].flatMap(s => taban(m, l, s).map(v => v.y))); { const [n, b] = nagib(a.q), v = Math.max(0, n - .10); a.q.spine_01.premultiply(qe(-v * .5, 0, b * .5)); a.q.spine_02.premultiply(qe(-v * .5, 0, b * .5)); const o = stoj('obicno', l, t); for (const n of P.RUKE) if (a.q[n]) a.q[n].slerp(o.q[n], .85) } R.P = a; R.y = podG(g.x, g.z); return R }
 throw new Error('nepoznat dio ' + g.tip);
}
const PRE = {stoji: .5, okret: .22, hod: .28, sjeda: .2, sjedi: .3, ustaje: .22, lezi: 2.1, pod: 1.5, cuci: .5, izcuci: .5};
function spoji(a, b, k) {                    // a -> b
 if (k >= 1) return b; const o = {...b, x: mix(a.x, b.x, k), y: mix(a.y, b.y, k), z: mix(a.z, b.z, k), ry: ugaoMix(a.ry, b.ry, k), P: P.pomijesaj(a.P, b.P, k), nagib: mix(a.nagib || 0, b.nagib || 0, k), vis: mix(a.vis || 0, b.vis || 0, k), nz: mix(a.nz || 0, b.nz || 0, k), zv: mix(a.zv || 0, b.zv || 0, k)};
 if (a.dn || b.dn) o.dn = Object.fromEntries(['l', 'r'].map(s => [s, (a.dn ? a.dn[s].clone().multiplyScalar(1 - k) : V()).addScaledVector(b.dn ? b.dn[s] : V(), k)]));
 if (a.noge && b.noge) { o.noge = {}; for (const s of ['l', 'r']) o.noge[s] = {p: a.noge[s].p.clone().lerp(b.noge[s].p, k), ry: ugaoMix(a.noge[s].ry, b.noge[s].ry, k)}; o.kn = mix(a.kn, b.kn, k) } else if (a.noge) { o.noge = a.noge; o.kn = a.kn * (1 - k) } else if (b.noge) { o.noge = b.noge; o.kn = b.kn * k } return o;
}
/** Ustajanje iz kreveta (k: 0 lezi, 1 sjedi na ivici): prvo se trup podigne, pa se okrene na ivicu, pa se noge spuste. Unazad: lijeganje. */
function krevet(L, D, k, l) {
 const kg = S(k, 0, .62), kr = S(k, .26, .88), o = {...D, x: mix(L.x, D.x, kr), y: mix(L.y, D.y, kr), z: mix(L.z, D.z, kr), ry: ugaoMix(L.ry, D.ry, kr), nagib: (D.nagib || 0) * kg}; const P0 = L.P; P0.p.lerp(D.P.p, kg);
 const kd = {thigh_l: S(k, .05, .70), thigh_r: S(k, .05, .70), calf_l: S(k, .52, 1), calf_r: S(k, .52, 1), foot_l: S(k, .4, 1), foot_r: S(k, .4, 1), head: S(k, 0, .34), neck_01: S(k, 0, .34), spine_03: S(k, 0, .45), spine_02: S(k, 0, .5)}; for (const n in P0.q) if (D.P.q[n]) P0.q[n].slerp(D.P.q[n], kd[n] ?? kg);
 o.P = P0; o.kn = D.kn * S(k, 0, .14); o.noge = {}; const m = l.g.scale.x, dug = (l.len.gl[0] + l.len.gl[1]) * m * .97, desno = ugaoMix(0, D.ry - L.ry, 1) < 0;
 for (const s of ['l', 'r']) { // stopala prvo klize po dusku, pa preko ivice, pa na pod
  const q = clamp(k + ((s == 'r') == desno ? .05 : -.03) * Math.sin(PI * k)), c = D.noge[s], u = ugaoMix(L.ry, D.ry, S(q, .24, .78)), g = s == 'l' ? 1 : -1, r = mix(dug, Math.hypot(c.p.x - D.x, c.p.z - D.z), S(q, .52, 1)), si = Math.sin(u), co = Math.cos(u), dol = S(q, .60, 1), p = V(o.x + si * r + co * .10 * g * m, mix(L.h + .11 * m, c.p.y, dol), o.z + co * r - si * .10 * g * m).lerp(c.p, S(q, .78, 1));
  o.noge[s] = {p, ry: ugaoMix(u, c.ry, S(q, .6, 1)), gore: 1 - S(q, .5, .92), nag: -1.15 * (1 - S(q, .55, .95))}
 } return o;
}
/** Gdje je stopalo ove poze u prostoru, i kuda gleda. */
function stopaloU(R, l, s) {
 const q = R.P.q, k = l.g.scale.x, f = l.b['foot_' + s].position.clone().applyQuaternion(q['calf_' + s]).add(l.b['calf_' + s].position).applyQuaternion(q['thigh_' + s]).add(l.b['thigh_' + s].position).applyQuaternion(q.pelvis).add(R.P.p).multiplyScalar(k).applyAxisAngle(V(0, 1, 0), R.ry).add(V(R.x, R.y, R.z)); return f;
}
/** Ustajanje sa poda (v: 0 sjedi, 1 stoji): nagne se naprijed, privuce noge jednu po jednu, cucne na njih, pa se uspravi. Unazad: sjedanje na pod. */
function saPoda(D, U, v, l, t) {
 const C = dio({tip: 'cuci', t0: t - 2.2 * (1 - S(v, .40, .97)), t1: 1e9, x: U.x, z: U.z, ry: U.ry}, t, l), k = l.g.scale.x, y = l.noga0.l.y * k, A = {}, B = {}; for (const s of ['l', 'r']) { A[s] = stopaloU(D, l, s); B[s] = stopaloU(C, l, s).lerp(stopaloU(U, l, s), S(v, .55, .95)) }
 const n0 = nagib(D.P.q)[0], o = spoji(spoji(D, C, S(v, .06, .50)), U, S(v, .72, 1)); o.nagib = (o.nagib || 0) + clamp(.62 - n0, 0, .34) * Math.sin(PI * S(v, 0, .70)); o.noge = {}; o.dn = null; o.kn = S(v, 0, .06) * (1 - S(v, .90, 1));
 for (const s of ['l', 'r']) { const z = clamp((v - (s == 'l' ? .05 : .27)) / .24), w = S(z, 0, 1), p = A[s].clone().lerp(B[s], w); p.y = mix(mix(A[s].y, U.y + y, S(z, .3, 1)), U.y + y, w) + .055 * k * Math.sin(PI * z); o.noge[s] = {p, ry: U.ry + (s == 'l' ? .12 : -.12)} } return o;
}
/** Kuda ce tijelo biti okrenuto malo kasnije: covjek prvo okrene glavu, pa ramena, pa kukove. */
export function vodi(l, baza, t, ry) {
 let z = 0; for (let k = 0; k < 7; k++) z += kuda(l, baza, t + .12 + .06 * k, ry); return z / 7;
}
function kuda(l, baza, T, ry) {
 let i = 0; while (i < baza.length - 1 && T >= baza[i + 1].t0) i++; const g = baza[i]; let r = null; if (g.tip == 'okret') r = ugaoMix(g.ry0, g.ry1, MJ(T, g.t0, g.t1 - .1)); else if (g.tip == 'hod') { if (!g._h) pripremiHod(g, l); const h = g._h, s = h.uz(h.s, T - g.t0), a = h.tacka(s + .30).sub(h.tacka(s - .10)); if (a.length() > .02) r = Math.atan2(a.x, a.z); if (g.ry1 != null && r != null) r = ugaoMix(r, g.ry1, S(s, h.L - Math.min(.7, h.L * .5), h.L)) } else if (g.tip == 'stoji') r = g.ry; else if (g.tip == 'hod_zivo') r = g.vodi?.() ?? null;
 return r == null ? 0 : .8 * Math.sin(ugaoMix(0, r - ry, 1));      // sinus: kod okreta za pola kruga ramena ne preskoce s jedne strane na drugu
}
/** Osnovna poza lika u vremenu t (bez ruku, lica i pogleda). */
export function osnova(l, baza, t) {
 let i = 0; while (i < baza.length - 1 && t >= baza[i + 1].t0) i++; const g = baza[i];
 const poza = (i, dub) => { const g = baza[i], R = dio(g, t, l); R.vis = /stoji|hod|okret/.test(g.tip) ? 1 : 0; if (!i || dub > 3) return R; const pt = baza[i - 1].tip, pre = pt == g.tip && (g.nasl || 0) != (baza[i - 1].nasl || 0) ? 1.7 : PRE[pt == 'lezi' || pt == 'pod' ? pt : pt == 'cuci' ? 'izcuci' : g.tip]; if ((g.tip == 'lezi') != (pt == 'lezi')) { const v = clamp((t - g.t0) / Math.min(PRE.lezi, g.t1 - g.t0)); if (v >= 1) return R; const Q = poza(i - 1, dub + 1); if (g.tip == 'lezi' ? pt == 'sjedi' : g.tip == 'sjedi') return g.tip == 'lezi' ? krevet(R, Q, 1 - v, l) : krevet(Q, R, v, l) }
  if ((g.tip == 'pod') != (pt == 'pod') && /pod|stoji|okret|hod/.test(g.tip) && /pod|stoji|okret|hod/.test(pt)) { const v = clamp((t - g.t0) / (g.pad ? 1.35 : Math.min(2.1, Math.max(1.2, g.t1 - g.t0)))); if (v >= 1) return R; const Q = poza(i - 1, dub + 1); return g.tip == 'pod' ? saPoda(R, Q, 1 - v, l, t) : saPoda(Q, R, v, l, t) }
  const k = S(t, g.t0, g.t0 + pre); return k < 1 ? spoji(poza(i - 1, dub + 1), R, k) : R };
 // koliko je „u stanju" (stoji / sjedi) bez obzira na sitne dijelove: raste i pada polako
 const stanje = re => { if (!re.test(baza[i].tip)) return 0; let a = i, b = i; while (a > 0 && re.test(baza[a - 1].tip)) a--; while (b < baza.length - 1 && re.test(baza[b + 1].tip)) b++; return (a ? S(t, baza[a].t0, baza[a].t0 + .7) : 1) * (b < baza.length - 1 ? 1 - S(t, baza[b].t1 - .45, baza[b].t1) : 1) };
 return {R: poza(i, 0), g, ks: stanje(/^(stoji|okret)$/), ss: stanje(/^(sjedi|pod)$/)};
}
export function postavi(l, R) {
 l.reset(); P.upisi(l, R.P); l.g.position.set(R.x, R.y, R.z); l.g.rotation.set(0, R.ry, 0); l.b.pelvis.position.copy(R.P.p); if (R.nagib) l.b.pelvis.quaternion.premultiply(qe(R.nagib)); l.osvjezi();
}
export function noge(l, R) {
 if (R.dn) { for (const s of ['l', 'r']) if (R.dn[s].lengthSq() > 1e-6) { const f = l.gdje('foot_' + s), h = l.gdje('thigh_' + s), kol = l.gdje('calf_' + s).sub(h.clone().lerp(f, .5)), q = l.b['foot_' + s].getWorldQuaternion(Qt()); kol.addScaledVector(V(Math.sin(R.ry), 0, Math.cos(R.ry)), .06); l.ik(s, f.add(R.dn[s]), kol.normalize(), 'noga'); l.svijetQ('foot_' + s, q) } l.osvjezi() }
 if (!R.noge || R.kn <= 0) return; const NN = ['thigh_', 'calf_', 'foot_'];
 for (const s of ['l', 'r']) { const f = R.noge[s], q0 = NN.map(n => l.b[n + s].quaternion.clone()), c = Math.cos(f.ry), q = Math.sin(f.ry), pol = f.gore ? V(q * (1 - f.gore), .15 + f.gore, c * (1 - f.gore)) : V(q, .15, c); l.ik(s, f.p, pol, 'noga'); l.svijetQ('foot_' + s, Qt().setFromEuler(new THREE.Euler(f.nag || 0, f.ry, 0, 'YXZ'))); if (R.kn < 1) NN.forEach((n, i) => { const e = l.b[n + s].quaternion.clone(); l.b[n + s].quaternion.copy(q0[i]).slerp(e, R.kn) }) } l.osvjezi();
}
/** Za igru: igra/js/hod.js od ovih istih dijelova sklapa hod kojim upravlja igrac. */
export {taban, tlo, stoj, podG, ispravi};
