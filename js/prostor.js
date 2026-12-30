// Grad je jedan povezan prostor: ulica, ulazi zgrada, spratovi i stanovi. Svaki dio ima svoje koordinate (tako je i osvijetljen), a kad lik predje prag,
// njegovo mjesto i kamera se preracunaju u koordinate sljedeceg dijela. Dio iz kog je izasao nacrta se pomjeren, tacno gdje i treba, pa se prelaz ne vidi.
import {K, SV, M, LIK, pomjeriKosu} from './motor.js';
import * as MP from './mapa.js'; import {VR_} from './zivot.js'; import * as Z from './zvuk.js';
const {V, clamp, PI} = K, U = M.ulazi, P = M.spratovi, FZ = 60.25;
/** Kafic, banka, prodavnice: u njih se ulazi pravo sa trotoara. */ const LOK = Object.entries(M.lokali || {}).map(([ime, q]) => ({ime, ...q, p: q.soba, fz: M.pogled[q.soba][4]})), lok = s => /^lok_/.test(s) ? LOK.find(q => s == q.p || s.startsWith(q.p + '_')) : null, DALEKO = 42;
/** Pomjeraj izmedju dva dijela: prvo okret r oko y ose, pa pomak. */
const tacka = (T, x, z) => { const c = Math.cos(T.r), s = Math.sin(T.r); return [x * c + z * s + T.x, -x * s + z * c + T.z] }, spoj = (A, B) => { const [x, z] = tacka(B, A.x, A.z); return {r: A.r + B.r, x, y: (A.y || 0) + (B.y || 0), z} } /* prvo A pa B */, obrni = T => { const [x, z] = tacka({r: -T.r, x: 0, z: 0}, -T.x, -T.z); return {r: -T.r, x, y: -T.y, z} };
const veza = (r, a, b, y = 0) => { const [x, z] = tacka({r, x: 0, z: 0}, ...a); return {r, x: b[0] - x, y, z: b[1] - z} };          // tacka a prelazi u tacku b
/** Stanovi: u kojoj su zgradi, na kom spratu i koja su im vrata, pise u alati_izrade/stanovi_plan.py. T: iz hodnika u stan. */ const STAN = Object.fromEntries(Object.entries(M.stanovi || {}).map(([ime, q]) => [ime, {ime, ...q, T: veza(0, q.hod, q.st)}])), SVI = Object.values(STAN), stan = s => /^[a-z]\d(_|$)/.test(s || '') ? STAN[s.slice(0, 2)] : null, uHodniku = q => gdje == 'sprat_' + q.k && S_.n == q.sprat;
export const okvir = s => s == 'ulica' ? 'ulica' : lok(s) ? lok(s).p : stan(s) ? stan(s).ime : s.slice(0, s.indexOf('_') + 2), zgrada = s => /^(ulaz|sprat)_/.test(s) ? s.split('_')[1] : null, crt = s => s.replace(/_(st|kab)$/, '');
const naUlicu = {};
for (const n of ['ulaz_a', 'ulaz_b', 'ulaz_c', ...SVI.map(q => q.soba)]) { const [zg, x, y, xu, zu] = M.pogled[n], [st] = M.zgrade[zg]; naUlicu[okvir(n)] = veza(st == 's' ? 0 : PI, [xu, zu], [x, st == 's' ? 6.25 : 22.25], y) }
for (const q of LOK) { q.T = naUlicu[q.p] = veza(q.st == 's' ? 0 : PI, [q.v, q.fz], [q.u, q.z]); q.U = obrni(q.T) }
const uUlaz = Object.fromEntries(['a', 'b', 'c'].map(k => [k, obrni(naUlicu['ulaz_' + k])]));
/** Iz ulaza na prvi sprat: isto odmoriste, samo drugi model. */ const naSprat = k => ({r: 0, x: P[k].xm - U[k].xm, y: -(U[k].dig + P[k].dig) / 2, z: P[k].zl - U[k].zl});
const LIFTOVI = {b: ['ulaz_b_lift', 'sprat_b_lift', veza(0, [147.0, 55.0], [151.3, P.b.zs])], c: ['ulaz_c_lift', 'sprat_c_lift', veza(-PI / 2, [153.0, 56.4], [167.6, P.c.zs])]};
const S_ = SV.sprat_; let gdje = 'ulica', px = 0, pz = 0, zad = 'ulica', spreman = false; const lift = {k: null, faza: '', t: 0, cilj: 0}, KRAJ = {};

// ---- priprema: lazni ulazi i prozori na fasadi koje mijenja prava unutrasnjost
export function pripremi() {
 if (!SV.GRAD || !SV.dio.grad_sj) return; for (const k of 'abc') { const [zg, x] = M.pogled['ulaz_' + k], s = M.zgrade[zg][0] == 's'; SV.izdvoji('grad', 'lazni_' + k, s ? [x - 1.6, -.05, 3.9, x + 1.6, 3.2, 6.247] : [x - 1.6, -.05, 22.253, x + 1.6, 3.2, 24.6], /^grad_(sj|ju|izl|sitno|staklo)/); /* lazne sobe iza prozora prizemlja, tamo gdje je sada pravi ulaz */ const b = M.sobe['ulaz_' + k], T = naUlicu['ulaz_' + k], [p0] = tacka(T, b[0] - .3, b[1]), [p1] = tacka(T, b[2] + .3, b[1]); SV.izdvoji('grad', 'sobe_' + k, [Math.min(p0, p1), -.05, s ? 0 : 22.50, Math.max(p0, p1), 3.4, s ? 6.0 : 28], /^grad_(sj|ju|izl|sitno|staklo)/, 1) }
 for (const q of LOK) SV.izdvoji('grad', 'lazni_' + q.ime, q.st == 's' ? [q.x[0], -.05, q.z - 5, q.x[1], 3.5, q.z - .118] : [q.x[0], -.05, q.z + .118, q.x[1], 3.5, q.z + 5], /^grad_izl/);
 for (const q of LOK) SV.izdvoji('grad', 'sobe_' + q.ime, q.st == 's' ? [q.x[0], -.05, q.z - 5, q.x[1], 3.7, q.z - .172] : [q.x[0], -.05, q.z + .172, q.x[1], 3.7, q.z + 5], /^grad_sitno$/);          // lazne sobe iza prozora
 for (const q of SVI) {          // lazna soba iza prozora na fasadi, komadic hodnika u modelu stana i komadic stana u modelu hodnika; broj sa vrata hodnika predje na vrata stana
  const [hx] = q.hod, [vx, vz] = q.st, n = q.vrata.at(-1); SV.izdvoji('grad', 'lazni_' + q.ime, q.lazni, /^grad_(sj|ju|izl|sitno|staklo)/); SV.izdvoji(q.paket, 'hodnik_' + q.ime, [vx - 1.25, -.05, vz - 1.7, vx + 1.25, 2.6, vz + .002], new RegExp(`^${q.kuh}$`)); SV.izdvoji('zgrada_' + q.k, 'stan_iza_' + q.ime, [hx - .9, -.05, 80.123, hx + .9, 2.6, 81.4], new RegExp(`^sprat_${q.k}$`));
  SV.izdvoji('zgrada_' + q.k, 'plocica_' + q.ime, [hx - .2, 1.6, 79.9, hx + .2, 1.85, 80.12], new RegExp(`^sprat_${q.k}_br${q.sprat}$`)); const v = SV.dio['vrata_' + q.ulaz], pl = SV.dio['plocica_' + q.ime]; if (v && pl) { v.updateMatrixWorld(true); for (const o of [...pl.children]) { o.matrixAutoUpdate = true; o.matrix.decompose(o.position, o.quaternion, o.scale); o.position.add(V(q.T.x, 0, q.T.z + .106)).sub(v.position); v.add(o) } }
 }
 spreman = true; postavi();
}
/** Sta se crta oko lika i gdje stoji, u koordinatama dijela u kom je lik. */
function postavi(x = 0, z = 0) {
 const v = SV.vide, G = SV.grupa, H = SV.sakrij, sada = {}, stavi = (p, T) => { sada[p] = 1; const g = G[p]; if (!g) return; g.rotation.y = T ? T.r : 0; g.position.set(T?.x || 0, T?.y || 0, T?.z || 0) }; for (const k in H) delete H[k];
 const k = zgrada(gdje); S_.sprat = gdje.startsWith('sprat') || !!stan(gdje);
 if (gdje == 'ulica') { stavi('grad'); let naj = 16, b = null; for (const q of 'abc') { const [, ux] = M.pogled['ulaz_' + q], d = Math.hypot(ux - x, (M.zgrade['zgrada_' + q][0] == 's' ? 6.25 : 22.25) - z); if (d < naj) { naj = d; b = q } } if (b) { stavi('zgrada_' + b, naUlicu['ulaz_' + b]); pravi(b) } lokali(x, z, q => q.T) }
 else if (lok(gdje)) { const q0 = lok(gdje), [ux, uz] = tacka(q0.T, x, z); stavi(q0.p); stavi('grad', q0.U); praviLok(q0); lokali(ux, uz, q => q == q0 ? null : spoj(q.T, q0.U), q0) }
 else if (gdje.startsWith('ulaz')) { stavi('zgrada_' + k); stavi('grad', uUlaz[k]); pravi(k); H['sobe_' + k] = 1 }
 else if (stan(gdje)) { const q = stan(gdje); stavi(q.paket); stavi('grad', obrni(naUlicu[q.ime])); H['lazni_' + q.ime] = 1; if (VR_[q.ulaz].k > .002) { stavi('zgrada_' + q.k, q.T); praviStan(q) } }
 else { stavi('zgrada_' + k); for (const q of SVI) if (uHodniku(q)) { stavi(q.paket, obrni(q.T)); praviStan(q) } }
 for (const p of [...v]) if (!sada[p]) v.delete(p); for (const p in sada) if (SV.paket[p]) v.add(p);
 function praviStan(q) { H['vrata_' + q.vrata] = H['stan_iza_' + q.ime] = H['hodnik_' + q.ime] = 1 }
 function praviLok(q) { H['lazni_' + q.ime] = H['sobe_' + q.ime] = H['vrata_' + q.ime] = H[`vrata_${q.ime}_2`] = 1 }
 /** Prave unutrasnjosti iza izloga, dok su dovoljno blizu da se vide. */ function lokali(ux, uz, T, bez) { for (const q of LOK) if (q != bez && Math.hypot(Math.max(q.x[0] - ux, 0, ux - q.x[1]), q.z - uz) < DALEKO) { stavi(q.p, T(q)); praviLok(q) } }
 function pravi(q) { H['lazni_' + q] = H['vrata_zgrada_' + q] = H[`vrata_zgrada_${q}_2`] = 1 }
}
/** Preseli lika i kameru preko praga. */
function predji(ja, kam, T, soba, n) {
 const h = ja.h, okr = q => { const [x, z] = tacka({r: T.r, x: 0, z: 0}, q.x, q.z); q.x = x; q.z = z }, l = LIK[ja.ime]; [h.x, h.z] = tacka(T, h.x, h.z); const w = {x: h.vx, z: h.vz}; okr(w); h.vx = w.x; h.vz = w.z; h.ry += T.r; h.zelja_ry += T.r; for (const s of 'lr') { okr(h.dn[s]); if (h.st[s].T) for (const q of h.st[s].T) { [q.x, q.z] = tacka(T, q.x, q.z); q.y += T.y } }
 kam.yaw += T.r; kam.so = null; if (kam.c) { [kam.c.x, kam.c.z] = tacka(T, kam.c.x, kam.c.z); kam.c.y += T.y } if (n != null) S_.n = n; ja.soba = soba; gdje = okvir(soba); px = h.x; pz = h.z; zad = soba; pomjeriKosu(l, q => { [q.x, q.z] = tacka(T, q.x, q.z); q.y += T.y }, okr);
}
/** Poziva se poslije svakog pomjeranja lika. Vraca sobu u kojoj je. */
export function korak(ja, kam, dt) {
 if (!spreman) return ja.soba; const h = ja.h; if (/sjedi|lezi/.test(ja.stanje)) { gdje = okvir(ja.soba); px = h.x; pz = h.z; zad = ja.soba; postavi(h.x, h.z); return ja.soba } const g = okvir(ja.soba); if (g != gdje && Math.hypot(h.x - px, h.z - pz) < .4) ja.soba = zad; /* na samom pragu soba nije odredjena: dio svijeta mijenja samo prelaz ispod */ else if (g != gdje) { gdje = g; px = h.x; if (stan(g)) S_.n = stan(g).sprat }
 const x = h.x, z = h.z, k = zgrada(gdje);
 if (gdje == 'ulica') { for (const q of 'abc') { const [a, b] = tacka(uUlaz[q], x, z); if (b < FZ - .12 && b > FZ - 1.5 && Math.abs(a - U[q].u) < 1.1) { predji(ja, kam, uUlaz[q], 'ulaz_' + q); break } } if (gdje == 'ulica') for (const q of LOK) { const [a, b] = tacka(q.U, x, z); if (b < q.fz - .12 && b > q.fz - 1.5 && Math.abs(a - q.v) < q.pol + .1) { predji(ja, kam, q.U, q.p); break } } }
 else if (lok(gdje)) { if (z > lok(gdje).fz - .07) predji(ja, kam, naUlicu[gdje], 'ulica') }
 else if (gdje.startsWith('ulaz')) { if (z > FZ - .07) predji(ja, kam, naUlicu[gdje], 'ulica'); else if (z < U[k].zl + .02 && x < U[k].xm && px >= U[k].xm) predji(ja, kam, naSprat(k), `sprat_${k}_st`, 1) }
 else if (stan(gdje)) { const q = stan(gdje); if (z < q.st[1] + .10) predji(ja, kam, obrni(q.T), 'sprat_' + q.k, q.sprat) }
 else { const m = P[k].xm, d = P[k].dig; const q = z > 80.16 && SVI.find(q => uHodniku(q) && Math.abs(x - q.hod[0]) < .8); if (q) predji(ja, kam, q.T, q.kuh);
  else if (z < P[k].zl + .02) { if (x < m && px >= m) predji(ja, kam, {r: 0, x: 0, y: -d, z: 0}, ja.soba, S_.n + 1); else if (x > m && px <= m) S_.n > 1 ? predji(ja, kam, {r: 0, x: 0, y: d, z: 0}, ja.soba, S_.n - 1) : predji(ja, kam, obrni(naSprat(k)), 'ulaz_' + k) } }
 px = h.x; pz = h.z; zad = ja.soba; vozi(ja, kam, dt); postavi(h.x, h.z); return ja.soba;
}
/** Vrata vide i onoga ko im prilazi sa druge strane praga. */
export function prilaze(L) {
 if (!spreman) return L; const O = [...L], dodaj = (h, T) => { const [x, z] = tacka(T, h.x, h.z), [vx, vz] = tacka({r: T.r, x: 0, z: 0}, h.vx, h.vz); O.push({x, z, vx, vz}) };
 for (const h of L) { if (gdje == 'ulica') { for (const k of 'abc') dodaj(h, uUlaz[k]); for (const q of LOK) dodaj(h, q.U) } else if (stan(gdje)) dodaj(h, obrni(stan(gdje).T)); else for (const q of SVI) if (uHodniku(q)) dodaj(h, q.T) }
 for (const n in M.vrata) if (/^sprat_._\d/.test(n)) VR_[n].zakljucana = !SVI.some(q => q.vrata == n && (uHodniku(q) || gdje == q.ime)); return O;
}
/** Prepreke koje zavise od sprata i visine: stepenice iznad zadnjeg sprata, prostor ispod kraka u ulazu, vrata zgrade gledana sa ulice. */
export function dodatne(ja) {
 if (!spreman) return []; const k = zgrada(gdje), h = ja.h, L = []; if (gdje == 'ulica') { for (const q of 'abc') if (VR_['ulaz_' + q].k < .5) { const s = M.zgrade['zgrada_' + q][0] == 's', ux = M.pogled['ulaz_' + q][1]; L.push([ux - 1.1, s ? 5.9 : 22.25, ux + 1.1, s ? 6.25 : 22.6, 2.4]) } for (const q of LOK) if (VR_[q.p].k < .5) L.push([q.u - q.pol - .1, q.st == 's' ? q.z - .35 : q.z, q.u + q.pol + .1, q.st == 's' ? q.z : q.z + .35, 2.4]) }
 else if (gdje.startsWith('ulaz')) { const q = U[k]; if (!(h.x > q.xm - .3 && h.z < q.zl + .3 && gore(h))) L.push([q.sx[0], q.zb, q.xm, q.zl + .9, 1.6]) } else if (k) { const q = P[k]; if (S_.n >= q.spratova) L.push([q.xm, q.zs - .45, q.sx[1], q.zs - .30, 1.0]) } return L;
}
const gore = h => h.x > U[zgrada(gdje)].xm - .02 || px >= U[zgrada(gdje)].xm;

// ---- lift: vrata se sama otvore kad im pridjes, a sprat se bira u kabini
const uKabini = (k, h) => { const b = M.sobe[`${gdje.slice(0, 5) == 'ulaz_' ? 'ulaz' : 'sprat'}_${k}_kab`]; return b && h.x > b[0] && h.x < b[2] && h.z > b[1] && h.z < b[3] - .05 };
export function liftMoze(ja) {
 const k = zgrada(ja.soba || ''); if (!spreman || !LIFTOVI[k] || !uKabini(k, ja.h) || lift.faza) return null; const sad = gdje.startsWith('ulaz') ? 0 : S_.n;
 return Array.from({length: P[k].spratova + 1}, (_, i) => i).filter(i => i != sad).map(i => ({tekst: i ? `${i}. sprat` : 'Prizemlje', radi: () => { Object.assign(lift, {k, cilj: i, faza: 'zatvara', t: 0, sad}) }}));
}
function vozi(ja, kam, dt) {
 for (const k in LIFTOVI) { const [a, b] = LIFTOVI[k], n = gdje == 'ulaz_' + k ? a : gdje == 'sprat_' + k ? b : null; for (const q of [a, b]) VR_[q].zakljucana = lift.faza != '' && lift.faza != 'otvara' }
 if (!lift.faza) return; lift.t += dt; const [a, b, T] = LIFTOVI[lift.k];
 if (lift.faza == 'zatvara' && VR_[a].k < .01 && VR_[b].k < .01 && lift.t > .5) { lift.faza = 'vozi'; lift.t = 0; lift.traje = 1.6 + 1.5 * Math.abs(lift.cilj - lift.sad); Z.sitno('klik', {vrsta: 'sucelje'}) }
 else if (lift.faza == 'vozi' && lift.t > lift.traje) { if (lift.cilj && !lift.sad) predji(ja, kam, T, `sprat_${lift.k}_kab`, lift.cilj); else if (!lift.cilj) predji(ja, kam, obrni(T), `ulaz_${lift.k}_kab`, 1); else S_.n = lift.cilj; lift.faza = 'otvara'; lift.t = 0; const v = VR_[lift.cilj ? b : a]; v.zakljucana = false }
 else if (lift.faza == 'otvara' && lift.t > .6) lift.faza = '';
}

// ---- ormari, frizider, sanducici: krilo se otvara i zatvara kao rukom, sa zaletom i smirivanjem. Ko i kada to poziva odredice se kasnije.
const krila = {}; export const otvori = (ime, da = true) => { (krila[ime] ??= {u: 0}).cilj = da ? 1 : 0 };
export const otvorenost = dt => { const O = {}; for (const n in krila) { const q = krila[n]; q.u = clamp(q.u + Math.sign(q.cilj - q.u) * Math.min(dt / .75, Math.abs(q.cilj - q.u))); if (!q.u && !q.cilj) { delete krila[n]; continue } O[n] = q.u * q.u * (3 - 2 * q.u) } return O };
window.PROSTOR = {otvori, S_, lift, get gdje() { return gdje }, VR_};
