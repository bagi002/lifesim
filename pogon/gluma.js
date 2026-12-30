// Likovi i gluma: ucita likove i odjecu, pa po planu scene (ko gdje stoji, sta radi, sta osjeca) namjesti svako tijelo, glavu, ruke i lice.
import * as K from './jezgro.js';
import {Lik, qe} from './tijelo.js';
import * as P from './pokreti.js';
import {osnova, postavi, noge, pod, ugaoMix, smiri, vodi} from './poza.js';
import * as A from './radnje.js';
import * as X from './rekviziti.js';
import * as SV from './svijet.js';
import {izvan} from './cvrsto.js';
import {Pokrivac} from './pokrivac.js';
import * as HI from './hitna.js';
const {THREE, V, S, MJ, mix, vm, clamp, sum, sum1, hs, PI, scene, cam} = K, Qt = () => new THREE.Quaternion();
const IGRA = true, plan = window.plan = await K.json(SV.OSNOVA);

// ---- likovi
const OPIS = {
 mama: {f: 'mama', s: 1, boje: [[/sweater/, [.36, .27, .24]], [/pants/, [.13, .14, .17]]], vlasi: [[26000], [1100, {lift: .0045, flyaway: .35, width: .00028, seed: 77}]], sjeme: 0},
 tata: {f: 'tata', s: 1, boje: [], vlasi: [[15000, {tok: 'sve', sjaj: .30, duz: .034, lift: .0035, width: .00034, color: [.021, .0155, .0125]}]], sjeme: 1}, djevojcica: {f: 'djevojcica', s: .80, boje: [[/sweater/, [.55, .42, .36]]], vlasi: [[17000, {color: [.075, .045, .027], tok: 'kapa', duz: .085}]], sjeme: 2}, djecak: {f: 'djecak', s: .86, boje: [], vlasi: [[13000, {tok: 'sve', sjaj: .45, duz: .038, lift: .0055, width: .00034, color: [.090, .058, .036]}]], sjeme: 4},
 // glavni lik: srednjoskolac ili srednjoskolka, oko 17 godina
 ucenik: {f: 'ucenik', s: .97, boje: [], vlasi: [[15000, {tok: 'sve', sjaj: .40, duz: .036, lift: .0045, width: .00034, color: [.075, .048, .030]}]], sjeme: 12}, ucenica: {f: 'ucenica', s: .96, boje: [[/sweater/, [.20, .30, .40]], [/pants/, [.10, .11, .16]]], vlasi: [[22000, {color: [.12, .072, .040], tok: 'kapa', duz: .07, lift: .0022, flyaway: .03}]], sjeme: 13},
 // ucitaju se samo oni koji su u js/osnova.json
 baka: {f: 'baka', s: .97, boje: [[/sweater/, [.17, .20, .19]], [/pants/, [.07, .07, .08]], [/short0/, [.50, .48, .45], .30]], vlasi: [], dodaj: 'baka-marama', sjeme: 11},
 komsinica: {f: 'komsinica', s: 1, boje: [[/sweater/, [.30, .13, .15]], [/pants/, [.10, .10, .115]]], vlasi: [], sjeme: 5}, sestra: {f: 'sestra', s: 1, boje: [[/shirt|pants/, [.20, .52, .55]]], vlasi: [[19000, {color: [.17, .105, .058], tok: 'kapa', duz: .06, lift: .0018, flyaway: .02}]], sjeme: 6},
 prodavacica: {f: 'prodavacica', s: 1, boje: [[/polo/, [.62, .07, .06]], [/pants/, [.05, .05, .06]]], vlasi: [], sjeme: 7}, doktorica: {f: 'doktorica', s: 1, boje: [[/shirt/, [.42, .56, .66]], [/pants/, [.07, .08, .11]]], vlasi: [], dodaj: 'doktorica-mantil', sjeme: 8},
 komsija: {f: 'komsija', s: 1, boje: [], vlasi: [[13000, {tok: 'sve', sjaj: .25, duz: .030, lift: .003, width: .00034, color: [.30, .28, .26]}]], sjeme: 9}, doktor: {f: 'doktor', s: 1, boje: [[/shirt/, [.36, .50, .66]], [/pants/, [.075, .08, .10]]], vlasi: [[14000, {tok: 'sve', sjaj: .30, duz: .036, lift: .004, width: .00034, color: [.105, .090, .078]}]], dodaj: 'doktor-mantil', sjeme: 10},
};
/** Druga odjeca istog lika: „napolju" je jakna. Ucita se samo ono sto se koristi. */
const ODJECA = {ucenik: {napolju: {dodaj: 'ucenik-jakna'}}, ucenica: {napolju: {dodaj: 'ucenica-jakna'}}, mama: {napolju: {dodaj: 'mama-jakna'}}, djevojcica: {napolju: {dodaj: 'djevojcica-jakna'}}, djecak: {napolju: {dodaj: 'djecak-jakna'}}, tata: {napolju: {f: 'tata-jakna'}}}; if (IGRA) { for (const n of ['komsija', 'komsinica']) ODJECA[n] = {napolju: {dodaj: n + '-jakna'}} } // zimi i oni nose jaknu
const LIK = {}, OBUCEN = {}, STV = {}, DOD = {}, svi = [...new Set(plan.scene.flatMap(s => Object.keys(s.likovi)))], komb = [...new Set(plan.scene.flatMap(s => Object.entries(s.likovi).map(([n, x]) => n + '|' + (x.odj || ''))))]; if (IGRA) for (const k of ['komsija|napolju', 'komsinica|napolju']) if (svi.includes(k.split('|')[0])) komb.push(k);
const ucitaj = f => K.L.loadAsync(`/w/likovi/${f}.glb`), dodaci = n => komb.filter(k => k.startsWith(n + '|')).map(k => [k, ODJECA[n]?.[k.split('|')[1]]]).filter(q => q[1]?.dodaj || q[1]?.skini);
await Promise.all([...new Set(komb.map(k => (q => q?.dodaj || q?.skini)(ODJECA[k.split('|')[0]]?.[k.split('|')[1]]) ? k.split('|')[0] + '|' : k))].map(async kl => {
 const [n, odj] = kl.split('|'), o = {...OPIS[n], ...(ODJECA[n]?.[odj] || {})}, l = OBUCEN[kl] = new Lik((await K.L.loadAsync(`/w/likovi/${o.f}.glb`)).scene, n); l.g.userData.lik = 1; l.g.scale.setScalar(o.s); l.sjeme = o.sjeme; l.ime = n; l._prsti = {}; l._gest = 0; for (const [re, c, osn] of o.boje) l.boja(re, c, osn); for (const [k, x] of o.vlasi) l.vlasi(k, x || {}); if (o.dodaj) l.navuci((await ucitaj(o.dodaj)).scene); if (!odj) for (const [k, d] of dodaci(n)) { OBUCEN[k] = l; (DOD[n] ??= []).push({k, novo: d.dodaj ? l.navuci((await ucitaj(d.dodaj)).scene) : [], staro: l.meshes.filter(q => d.skini?.test(q.name))}) } l.g.traverse(q => { if (q.isMesh) SV.likovi.add(q.material) }); SV.vlasi.push(...l.vlasiSve); l.g.visible = false; LIK[n] ??= l;
 l.pokr = STV[n] ??= new Pokrivac({ucenik: 0x6f8798, ucenica: 0x9a86a8, mama: 0x8f9bab, tata: 0x8f9bab, djevojcica: 0xc9a3b4, djecak: 0x86b3a6}[n] || 0x9aa8b0, SV.mat.prekrivac?.map || null); l.kosa = Object.keys(l.b).filter(k => /^hair_\d_\d$/.test(k)).sort();
}));
const SVI_L = [...new Set(Object.values(OBUCEN))]; let obSc = null;
// kad je likova mnogo, pantalone i cipele svih osim glavnog lika imaju manju sliku: kamera im nikad ne pridje toliko blizu
if (SVI_L.length > 5) { const L = []; for (const l of SVI_L) if (!/^(ucenik|ucenica)$/.test(l.ime)) l.g.traverse(q => { if (q.isMesh && /pants|shoes|boots/.test(q.name + q.material.name)) for (const k of K.MAPE) L.push(K.smanji(q.material[k], 1024)) }); await Promise.all(L) }
/** Na pocetku scene svako obuce ono sto u njoj nosi. Ko nije u sceni (kad ih je mnogo) ne drzi mjesto na grafickoj. */
function obuci(sc) {
 if (obSc === sc) return; obSc = sc; for (const l of SVI_L) l.g.visible = false; for (const n in sc.likovi) { const kl = n + '|' + (sc.likovi[n].odj || ''); LIK[n] = OBUCEN[kl] || IGRA && OBUCEN[n + '|'] || OBUCEN[Object.keys(OBUCEN).find(k => IGRA && k.startsWith(n + '|'))]; for (const d of DOD[n] || []) { for (const q of d.novo) q.visible = d.k == kl; for (const q of d.staro) q.visible = !DOD[n].some(e => e.k == kl && e.staro.includes(q)) } LIK[n]._deb2 = null } if (SVI_L.length < 5 || IGRA) return;
 const tu = new Set(Object.keys(sc.likovi).map(n => LIK[n])); for (const l of SVI_L) if (!tu.has(l)) l.g.traverse(q => { if (!q.isMesh) return; q.geometry.dispose(); for (const k of ['map', 'normalMap', 'roughnessMap', 'metalnessMap', 'alphaMap']) q.material[k]?.dispose?.() });
}
/** Auto u trenutku t: gdje je, koliko je otvoreno koje vrata, koliko je presao. */
function autoSad(sc, t) {
 const A = sc.auto; if (!A) return null; const k = {mj: A.mj, pomak: 0, s: 0, volan: 0, vrata: {}, put: 0}; for (const n in A.vrata || {}) { let q = 0; for (const [a, v, b] of A.vrata[n]) if (t >= a) q = mix(q, v, MJ(t, a, b)); k.vrata[n] = q }
 for (const [a, b, d, tip] of A.voznja || []) { const u = clamp((t - a) / (b - a)); if (tip == 'dolazi') { if (t < a - .02) k.skriven = 1; k.pomak = -d * (1 - u) * (1 - u); k.volan = .10 * Math.sin(PI * u) } else if (t >= a) { k.skriven = t >= b; k.pomak = d * u * u; k.volan = .12 * Math.sin(PI * Math.min(1, u * 2)) } } k.s = k.pomak;
 if (A.brzina) { A._D ??= (() => { const D = [0]; for (let i = 1; i <= Math.ceil((sc.t1 - sc.t0 + 3) * 10); i++) { const q = sc.t0 + i / 10; let v = A.brzina[0][1]; for (const [a, w, d] of A.brzina) if (q >= a) v = mix(v, w, S(q, a, a + (d || 3))); D.push(D[i - 1] + v / 10) } return D })(); const f = Math.max(0, (t - sc.t0) * 10), i = Math.min(A._D.length - 2, Math.floor(f)); k.put = k.s = mix(A._D[i], A._D[i + 1], f - i); k.brz = (A._D[i + 1] - A._D[i]) * 10; k.volan = (.085 * sum(t * .23, 3) + .03 * sum(t * .7, 5)) * Math.min(1, k.brz / 6) } return k;
}
/** Ko sjedi u autu, ide sa autom. */
function sAutom(k, L) { if (!k?.pomak) return; const a = k.mj[3], d = V(Math.sin(a) * k.pomak, 0, Math.cos(a) * k.pomak); for (const n of L) if (LIK[n]._g?.sj?.auto) { LIK[n].g.position.add(d); LIK[n].g.updateMatrixWorld(true) } }

// ---- gdje je sve bilo u prethodnoj slici (za zamucenje pokreta)
const DT = 1 / (plan.fps || 24), KOSTI0 = new Map(), KRUTO = []; { const nije = new Set([...Object.values(SV.dio), ...Object.values(SV.grupa), ...SVI_L.flatMap(l => [l.g, l.pokr.m])]);
 for (const L_ of SVI_L) L_.g.traverse(o => { if (!o.isSkinnedMesh || o.name == 'strands') return; const s = o.skeleton; if (!KOSTI0.has(s)) { const v = Math.max(4, Math.ceil(Math.sqrt(s.bones.length * 4) / 4) * 4); KOSTI0.set(s, {lik: L_, tx: new THREE.DataTexture(new Float32Array(v * v * 4), v, v, THREE.RGBAFormat, THREE.FloatType)}) } const x = KOSTI0.get(s), prije = o.onBeforeRender; o.layers.enable(1); o.onBeforeRender = (a, b, c, d, m) => { prije.call(o, a, b, c, d, m); if (m === K.brzLik) { m.uniforms.kosti0.value = x.tx; m.uniformsNeedUpdate = true } } });
 for (const g of scene.children) { if (nije.has(g)) continue; g.traverse(o => { if (o.isLight) o.layers.enable(1); if (!o.isMesh || o.isInstancedMesh) return; const x = {o, m0: new THREE.Matrix4(), bio: false}; KRUTO.push(x); o.layers.enable(1); o.onBeforeRender = (a, b, c, d, m) => { if (m === K.brzLik) { m.uniforms.m0.value.copy(x.m0); m.uniformsNeedUpdate = true } } }) } }
const vidi = o => { for (; o; o = o.parent) if (!o.visible) return false; return true };
/** novi = false: zapamti polozaje prethodne slike. novi = true: ko tada nije bio u kadru, racuna se da miruje. */
function zapamti(novi) {
 for (const [s, x] of KOSTI0) { if (novi ? x.bio : !(x.bio = x.lik.g.visible)) continue; s.update(); x.tx.image.data.set(s.boneMatrices.subarray(0, s.bones.length * 16)); x.tx.needsUpdate = true }
 for (const x of KRUTO) { if (novi ? x.bio : !(x.bio = vidi(x.o))) continue; x.o.updateWorldMatrix(true, false); x.m0.copy(x.o.matrixWorld) }
}

// ---- gluma jednog lika
const iste = (l, o) => !!o && Math.abs(l.g.scale.x / o.g.scale.x - 1) < .05 && Math.abs(l.gdje('neck_01').y - o.gdje('neck_01').y) < .09;          // u zagrljaju iste visine: svako glavu na svoju stranu, inace se lica sudare
const vr = (tr, t) => t + (tr.dt || 0);
const uvala = (L, t, f) => { let k = 0; for (const [a, b, j = 1] of L || []) k = Math.max(k, j * S(t, a, a + f) * (1 - S(t, b - f, b))); return k };
function kljuc(L, t, pre) {                  // [[t, vrijednost], ...] -> prethodna, sadasnja, prelaz
 if (!L?.length || t < L[0][0]) return [null, null, 1]; let i = 0; while (i < L.length - 1 && t >= L[i + 1][0]) i++; return [i ? L[i - 1][1] : null, L[i][1], S(t, L[i][0], L[i][0] + pre)];
}
function jecaj(tr, t) {                      // udah prije jecaja, pa trzaji grudi tacno kad se cuju u snimku
 let gore = 0, dolje = 0, jak = 0; for (const [a, j, d, T] of tr.jecaji || []) { const u = t - a; if (u < -.5 || u > d + .7) continue; gore += j * S(u, -.42, -.02) * (1 - S(u, .04, .42)); for (const [c, s] of T) dolje += j * s * Math.exp(-Math.pow((u - c) / (u < c ? .10 : .17), 2)); jak = Math.max(jak, j * S(u, -.3, .15) * (1 - S(u, d - .4, d + .6))) } return [gore, Math.min(1.1, dolje), jak];
}
/** Uzdah, huk, kasalj i smijeh se vide na tijelu tacno kad se cuju: [udah, izdah, usta, glava]. */
function dah(tr, t) {
 let g = 0, d = 0, u_ = 0, gl = 0, sm = 0; for (const [a, v, j = 1] of tr.dah || []) { const u = t - a; if (u < -1.2 || u > 3.2) continue;
  if (v == 'uzdah' || v == 'huk') { const D = v == 'huk' ? 1.45 : 1.0, k = j * (v == 'huk' ? 1 : .7); g = Math.max(g, k * S(u, -.95, -.05) * (1 - S(u, .02, .55 * D))); d = Math.max(d, .85 * k * S(u, .05, .7 * D) * (1 - S(u, D, D + 1.5))); u_ = Math.max(u_, k * S(u, -.10, .14) * (1 - S(u, .7 * D, D + .15))); gl = Math.max(gl, k * S(u, .1, .9 * D) * (1 - S(u, D + .3, D + 1.7))) }
  else if (v == 'dise') { const p = (tr.dah.find(q => q[0] == a)[3]) || 1.8; g = Math.max(g, .80 * j * S(u, 0, .42 * p) * (1 - S(u, .44 * p, .70 * p))); d = Math.max(d, .50 * j * S(u, .46 * p, .74 * p) * (1 - S(u, .84 * p, 1.15 * p))); u_ = Math.max(u_, .42 * j * S(u, .02, .2 * p) * (1 - S(u, .8 * p, p))) }
  else if (v == 'trzaj') { const k = S(u, -.03, .09) * (1 - S(u, .22, 1.1)); g = Math.max(g, .95 * k); gl = Math.min(gl, -.55 * k) }
  else if (v == 'kasalj') for (const c of [.10, .48, .95]) { const e = Math.exp(-Math.pow((u - c) / (u < c ? .06 : .15), 2)); d = Math.max(d, e); u_ = Math.max(u_, .7 * e); gl = Math.max(gl, .9 * e) }
  else { const k = S(u, -.1, .2) * (1 - S(u, 1.1, 1.7)); d = Math.max(d, k * .42 * (.5 + .5 * Math.sin(u * 28))); sm = Math.max(sm, k) } }
 return [g, d, u_, gl, sm];
}
const cilj = (c, l) => { if (!c) return null; if (c.ispred) return A.sredina(l, ...c.ispred); if (c.lik) { const o = LIK[c.lik]; return o?.g.visible ? o.gdje('eye_l').add(o.gdje('eye_r')).multiplyScalar(.5) : null } return V(...c.p) };

// ---- sitni znaci zivota: sve je funkcija vremena, pa je isto u svakom crtanju
const jacina = (tr, t, re) => { let k = 0; for (const [a, [e, j]] of tr.osjecaj || []) { if (t < a) break; k = mix(k, re.test(e) ? j : 0, S(t, a, a + .9)) } return k };
/** Prsti se stalno pomalo pomjeraju, svaki za sebe, a povremeno se jedan trgne. */
const prstiZive = (l, s, t, j) => Object.fromEntries(['index', 'middle', 'ring', 'pinky', 'thumb'].map((f, i) => { const q = l.sjeme * 13 + i * 5 + (s == 'l' ? 40 : 0), n = Math.floor(t / 2.7 + hs(q)), a = (n + .2 + .6 * hs(n * 3.7 + q)) * 2.7 - hs(q) * 2.7; return [f, j * sum(t * .32 + i * .11, q) + .10 * hs(n + q * 1.3) * S(t, a, a + .16) * (1 - S(t, a + .22, a + .75))] }));
/** Oko ne klizi: stoji na jednoj tacki, pa za treptaj skoci na drugu. */
function skokOka(t, sj, per) { const kada = n => (n + .7 * hs(n * 1.7 + sj * 11)) * per, gdje = n => [hs(n * 5.3 + sj) * 2 - 1, hs(n * 7.9 + sj * 3) * 2 - 1]; let n = Math.floor(t / per) + 1; while (kada(n) > t) n--; const a = gdje(n - 1), b = gdje(n), k = S(t, kada(n), kada(n) + .045); return [mix(a[0], b[0], k), mix(a[1], b[1], k)] }
/** Dok govori, covjek nakratko skrene pogled u stranu da smisli rijec. Kad vice, gleda pravo. */
function odvrati(tr, t) { let o = 0; for (const w of tr.govor || []) { const T = w.t1 - w.t0; if (T < 1.7 || w.gest == 'jako' || w.gest == 'nista') continue; const h = hs(w.t0 * 3.1), a = w.t0 + (.12 + .35 * h) * T, b = a + .55 + .5 * h; o += (h > .5 ? 1 : -1) * S(t, a, a + .06) * (1 - S(t, b, b + .06)) } return o }
/** Udah prije recenice i naglasene rijeci (tamo gdje je glas najjaci): [udah, naglasak, strana]. */
function naglasci(tr, t) {
 let ud = 0, na = 0, st = 1; for (const g of tr.govor || []) { if (t < g.t0 - .6 || t > g.t1 + .6) continue; ud = Math.max(ud, S(t, g.t0 - .50, g.t0 - .12) * (1 - S(t, g.t0, g.t0 + .8))); if (!g.viz) continue;
  if (!g._nag) { const n = Math.max(...Object.values(g.viz).map(x => x.length)), E = Array.from({length: n}, (_, i) => { let s = 0; for (const m of ['aa_02', 'ey_eh_uh_04', 'ow_08', 'jawOpen']) for (let k = -3; k <= 3; k++) s += g.viz[m]?.[i + k] || 0; return s }); g._nag = []; const mx = Math.max(...E); for (const i of E.map((_, i) => i).sort((a, b) => E[b] - E[a])) { if (E[i] < .55 * mx || g._nag.length > (g.t1 - g.t0) * 1.1) break; const c = g.t0 + i / plan.vizfps; if (g._nag.every(x => Math.abs(x[0] - c) > .62)) g._nag.push([c, .45 + .55 * hs(c * 9.1), hs(c * 4.3) > .5 ? 1 : -1]) } }
  const j = {jako: 1.25, zivo: 1.1, nista: .5}[g.gest] ?? .8; for (const [c, a, s] of g._nag) { const u = t - c, k = j * a * S(u, -.16, .03) * (1 - S(u, .05, .46)); if (k > na) { na = k; st = s } } } return [ud, na, st];
}
/** Lice nikad potpuno ne miruje: stisne usne, podigne obrvu, proguta. */
function zivoLice(l, tr, t, gov, pl) {
 const s = l.sjeme * 7, tik = (per, q, tr_) => { const n = Math.floor(t / per), a = (n + .15 + .6 * hs(n * 2.3 + q)) * per; return hs(n * 5.1 + q) > .35 ? S(t, a, a + .22) * (1 - S(t, a + tr_, a + tr_ + .45)) : 0 }, mir = 1 - Math.min(1, gov * 3), [ud, na, st] = l._nag, lj = jacina(tr, t, /ljut|vice|nerv/);
 const stis = .30 * tik(5.3, s + 3, .5) * mir, gut = .22 * tik(8.7, s + 9, .18) * mir, ob = .5 + .5 * sum(t * .21, s + 12), d = {mouthPressLeft: stis + gut, mouthPressRight: stis * .8 + gut, browInnerUp: .07 * ob + .30 * na * (1 - lj) + .12 * ud, browOuterUpLeft: .16 * na * (1 - lj) + .10 * tik(7.1, s + 20, .4), browOuterUpRight: .12 * na * (1 - lj), browDownLeft: .28 * na * lj, browDownRight: .30 * na * lj, eyeWideLeft: .16 * na * lj, eyeWideRight: .16 * na * lj, eyeSquintLeft: .10 * (1 - ob), eyeSquintRight: .10 * (1 - ob), cheekSquintLeft: .10 * tik(6.1, s + 31, .6), jawOpen: .07 * ud * mir};
 for (const m in d) if (d[m] > 0) l.w[m] = clamp((l.w[m] || 0) + d[m] * (/jaw|Press/.test(m) ? 1 : 1 - .5 * pl)); for (const m in l.w) if (/Left$/.test(m) && !/Blink/.test(m)) l.w[m] *= 1.10 - .2 * hs(m.length + l.sjeme); // lijeva i desna strana nikad nisu iste
}

/** Kad uzima ili vraca nesto sa vrha frizidera, propne se na prste: tijelo se digne, a prednji dio stopala ostane na podu. */
const uvis = (tr, t) => { let k = 0; const m = (P, q) => { if (P?.[1] > 1.5) k = Math.max(k, MJ(t, q - .95, q - .15) * (1 - MJ(t, q + .15, q + .95))) }; for (const a of tr.radnje || []) { if (a.tip == 'stavlja') m(a.cilj, a.t0 + 1.8) } return k };
function naPrste(l, k) { if (k <= 0) return; const h = .068 * k, u = Math.asin(h / .135), b = l.ld(1, 0, 0), q = Qt().setFromAxisAngle(b, u), S0 = ['l', 'r'].map(s => [l.b['foot_' + s].getWorldQuaternion(Qt()), l.b['ball_' + s].getWorldQuaternion(Qt())]); l.g.position.y += h * l.g.scale.x; l.osvjezi(); ['l', 'r'].forEach((s, i) => { l.svijetQ('foot_' + s, q.clone().multiply(S0[i][0])); l.osvjezi(); l.svijetQ('ball_' + s, S0[i][1]) }); l.osvjezi() }
/** 1. krug: tijelo i noge. */
function tijelo(l, tr, t) {
 const {R, g, ks, ss} = osnova(l, tr.baza, t), pl = uvala(tr.place, t, 1.4), RL = [P.RUKE.slice(0, 3), P.RUKE.slice(3)]; const rs = [0, 0]; for (const a of tr.radnje || []) if (!A.samoGlava(a)) { const k = S(t, a.t0 - .5, a.t0 + .1) * (1 - S(t, a.t1 - .1, a.t1 + .5)), j = A.jednaRuka(a); if (j != 'r') rs[0] = Math.max(rs[0], k); if (j != 'l') rs[1] = Math.max(rs[1], k) } const rk = Math.max(...rs), ruk = (s, j) => RL.forEach((r, i) => P.pomijesaj(R.P, s, j * (1 - rs[i]), r));
 l._pl = pl; const uz = l._dah = dah(tr, t), [gore, dolje, jak] = l._jec = jecaj(tr, t); l._jec[0] = Math.max(gore, uz[0]); l._jec[1] = Math.max(dolje, uz[1]);
 if (pl > 0) {
  if (ks > 0) { const n = l.sjeme % 2 ? 'place2' : 'place', s = P.snimak(n, t + 3, 'petlja', {brzina: .85}); P.pomijesaj(R.P, s, pl * ks * mix(.85, .45, rk), P.TRUP) }
  if (ks < 1 && g.tip != 'lezi') P.naslojiti(R.P, 'place', t + 3, .55 * pl * (1 - ks), P.TRUP, 'petlja', {brzina: .85});
 }
 // govor: ruke i glava prate rijeci
 l._gest = 0; for (const w of tr.govor || []) { const k = S(t, w.t0 - .35, w.t0 + .35) * (1 - S(t, w.t1 - .1, w.t1 + .8)); if (k <= 0 || g.tip == 'lezi') continue; if (w.gest != 'nista') l._gest = Math.max(l._gest, k); const z = {jako: 'svadja', zivo: 'prica_zivo'}[w.gest] || 'prica'; const st = ks * (1 - Math.min(1, pl * 1.5)) * (w.gest == 'nista' ? 0 : 1); if (st > 0) { const s = smiri(z, P.snimak(z, t + w.t0 * 1.7, 'krug', {brzina: .9}), l), j = k * st * (w.gest == 'jako' ? .8 : .62); P.pomijesaj(R.P, s, j, P.TRUP); ruk(s, j) } P.naslojiti(R.P, 'prica_sjedi', t + w.t0, k * .42 * (1 - st), P.TRUP, 'krug'); if (ss > 0) P.naslojiti(R.P, 'prica_sjedi', t + w.t0, k * .42 * ss * (1 - rk), P.RUKE, 'krug') }
 const ob = ks * S(pl, .05, .75); if (ob > 0) ruk(P.snimak('prekrstene', t + l.sjeme, 'krug', {brzina: .5}), .9 * ob); l._ob = rs.map(r => ob * (1 - r));          // dok place, stoji obgrljena rukama; saka ide licu samo kad ga stvarno dodirne
 postavi(l, R); noge(l, R); if (g.tip == 'stoji') naPrste(l, uvis(tr, t)); const vd = R.lezi ? 0 : vodi(l, tr.baza, t, R.ry); l._vodi = vd; if (Math.abs(vd) > .002) { l.dodaj('spine_01', 0, vd * .10); l.dodaj('spine_02', 0, vd * .16); l.dodaj('spine_03', 0, vd * .16); l.osvjezi() } if (g.tip != 'lezi') l.savijPrste(pod); if (R.vis > 0) for (const s of ['l', 'r']) l.dlanUzTijelo(s, R.vis); l._R = R; l._g = g; l._ss = ss; const [ud, nag_] = l._nag = naglasci(tr, t), ljut = tr.osjecaj ? jacina(tr, t, /ljut|nerv|vice/) : 0;
 for (const s of ['l', 'r']) { l._prsti[s] = prstiZive(l, s, t, .06 + .05 * ljut); l.saka(s, .32 - .13 * l._gest * (.5 + .5 * sum(t * .8, l.sjeme + (s == 'l' ? 3 : 8))) + .22 * ljut * (.6 + .4 * sum(t * .35, l.sjeme + 5)), .25 * l._gest) }
 // disanje, jecaji, blago drhtanje samo dok jeca
 const dis = Math.sin(t * 2 * PI / (pl > .3 ? 2.9 : 3.9) + l.sjeme * 2), dr = jak * .006; l.dodaj('spine_03', -.010 * dis - .030 * ud - .040 * l._jec[0] + .052 * l._jec[1] + dr * sum1(t * 7.3, 5), dr * sum1(t * 6.1, 9)); l.dodaj('spine_02', -.006 * dis - .018 * gore + .030 * dolje); const kl = .012 * dis + .030 * ud + .085 * l._jec[0] + .030 * dolje - .035 * uz[1]; l.dodaj('clavicle_l', 0, 0, kl); l.dodaj('clavicle_r', 0, 0, -kl); l.dodaj('neck_01', .030 * dolje - .015 * gore); { const lj = pl * ss * S(pl, .5, .9); if (lj > 0) l.dodaj('spine_01', .040 * lj * Math.sin(t * 1.55 + l.sjeme) + .02 * lj, 0, .012 * lj * Math.sin(t * .8)) } l.osvjezi();
}
/** 2. krug: glava gleda gdje treba. */
function glava(l, tr, t) {
 const pl = l._pl, [g0, g1, k] = kljuc(tr.pogled, t, .62), oci = l.gdje('eye_l').add(l.gdje('eye_r')).multiplyScalar(.5), qc = l.b.spine_03.getWorldQuaternion(Qt()), R = l._R; let nag = 0, okr = 0, trup = 0, bok = 0, zag = 0;
 for (const a of tr.radnje || []) if (t > a.t0 - .1 && t < a.t1 + .1) { if (A.samoGlava(a)) { a._glava = a._okretGlave = a._bok = 0; A.R[a.tip](l, a, t); nag += a._glava; okr += a._okretGlave; bok += a._bok } else { const [g_, t_] = A.drzanje(l, a, t, LIK); nag += g_; trup += t_ } if (/^grli/.test(a.tip)) { const h = S(t, a.t0, a.t0 + 1.1) * (1 - S(t, a.t1 - 1.1, a.t1)), z = a.tip == 'grli2' ? (a.lijevo && a.desno ? 0 : a.lijevo ? 1 : -1) : a.tip == 'grli_uz' ? -(a.st || 1) : a.prvi || iste(l, LIK[a.osoba]) ? 1 : -1; zag = Math.max(zag, h); bok += .15 * h * z; okr += -.42 * h * z; l.dodaj('spine_01', .012 * h * Math.sin(t * 1.25), 0, .020 * h * z * Math.sin(t * .85)) } if (a.tip == 'poziv') bok += (a.s == 'l' ? -1 : 1) * .085 * A.naUhu(a, t) }
 nag -= R.nz || 0;
 if (R.zv) { trup *= 1 - .75 * R.zv; nag *= 1 - .5 * R.zv }      // zavaljena: ne savija se naprijed
 if (trup) { l.dodaj('spine_01', trup * .5); l.dodaj('spine_02', trup * .5); l.osvjezi() }
 const smjer = c => { const p = c?.isVector3 ? c.clone() : cilj(c, l); if (!p) return [.05 * sum(t * .19, l.sjeme + 33), .07, l._g.tip == 'lezi' ? .55 : .7]; const d = p.sub(oci).applyQuaternion(qc.clone().invert()); const y = Math.atan2(d.x, d.z), iza = 1 - S(Math.abs(y), 1.75, 2.75); return [clamp(y, -1.05, 1.05) * iza, -Math.atan2(d.y, Math.hypot(d.x, d.z)) * iza, .7 + .3 * iza] };      // ko je iza ledja, za njim se glava ne okrece
 let sm = smjer(null); for (const [a, c] of tr.pogled || []) { if (t < a) break; const q = smjer(c), k = S(t, a, a + .75); if (k >= 1) sm = q; else sm = sm.map((v, i) => mix(v, q[i], k)) } const [y0, p0] = sm, w = sm[2] * (1 - .55 * pl) * (1 - .9 * zag), y = clamp(y0, -1.05, 1.05), p = clamp(p0, -.5, .62);
 const mic = V(.018 * sum(t * .43, 21 + l.sjeme), .022 * sum(t * .37, 25 + l.sjeme), .012 * sum(t * .31, 29 + l.sjeme)); if (w > 0) { const n = l.b.neck_01.quaternion, h = l.b.head.quaternion; n.slerp(qe(p * .30, y * .36, 0).multiply(Qt().slerp(n, .25)), w); h.slerp(qe(p * .48, y * .42, -y * .05).multiply(Qt().slerp(h, .22)), w) }
 const tuga = pl * .16 + (l._os?.tuzno || 0) * .07; nag += .20 * l._dah[3] - .10 * l._dah[0]; l.dodaj('head', nag * .55 + tuga * .6 + mic.x + .050 * l._nag[1] - .018 * l._nag[0], okr * .7 + mic.y, bok + mic.z + .022 * l._nag[1] * l._nag[2]); l.dodaj('neck_01', nag * .45 + tuga * .4, okr * .3, bok * .5); l.osvjezi();
 { const D = V(Math.sin(y0) * Math.cos(p0), -Math.sin(p0), Math.cos(y0) * Math.cos(p0)).applyQuaternion(qc).applyQuaternion(l.b.head.getWorldQuaternion(Qt()).invert()), np = -Math.atan2(D.y, Math.hypot(D.x, D.z)), ny = Math.atan2(D.x, D.z), kk = Math.min(1, w) * (1 - S(Math.abs(nag), .05, .28)) * (1 - S(Math.abs(ny), 1.2, 2));      // sto oci ne mogu, preuzme glava
  const dp = clamp(np < 0 ? Math.min(0, np + .08) : Math.max(0, np - .16), -.45, .25) * kk, dy = clamp(Math.sign(ny) * Math.max(0, Math.abs(ny) - .16), -.38, .38) * kk; l.dodaj('neck_01', dp * .42, dy * .42); l.dodaj('head', dp * .5, dy * .5); l.osvjezi() }
 if (/^(mama|ucenik|ucenica)$/.test(l.ime)) { let k = 1; for (const a of tr.radnje || []) if (/lice_rukama|umiva|saginje_glavu|pere|kuva|mete|brise|crta|usta/.test(a.tip)) k *= 1 - S(t, a.t0 - .5, a.t0 + .7) * (1 - S(t, a.t1 - .7, a.t1 + .5)); const vis = -Math.asin(clamp(l.naprijed().y, -1, 1)) - .40, m = k * (vis > 0 ? vis * vis / (vis + .12) : 0); if (m > 0) { l.dodaj('neck_01', -.38 * m); l.dodaj('head', -.42 * m); l.osvjezi() } }      // lice ostaje vidljivo i kad je slomljena
 l._gled = g1 && cilj(g1, l) || null; if (g0 && k < .25) l._gled = cilj(g0, l); const lut = !l._gled; if (lut) l._gled = l.b.head.localToWorld(V(0, .04 - .25 * (pl > .3), 2.4));
 { const [sx, sy] = skokOka(t, l.sjeme, lut ? 1.5 : .95), d = l._gled.distanceTo(oci), od = lut ? 0 : odvrati(tr, t), su = l._gled.clone().sub(oci).setY(0).normalize(), bo = V(su.z, 0, -su.x), a = (lut ? .13 : .022) * sx + .30 * od, b = (lut ? .05 : .020) * sy - (lut ? 0 : .010) - .10 * Math.abs(od); l._gled.addScaledVector(bo, a * d); l._gled.y += b * d }
}
/** Dok ruka zavlaci u ormar, medju peskire ili u fioku, namjestaj je propusta. */
const unutra = (tr, t) => { let k = 1; for (const a of tr.radnje || []) if (a.kroz || /^(krije|krilo|kvaka|brava)$/.test(a.tip)) k = Math.min(k, 1 - S(t, a.t0 - .2, a.t0 + .5) * (1 - S(t, a.t1 - .5, a.t1 + .2))); return k };
/** 3. krug: ruke, lice, kosa. */
function ruke(l, tr, t, sc, glavni) {
 l.lice({jawOpen: .02}); const pl = l._pl, [gore, dolje, jak] = l._jec;
 const os = l._os = {}; for (const [a, [e, j]] of tr.osjecaj || []) { if (t < a) break; const k = S(t, a, a + .9); for (const q in os) os[q] *= 1 - k; os[e] = (os[e] || 0) + j * k } if (pl > 0) { for (const k in os) os[k] *= 1 - pl; os.place = Math.max(os.place || 0, pl * (.72 + .28 * jak + .10 * sum(t * .6, 31))) }
 const w = {}; for (const e in os) for (const m in A.OSJECAJ[e] || {}) w[m] = (w[m] || 0) + A.OSJECAJ[e][m] * os[e]; for (const m in w) w[m] *= 1 + .10 * sum(t * .5, m.length * 3 + l.sjeme);
 // govor
 let gov = 0, vik = 0; for (const g of tr.govor || []) { if ((g.jac || 1) > 1) vik = Math.max(vik, (g.jac - 1) * 2 * S(t, g.t0 - .25, g.t0 + .1) * (1 - S(t, g.t1 - .1, g.t1 + .6))); if (!g.viz || t < g.t0 - .1 || t > g.t1 + .15) continue; const f = (t - g.t0) * plan.vizfps, i = Math.floor(f), q = f - i; for (const m in g.viz) { const v = mix(g.viz[m][i] || 0, g.viz[m][i + 1] || 0, q) * (/jaw|aa_/.test(m) ? g.jac || 1 : mix(1, g.jac || 1, .4)); w[m] = (/mouth/.test(m) ? Math.max(w[m] || 0, v) : v) + 0; gov = Math.max(gov, v) } } if (gov > .05) for (const m of ['mouthFrownLeft', 'mouthFrownRight', 'mouthPressLeft', 'mouthPressRight']) if (w[m]) w[m] *= 1 - .45 * Math.min(1, gov * 2);
 if (vik > 0) { const j = vik * (.55 + .45 * Math.min(1, l._nag[1] + gov)); for (const [m, v] of [['browDownLeft', .35], ['browDownRight', .32], ['cheekSquintLeft', .45], ['cheekSquintRight', .40], ['eyeWideLeft', .22], ['eyeWideRight', .22], ['mouthFrownLeft', .20], ['mouthFrownRight', .18]]) w[m] = (w[m] || 0) + v * j }          // ko vice, vice cijelim licem
 l.lice(w); if (pl > 0) l.lice({jawOpen: .05 * pl + .16 * gore * pl + .10 * dolje, mouthFrownLeft: .5 * pl + .25 * jak, mouthFrownRight: .45 * pl + .25 * jak});
 { const [, , u_, , sm] = l._dah; if (u_ > 0) l.lice({jawOpen: .13 * u_, ow_08: .34 * u_, eyeBlinkLeft: .55 * u_, eyeBlinkRight: .55 * u_, browInnerUp: .35 * u_}); if (sm > 0) l.lice({mouthSmileLeft: .62 * sm, mouthSmileRight: .66 * sm, cheekSquintLeft: .5 * sm, cheekSquintRight: .5 * sm, jawOpen: .10 * sm, eyeSquintLeft: .4 * sm, eyeSquintRight: .4 * sm}) }
 // treptanje
 let tr_ = 0; const per = pl > .3 ? 2.0 : 3.4; for (let i = Math.floor(t / per) - 1; i <= Math.floor(t / per) + 1; i++) { const b = (i + .75 * hs(i * 3.1 + l.sjeme * 17)) * per; tr_ = Math.max(tr_, S(t, b, b + .07) * (1 - S(t, b + .10, b + .24))) } const [, , pk] = kljuc(tr.pogled, t, .2); if (pk < 1 && pk > 0) tr_ = Math.max(tr_, .8 * Math.sin(PI * pk)); if (tr.spava?.some(([a, b]) => t > a && t < b)) tr_ = uvala(tr.spava, t, .5); if (tr.zmuri?.length) tr_ = Math.max(tr_, uvala(tr.zmuri, t, .4)); l.lice({eyeBlinkLeft: tr_, eyeBlinkRight: tr_}); l.lice({eyeBlinkLeft: Math.max(tr_, clamp(w.eyeBlinkLeft || 0)), eyeBlinkRight: Math.max(tr_, clamp(w.eyeBlinkRight || 0))}, 'max');
 zivoLice(l, tr, t, gov, pl);
 if (window.LICE) l.w = {...window.LICE};
 l._soba = sc.soba; l._sc = sc; l._t = t; l._cvrsto = unutra(tr, t); for (const s of ['l', 'r']) izvan(l, s, sc.soba);
 // sjedi: sake mirno na krilu
const sj0 = (() => { let i = tr.baza.indexOf(l._g); while (i > 0 && tr.baza[i - 1].tip == 'sjedi') i--; return i > 0 ? tr.baza[i].t0 : -9 })(), prS = l._g.tip == 'lezi' ? tr.baza[tr.baza.indexOf(l._g) - 1] : null, kr = l._g.tip == 'sjedi' ? S(t, sj0, sj0 + .8) : l._g.tip == 'ustaje' ? 1 - S(t, l._g.t0, l._g.t0 + .5) : l._g.tip == 'lezi' && prS?.tip == 'sjedi' ? S(prS.t1, prS.t0, prS.t0 + .8) * (1 - S(t, l._g.t0, l._g.t0 + .7)) : 0; if (kr > 0) A.krilo(l, t, kr * (1 - .75 * l._gest), l._g.sj || prS?.sj, l._g.sj?.auto == 'vozac' && sc.auto?.brzina || l._g.sj?.auto == 'vozac' && sc.auto?.voznja?.some(([a, b, , v]) => v == 'dolazi' ? t < b + .6 : t > a - 1.5) ? SV.dio.auto_volan : null);
 if (l._ob[0] + l._ob[1] > 0) A.obgrli(l, t, ...l._ob);
 l._lij = 0; for (const a of tr.radnje || []) if (t > a.t0 && t < a.t1 && !A.samoGlava(a) && !A.NA_KRAJU[a.tip]) { if (A.jednaRuka(a) != 'r') l._lij = Math.max(l._lij, S(t, a.t0, a.t0 + .8) * (1 - S(t, a.t1 - .9, a.t1))); A.R[a.tip](l, a, t, LIK) }
 for (const a of tr.radnje || []) if (A.NA_KRAJU[a.tip] && t > a.t0 && t < (a.dok ?? a.t1)) A.R[a.tip](l, a, t, LIK);
 // suze ostaju jos neko vrijeme poslije placa
 let suze = 0, trag = 0; for (const [a, b, j = 1] of tr.place || []) { suze = Math.max(suze, j * S(t, a, a + 5) * (1 - S(t, b + 14, b + 40))); trag = Math.max(trag, j * S(t, a + 1.5, a + 9)) } if (tr.uplakana) { suze = Math.max(suze, tr.uplakana); trag = Math.max(trag, tr.uplakana) } const um = tr.umor || 0; l.u.uUmor.value = um; l.u.uCry.value = Math.max(suze * .8, .42 * um); l.u.uTear.value = .012 + .062 * trag;
 if (l._g.tip == 'lezi') l.pokr.postavi(l, l._g.h, (l._g.t0 < sc.t0 + .1 ? 1 : MJ(t, l._g.t0 + 2.2, l._g.t0 + 3.6)) * (l._g.t1 < sc.t1 - .1 ? 1 - MJ(t, l._g.t1 - 1.3, l._g.t1 - .05) : 1), l._g.x > 26 && l._g.x < 35.2);
 const dolje_ = l.pogled(l._gled, 1); if (!window.LICE) l.lice(dolje_ > 0 ? {eyeBlinkLeft: clamp((l.w.eyeBlinkLeft || 0) + dolje_ * .95), eyeBlinkRight: clamp((l.w.eyeBlinkRight || 0) + dolje_ * .95)} : {eyeWideLeft: -.6 * dolje_, eyeWideRight: -.6 * dolje_}, dolje_ > 0 ? 'upisi' : 'max'); ublazi(l, t); kosa(l, t); l.primijeni();
}
/** Kad se poza ruke ili noge promijeni skokom (lakat predje na drugu stranu, jedna radnja prekine drugu), ud ne skoci: krene odakle je bio i brzinom kojom je isao, pa za trecinu sekunde stigne tamo gdje treba.
 *  Pamti prethodnu sliku, kao meko() u cvrsto.js. Ono sto saka drzi ide sa njom. */
const UDOVI = {l: ['clavicle_l', 'upperarm_l', 'lowerarm_l', 'hand_l'], r: ['clavicle_r', 'upperarm_r', 'lowerarm_r', 'hand_r'], nl: ['thigh_l', 'calf_l', 'foot_l'], nr: ['thigh_r', 'calf_r', 'foot_r']}, SKOK = .11, NAJBRZE = 11, MIR = Qt();
function ublazi(l, t) {
 const U_ = l._ub ??= {}, dq = (a, b) => { const q = a.clone().invert().multiply(b); if (q.w < 0) q.set(-q.x, -q.y, -q.z, -q.w); return q }, dio = (q, k) => k <= 1 ? MIR.clone().slerp(q, k) : MIR.clone().slerp(q, 1).multiply(MIR.clone().slerp(q, Math.min(1, k - 1)));
 for (const u in UDOVI) {
  const B = UDOVI[u].map(n => l.b[n]), sir = B.map(b => b.quaternion.clone()), F = U_[u], dt = F ? t - F.t : -1, saka = u.length == 1, N = U_[u] = {t, dt, sc: l._sc, sir, izl: sir, off: null, rel: null}; let H = null;
  if (saka) { H = B[3].matrixWorld.clone(); const Hi = H.clone().invert(), hp = V().setFromMatrixPosition(H); N.rel = new Map(); for (const g of X.DRZI) if (g?.visible && g.position.distanceTo(hp) < .32) { g.updateMatrixWorld(true); N.rel.set(g, Hi.clone().multiply(g.matrixWorld)) } }
  if (!F || !(dt > 1e-4 && dt < .09) || F.sc !== l._sc || window.TVRDO || !saka && !/pod|sjedi/.test(l._g?.tip)) continue;      // dok stoji i hoda stopala su prikovana za pod, pa se noge ne diraju
  const D = sir.map((q, i) => dq(F.sir[i], q)); N.d = D; let skok = 0; const uk = F.dt > 1e-4 && F.dt < .09 ? dt / F.dt : 0, ug = q => 2 * Math.acos(Math.min(1, q.w));
  D.forEach((q, i) => { const p = F.d && uk ? dio(F.d[i], uk) : MIR, a = ug(dq(p, q)), v = ug(q) / dt; if (a > SKOK && F.d || v > NAJBRZE) skok = Math.max(skok, a, v * dt) });
  if (skok) { N.off = sir.map((q, i) => dq(q, F.izl[i].clone().multiply(F.di && uk ? dio(F.di[i], uk * .8) : MIR))); N.od = t; N.tr = clamp(.20 + .14 * skok, .22, .46) } else if (F.off && t - F.od < F.tr) { N.off = F.off; N.od = F.od; N.tr = F.tr }
  if (N.off) {
   const k = 1 - MJ(t, N.od, N.od + N.tr); N.izl = sir.map((q, i) => q.clone().multiply(dio(N.off[i], k))); B.forEach((b, i) => b.quaternion.copy(N.izl[i])); l.osvjezi();
   if (saka) { const M_ = B[3].matrixWorld.clone(), Hi = H.clone().invert(); for (const [g, r] of N.rel) { const s = F.rel?.get(g); if (!s) continue; const a = V().setFromMatrixPosition(r), b = V().setFromMatrixPosition(s); if (a.distanceTo(b) > .014) { continue } const G_ = M_.clone().multiply(Hi).multiply(g.matrixWorld); G_.decompose(g.position, g.quaternion, V()); g.updateMatrixWorld(true); } }
  }
  N.di = N.izl.map((q, i) => dq(F.izl[i], q));
 }
}
/** Njihanje kose: kraj svakog pramena je teg na opruzi koji kasni za glavom. Racuna se sliku po sliku, a kad se pocne usred scene, prvo se odvrti 4,5 sekunde unazad. */
const NJIH = new Map();
/** Pramenovi se citaju sa modela (kosti hair_A_B), pa radi i kad lik dobije drugu kosu: duzi pramen njise se sporije. */
const pramenovi = l => l._pram ??= Object.fromEntries([...new Set(l.kosa.map(n => n.slice(0, 6)))].map(p => { const K_ = l.kosa.filter(n => n.startsWith(p)), D = K_.slice(1).map(n => l.b[n].position.length()), du = Math.max(.04, D.reduce((a, b) => a + b, 0) * l.g.scale.x); return [p, [du, Math.min(9, 4.3 / Math.sqrt(du)), du > .2 ? .24 : .35]] }));
function cvorovi(l) { const qh = l.b.head.getWorldQuaternion(Qt()), qg = l.b.spine_03.getWorldQuaternion(Qt()), nap = V(0, 0, 1).applyQuaternion(qh).setY(0), cv = Qt().setFromAxisAngle(V(0, 1, 0), Math.atan2(nap.x, nap.z)).slerp(qg, .55), dole = V(0, -1, -.05).applyQuaternion(cv).normalize(), f = V(0, 0, 1).applyQuaternion(qg).setY(0).normalize(), O = {f}, PRAM = pramenovi(l); for (const p in PRAM) if (l.b[p + '_0']) { const P = l.gdje(p + '_0'); O[p] = [P, P.clone().addScaledVector(dole, PRAM[p][0]), dole] } return O }
function njihanje(sc, t) {
 const FPS = plan.fps || 24, i = Math.floor(t * FPS + 1e-6), L = Object.keys(sc.likovi).filter(n => LIK[n].kosa.length && LIK[n].g.visible), kl = n => sc.t0 + n; let vracen = false;
 const korak = (n, q) => { const C = NJIH.get(kl(n)) || NJIH.set(kl(n), new Map()).get(kl(n)), pr = C.get(q - 1), O = cvorovi(LIK[n]), PRAM = pramenovi(LIK[n]), N = {}, R = {}; for (const p in PRAM) { if (!O[p]) continue; const [P, T, d] = O[p], [du, w, z] = PRAM[p], a = pr?.N[p], x = a ? a.x.clone() : T.clone(), v = a ? a.v.clone() : V(), T0 = a ? a.T : T, h = 1 / FPS / 4; if (a && T0.distanceTo(T) > .5) { x.copy(T); v.set(0, 0, 0) }
   for (let m = 1; m <= 4; m++) { const c = T0.clone().lerp(T, m / 4), vt = T.clone().sub(T0).multiplyScalar(FPS); v.addScaledVector(c.sub(x), w * w * h).addScaledVector(v.clone().sub(vt.multiplyScalar(.55)), -2 * z * w * h); x.addScaledVector(v, h) }
   const e = x.clone().sub(T), u = e.dot(O.f); if (du > .2 && u > 0) e.addScaledVector(O.f, -.85 * u); if (e.length() > .42 * du) e.setLength(.42 * du); x.copy(T).add(e); N[p] = {x, v, T}; R[p] = Qt().setFromUnitVectors(d, x.clone().sub(P).normalize()) } C.set(q, {N, R}); C.delete(q - 6); return R };
 const ima = n => NJIH.get(kl(n))?.has(i), fali = L.filter(n => !ima(n) && !NJIH.get(kl(n))?.has(i - 1)); if (fali.length) { vracen = true; for (let q = Math.max(Math.ceil(sc.t0 * FPS), i - 110); q < i; q++) { glumi(sc, (q + .5) / FPS); for (const n of fali) if (LIK[n].g.visible) korak(n, q) } glumi(sc, t) }
 for (const n of L) LIK[n]._njih = ima(n) ? NJIH.get(kl(n)).get(i).R : korak(n, i); return vracen;
}
function kosa(l, t) {                        // duga kosa visi, ne lebdi kad se glava sagne
 if (l.ime != 'mama') return; const qh = l.b.head.getWorldQuaternion(Qt()), qg = l.b.spine_03.getWorldQuaternion(Qt()), nap = V(0, 0, 1).applyQuaternion(qh).setY(0), us = Qt().setFromAxisAngle(V(0, 1, 0), Math.atan2(nap.x, nap.z)), lezi = l._R.lezi || l._g.tip == 'lezi'; if (lezi) return;
 const cv = us.clone().slerp(qg, .55), red = l.kosa.slice().sort((a, b) => a.split('_')[2] - b.split('_')[2]);
 for (const n of red) { const j = +n.split('_')[2], k = [.25, .5, .72, .85, .92, .96][j] ?? .96, q = qh.clone().slerp(cv, k); q.multiply(qe(0, .02 * sum1(t * .8 + j * .3, n.charCodeAt(5)), 0)); const z = l._njih?.[n.slice(0, 6)]; if (z) q.premultiply(Qt().slerp(z, [.10, .30, .55, .78, .92, 1][j] ?? 1)); l.svijetQ(n, q) }
}
const KLJ = [1.0, 1.42];                   // koliko je svjetlo ispred i koliko sa strane lica: vise sa strane = vise oblika
/** Strana i daljina svjetla za cijeli kadar: prva sa koje ga ne zaklanja namjestaj ili zid. */
function stranaSvjetla(sc, c) {
 const n = c.ostro || c.likovi?.[0]; if (!n || SV.VAN(sc.soba)) return [1, 1]; const H = [.15, .5, .85].map(f => glavaPut(sc, n, mix(c.t0, Math.min(c.t1, c.stani ?? 1e9), f))), R = SV.M.sobe[sc.soba]; let naj = null;
 for (const u of [1, .72, .5]) for (const s of [1, -1]) { let lo = 0; for (const f of H) { const v = V(...c.p).sub(f).setY(0).normalize(), q = f.clone().addScaledVector(v, KLJ[0] * u).addScaledVector(V(v.z, 0, -v.x), KLJ[1] * u * s).add(V(0, .75 * u, 0)); if (q.x < R[0] + .05 || q.x > R[2] - .05 || q.z < R[1] + .05 || q.z > R[3] - .05) lo += 1; for (const b of SV.M.prepreke) for (let i = 0; i <= 8; i++) { const w = f.clone().lerp(q, .12 + .88 * i / 8); if (w.x > b[0] - .08 && w.x < b[2] + .08 && w.z > b[1] - .08 && w.z < b[3] + .08 && w.y < b[4] + .08) { lo += 2; break } } if (f.lice) lo += 1.2 * clamp(-f.lice.dot(V(q.x - f.x, 0, q.z - f.z).normalize()) + .2) } if (naj === null || lo < naj[0]) naj = [lo, s, u] }
 return [naj[1], naj[2]];
}
function svjetlaLika(gl, sc, [st, da] = [1, 1], cilj) {               // blago meko svjetlo na licu glavnog lika, kao kod snimanja
 const noc = sc.doba != 'dan', f = gl && gl.gdje('head'); if (!f) { SV.kljuc.intensity = SV.obris.intensity = 0; return } const v = cam.position.clone().sub(f).setY(0).normalize(), b = V(v.z, 0, -v.x), zatv = !SV.VAN(sc.soba);
 SV.kljuc.position.copy(f).addScaledVector(v, KLJ[0] * da).addScaledVector(b, KLJ[1] * da * st).add(V(0, .75 * da, 0)); SV.kljuc.target.position.copy(f); SV.kljuc.target.updateMatrixWorld(); SV.kljuc.intensity = (zatv ? (noc ? (sc.soba == 'koliba' ? 5.2 : 4.4) : 4.2) : (noc ? 1.5 : sc.sjena ? 1.5 : .0)) * (sc.popuna ?? 1) * da * da; SV.obris.position.copy(f).addScaledVector(v, -1.4).addScaledVector(b, -.7 * st).add(V(0, .8, 0)); SV.obris.target.position.copy(f); SV.obris.target.updateMatrixWorld(); SV.obris.color.set(zatv && SV.lampa.intensity > 0 ? 0xffdcb8 : 0xa8bcff); SV.obris.intensity = (noc ? 2.2 : 1.6) * (zatv ? 1 : .6);
 if (cilj) { const c = V(...cilj), u = cam.position.clone().sub(c).setY(0).normalize(), pod = c.y < .4; if (pod) SV.kljuc.position.copy(cam.position).add(V(0, .10, 0)); else SV.kljuc.position.copy(c).addScaledVector(u, .5).add(V(u.z * .5 * st, .95, -u.x * .5 * st)); SV.kljuc.target.position.copy(c); SV.kljuc.target.updateMatrixWorld(); SV.kljuc.intensity = pod ? .9 : 1.1 }      // u mraku krupno saka i stvar: svjetlo ide na njih, a ne na lice
}

// ---- jedan trenutak: svi likovi
function glumi(sc, t, samo) {
 obuci(sc); const L = Object.keys(sc.likovi).filter(n => !samo || samo.includes(n)); for (const n in LIK) LIK[n].g.visible = LIK[n].pokr.m.visible = false; X.sakrijStvari();
 for (const n of L) { const tr = sc.likovi[n], v = !tr.vidljiv || tr.vidljiv.some(([a, b]) => t >= a && t < b); LIK[n].g.visible = v; if (v) tijelo(LIK[n], tr, vr(tr, t)) }
 const vid = L.filter(n => LIK[n].g.visible); for (const n of vid) glava(LIK[n], sc.likovi[n], vr(sc.likovi[n], t)); return vid;
}
/** Stvari ostavljene na stolu. Prvo one koje ruka moze da preuzme, a poslije ruku ono sto niko trenutno ne drzi. */
function naMjestu(sc, t) { for (const x of sc.stvari || []) if (t >= x.t0 && t < x.t1) X.drziStvar(x.ime == 'crtez' ? 'crtez' + (x.v || 1) : x.ime, null, 'r', V(...x.p), X.polozaj(x.ime, x.ry)) }
/** Ruke svih likova. */
function sveRuke(sc, t, L) { naMjestu(sc, t); for (const n of L) ruke(LIK[n], sc.likovi[n], vr(sc.likovi[n], t), sc) }
// ---- kamera: prati glavu glavnog lika, izgladjeno
const PUT = new Map();
function glavaPut(sc, n, t) { const KOR = .25, uz = i => { const kl = sc.t0 + n + i; if (!PUT.has(kl)) { const q = clamp(i * KOR, sc.t0, sc.t1 - .01), l = LIK[n], tr = sc.likovi[n]; tijelo(l, tr, q); const h = l.gdje('head').add(V(0, .055 * l.g.scale.x, 0)); h.lice = V(0, 0, 1).applyQuaternion(l.b.head.getWorldQuaternion(Qt())).setY(0).normalize(); PUT.set(kl, h) } return PUT.get(kl) }; const c = t / KOR, i = Math.floor(c), o = V(); let W = 0; for (let j = i - 5; j <= i + 6; j++) { const w = Math.exp(-Math.pow((j - c) / 2.6, 2)); o.addScaledVector(uz(j), w); W += w } o.multiplyScalar(1 / W); o.lice = uz(Math.round(c)).lice; return o }
function snimaj(sc, t, kadar) {
 const S_ = sc.kamera; let i = 0; while (i < S_.length - 1 && t >= S_[i + 1].t0) i++; const c = kadar || S_[i], u = (t - c.t0) / Math.max(.1, c.t1 - c.t0); let cen;
 if (c.likovi?.length) { cen = V(); for (const n of c.likovi) cen.add(glavaPut(sc, n, c.drzi ? mix(c.t0, c.t1, .5) : Math.min(t, c.stani ?? 1e9))); cen.multiplyScalar(1 / c.likovi.length) } else cen = V(...c.cilj); if (c.pomak) cen.add(V(...c.pomak));
 const p = V(...c.p); if (c.p1) p.lerp(V(...c.p1), S(u, 0, 1)); if (c.prati) p.add(cen).sub(V(...c.prati)); const ru = c.ruka ?? .5; p.add(V(.006 * sum(t * .35, 71), .005 * sum(t * .4, 73), .006 * sum(t * .3, 75)).multiplyScalar(ru)); const ce = cen.clone().add(V(.008 * sum(t * .3, 81), .006 * sum(t * .33, 83), 0).multiplyScalar(ru)); K.kamera(p, ce, c.fov, c.fokus ? c.fokus : c.likovi?.length ? p.distanceTo(glavaPut(sc, c.ostro || c.likovi[0], t)) - .06 : p.distanceTo(ce)); K.post.ap.value = c.ap ?? .010; /* iz daljine manje vlasi, isti izgled */ { c._vl ??= c.likovi?.length ? clamp(1.9 / (p.distanceTo(cen) * Math.tan(c.fov * PI / 360)) * 1.1, .55, 1) : 1; for (const n in LIK) for (const o of LIK[n].vlasiSve) o.geometry.setDrawRange(0, Math.floor(o.count * c._vl / 3) * 3) } c._svj ??= stranaSvjetla(sc, c); return c;
}
const uPutu = o => { for (; o; o = o.parent) if (o === SV.putG) return true; return false };
let sadSc = null, zadT = -9, zadSc = null; const VP0 = new THREE.Matrix4();
window.nadji = t => plan.scene.find(s => t < s.t1) || plan.scene[plan.scene.length - 1];
/** Stvar spustena na krevet ili na ugaonu stoji na onome sto se tamo stvarno vidi: na naboru prekrivaca, ili na cebetu pod kojim dijete spava. Visina se izmjeri jednom po sceni. */
const VIS = {telefon: .005}, ZRAK = new THREE.Raycaster();
function podesi(sc) {
 if (sc._vis) return; sc._vis = 1; const L = (sc.stvari || []).filter(x => !x.kod && x.ime in VIS && x.p[1] > .40 && x.p[1] < .72); if (!L.length) return; SV.vidljivo(sc.soba, Object.keys(sc.vrata || {}), sc.auto);
 for (const x of L) {
  const t = clamp(x.t0 + .1, sc.t0, sc.t1 - .01), v = glumi(sc, t); sveRuke(sc, t, v); const ne = new Set(SVI_L.map(l => l.g)), M = []; const skupi = o => { if (!o.visible || ne.has(o)) return; if (o.isMesh && !o.isSkinnedMesh) M.push(o); o.children.forEach(skupi) }; scene.children.forEach(skupi); scene.updateMatrixWorld();
  let y = -9; const r = .03; for (let i = 0; i < 12; i++) for (const q of i ? [.55, 1] : [0, .55, 1]) { const a = i * PI / 6; ZRAK.set(V(x.p[0] + q * r * Math.cos(a), x.p[1] + .16, x.p[2] + q * r * Math.sin(a)), V(0, -1, 0)); ZRAK.far = .3; ZRAK.layers.mask = 3; const H = ZRAK.intersectObjects(M, false)[0]; if (H) y = Math.max(y, H.point.y) } if (y < .3) continue; y += VIS[x.ime];
  const [px, , pz] = x.p, tu = P => { if (P && Math.hypot(P[0] - px, P[2] - pz) < .004 && Math.abs(P[1] - y) < .2) P[1] = y }; tu(x.p); for (const n in sc.likovi) { const l = sc.likovi[n]; for (const a of l.radnje || []) if (a.sta == x.ime) { tu(a.cilj); tu(a.od) } }
 }
}
window.crtajSve = (t, kam) => {
 const sc = nadji(t); obuci(sc); podesi(sc); t = clamp(t, sc.t0, sc.t1 - 1e-3); if (sadSc !== sc) sadSc = sc; let c = null;
 const t0 = t - DT, mice = !kam && t0 >= sc.t0; if (mice) { if (zadSc !== sc || Math.abs(zadT - t0) > 1e-4) for (let i = 8; i >= 0; i--) { const q = t0 - i * DT; if (q < sc.t0) continue; const a0 = autoSad(sc, q); SV.kola(a0); HI.hitna(sc.hitna, q); const v0 = glumi(sc, q); if (!i) njihanje(sc, q); sveRuke(sc, q, v0); if (!i) sAutom(a0, v0) } zapamti(false) }
 if (!kam) { c = snimaj(sc, t); if (mice) { snimaj(sc, t0, c); VP0.multiplyMatrices(cam.projectionMatrix, cam.matrixWorldInverse); snimaj(sc, t, c) } } K.pokret.vp = mice ? VP0 : null; SV.vidljivo(sc.soba, Object.keys(sc.vrata || {}), sc.auto); let sv = null; for (const [a, x] of sc.svjetlo || []) if (t >= a) sv = x; SV.svjetlo(sc.soba, sc.doba, sv || {});
 SV.sat(sc.soba, sc.sat ?? {jutro: 455, dan: 795, vece: 1215, noc: 85}[sc.doba], t - sc.t0); const gdjeH = HI.hitna(sc.hitna, t), rot = SV.rotacija(sc.soba, t, sc.rot != null ? S(t, sc.rot, sc.rot + 2.5) : 0, gdjeH); HI.hitna(sc.hitna, t, rot, /dan|jutro/.test(sc.doba) ? .2 : 1);
 { const L_ = SV.lampa, G = K.post; G.dim.value = SV.VAN(sc.soba) ? 0 : .20 * (sc.dim || 0); if (G.dim.value) { const u_ = L_.intensity > 0; G.dimT.value = t; G.dimL.value.set(L_.position.x, L_.position.y, L_.position.z, u_ ? 1.5 : .25); G.dimB.value.setRGB(...(u_ ? [.34, .325, .30] : [.30, .31, .32])).multiplyScalar((sc.doba == 'noc' && !u_ ? .25 : 1) / SV.ekspozicija.osnova) } }
 const otv = {}; for (const n in SV.M.vrata) { let k = 0; const L = sc.vrata?.[n]; if (L) { k = L[0][1]; for (let i = 1; i < L.length; i++) k = mix(k, L[i][1], MJ(t, L[i][0], L[i][2] ?? L[i][0] + .9)) } SV.vrata(n, otv[n] = k) }
 for (const n in SV.M.ormari) { let k = 0; for (const [a, v, b] of sc.ormari?.[n] || []) if (t >= a) k = mix(k, v, MJ(t, a, b)); SV.ormar(n, k) }
 const au = autoSad(sc, t); SV.kola(au);
 const vid = glumi(sc, t); njihanje(sc, t); sveRuke(sc, t, vid); sAutom(au, vid); if (mice) { zapamti(true); if (au?.brz) for (const x of KRUTO) if (x.o.parent && uPutu(x.o)) { x.m0.copy(x.o.matrixWorld); x.m0.elements[14] += au.brz * DT } } { const o = c?.likovi?.length && !c.fokus && LIK[c.ostro || c.likovi[0]]; if (o?.g.visible) K.post.focus.value = Math.max(.2, cam.position.distanceTo(o.gdje('head').add(V(0, .06 * o.g.scale.x, 0))) - .07) }      // ostrina ide za licem i dok hoda
 for (const n of vid) LIK[n].sfere(); if (kam) kam(LIK); zadT = kam ? -9 : t; zadSc = sc;
 const mrak = !SV.VAN(sc.soba) && sc.doba == 'noc' && !(SV.lampa.intensity > 0); K.post.exp.value = SV.ekspozicija.osnova * (mrak ? c?.tip == 'stvar' ? c.cilj?.[1] < .4 ? 2.1 : 1.5 : c?.tip == 'siroko' ? 1.1 : 1.3 : sc.sjena ? 1.55 : 1); svjetlaLika(LIK[(c?.ostro) || c?.likovi?.[0] || vid[0]], sc, c?._svj, mrak && c?.tip == 'stvar' && c.cilj); const tv = SV.mat.ekran; if (tv) { const on = (sc.tv || []).some(([a, b]) => t >= a && t < b), f = .55 + .45 * hs(Math.floor(t * 1.7)) * hs(Math.floor(t * .6) + 9); tv.emissive ??= new THREE.Color(); tv.emissive.setRGB(.35 * f, .50 * f, .75 * f); tv.emissiveIntensity = on ? 1.6 : 0 }
 K.post.fade.value = clamp(Math.min(S(t, sc.t0, sc.t0 + (sc.ulaz ?? .01)), 1 - S(t, sc.t1 - (sc.izlaz ?? .01), sc.t1 - .02))) || 0; if ((sc.ulaz ?? 0) < .05 && t - sc.t0 < .03) K.post.fade.value = 1; if (!(sc.izlaz > .05)) K.post.fade.value = Math.max(K.post.fade.value, t > sc.t0 + (sc.ulaz ?? 0) ? 1 : 0);
 K.post.seed.value = (t * 7.13) % 10; SV.odrazi(otv); K.crtaj(); return vid;
};
/** Probna slika sa kamerom oko lika: ugao (0 = sprijeda), daljina, visina, vidno polje, gdje gleda. */
window.proba = (t, n, ugao = .5, dalj = 2.6, vis = .1, fov = 34, dio = 'spine_02') => { crtajSve(t, L => { const l = L[n], c = l.gdje(dio), a = l.g.rotation.y + ugao; K.kamera(c.clone().add(V(Math.sin(a) * dalj, vis, Math.cos(a) * dalj)), c, fov); K.post.ap.value = K.post.ao.value = 0; K.cam.near = Math.max(.05, dalj - .75); K.cam.updateProjectionMatrix(); K.cam.near = .05 }); return K.r.domElement.toDataURL('image/jpeg', .9) };
K.r.domElement.addEventListener('webglcontextlost', () => { window.PAO = 1 }); window.LIK = LIK; window.K = K; window.SV = SV; crtajSve(plan.scene[0].t0 + .01); window.ready = 1;
export const zaboravi = () => { PUT.clear(); NJIH.clear() }, osvjeziObucu = () => { obSc = null };
export {LIK, OBUCEN, SVI_L, plan, IGRA, obuci, autoSad, sAutom, glumi, tijelo, glava, ruke, sveRuke, snimaj, glavaPut, podesi, cvorovi, pramenovi, svjetlaLika, stranaSvjetla, uvala};
