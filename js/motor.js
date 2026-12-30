// Srce igre: likovi, sobe i pokreti crtaju se uzivo, onoliko puta u sekundi koliko graficka stigne.
import * as F from '/w/pogon/gluma.js';
import * as K from '/w/pogon/jezgro.js';
import * as SV from '/w/pogon/svijet.js';
import * as X from '/w/pogon/rekviziti.js';
import * as A from '/w/pogon/radnje.js';
import {_karta} from '/w/pogon/cvrsto.js';
import {pod, postaviRampe} from '/w/pogon/poza.js';
export {F, K, SV, X, A, pod};
const {THREE, V, S, MJ, mix, clamp, hs, PI, scene, cam} = K, Qt = () => new THREE.Quaternion();
export const LIK = F.LIK, M = SV.M; postaviRampe(M.rampe || []);

// ---- presjek: sto je izmedju kamere i Mame u sobi ne crta se, kao kucica bez jednog zida. Uvijek su tri ravni (kad ne trebaju, daleko su), da se materijali ne prave ponovo.
const CRNA = new THREE.ShaderMaterial({side: 2, vertexShader: 'void main(){gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}', fragmentShader: 'void main(){gl_FragColor=vec4(.012,.011,.010,1.);}'});
const VID_ = new THREE.Frustum(), MVP_ = new THREE.Matrix4(); export const PRESJEK = {L: null}; const RAVNI = [0, 1, 2].map(() => new THREE.Plane(new THREE.Vector3(0, 1, 0), 1e5)); K.r.clippingPlanes = RAVNI;
// crno oko odsjecene sobe (inace bi se na ivici vidjelo nebo i trava). Vlastiti sejder, pa ga ravni ne sijeku.
const CRNO = [0, 1, 2, 3, 4, 5, 6, 7].map(() => { const m = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), CRNA); m.visible = false; m.frustumCulled = false; scene.add(m); return m });
const isjeci = P => { RAVNI.forEach((q, i) => P?.L[i] ? q.copy(P.L[i]) : q.set(new THREE.Vector3(0, 1, 0), 1e5)); CRNO.forEach((m, i) => { const c = P?.C[i]; m.visible = !!c; if (c) { m.position.set(...c.p); m.rotation.set(...c.r); m.scale.set(c.s[0], c.s[1], 1); m.updateMatrixWorld(true) } }) };

// ---- kosa: opruga koja prati glavu, racuna se stvarnim vremenom
const KOSA = new Map();
export const zaboraviKosu = () => KOSA.clear();
/** Lik je presao u drugi dio svijeta: kosa ide sa njim, bez trzaja. */ export const pomjeriKosu = (l, tacka, smjer) => { const N = KOSA.get(l); for (const p in N) { tacka(N[p].x); tacka(N[p].T); smjer(N[p].v) } };
function njihaj(l, dt) {
 if (!l.kosa?.length || !l.g.visible) return; const O = F.cvorovi(l), PR = F.pramenovi(l), N = KOSA.get(l) || {}, R = {}, n = Math.max(1, Math.ceil(dt * 90)), h = dt / n;
 for (const p in PR) {
  if (!O[p]) continue; const [P, T, d] = O[p], [du, w, z] = PR[p]; let a = N[p]; if (!a || a.T.distanceTo(T) > .5) a = N[p] = {x: T.clone(), v: V(), T: T.clone()};
  const vt = T.clone().sub(a.T).multiplyScalar(.55 / Math.max(dt, 1e-3)); for (let m = 1; m <= n; m++) { const c = a.T.clone().lerp(T, m / n).sub(a.x); a.v.addScaledVector(c, w * w * h).addScaledVector(a.v.clone().sub(vt), -2 * z * w * h); a.x.addScaledVector(a.v, h) }
  const e = a.x.clone().sub(T), u = e.dot(O.f); if (du > .2 && u > 0) e.addScaledVector(O.f, -.85 * u); if (e.length() > .42 * du) e.setLength(.42 * du); a.x.copy(T).add(e); a.T.copy(T); R[p] = Qt().setFromUnitVectors(d, a.x.clone().sub(P).normalize());
 } KOSA.set(l, N); l._njih = R;
}

// ---- jedna slika. s: {sc, t, dt, soba, doba, svj, vrata, ormari, kamera: fn(LIK) ili null (tada snima po planu scene)}
export const mjere = {ms: 16, slika: 0}; let oko = null;
export function slika(s) {
 const {sc, t, dt, soba, doba} = s; F.obuci(sc);
 const vid = s.vidi || Object.keys(sc.vrata || {}); SV.vidljivo(soba, vid, sc.auto); SV.svjetlo(soba, doba, s.svj || {}); if (s.sat != null) SV.sat(soba, s.sat, 0);
 const G = K.post; G.dim.value = SV.VAN(soba) ? 0 : .20 * (s.dim || 0); if (G.dim.value > .002) { const L_ = SV.lampa, u_ = L_.intensity > 0; G.dimT.value = t; G.dimL.value.set(L_.position.x, L_.position.y, L_.position.z, u_ ? 1.5 : .25); G.dimB.value.setRGB(...(u_ ? [.34, .325, .30] : [.30, .31, .32])).multiplyScalar((doba == 'noc' && !u_ ? .25 : 1) / SV.ekspozicija.osnova) } else G.dim.value = 0;
 for (const n in SV.M.vrata) SV.vrata(n, s.vrata?.[n] || 0); for (const n in SV.M.ormari) SV.ormar(n, s.ormari?.[n] || 0);
 const vani = SV.VAN(soba), upal = SV.lampa.intensity > 0;
 const au = F.autoSad(sc, t); SV.kola(au); let c = null; if (!s.kamera) c = F.snimaj(sc, t, s.kadar);
 const v = F.glumi(sc, t); for (const n of v) njihaj(LIK[n], dt); F.sveRuke(sc, t, v);
 F.sAutom(au, v); for (const n of v) LIK[n].sfere();
 if (s.kamera) s.kamera(LIK); else { const o = c?.likovi?.length && !c.fokus && LIK[c.ostro || c.likovi[0]]; if (o?.g.visible) G.focus.value = Math.max(.2, cam.position.distanceTo(o.gdje('head').add(V(0, .06 * o.g.scale.x, 0))) - .07) }
 const mrak = !vani && doba == 'noc' && !upal; { const z_ = SV.ekspozicija.osnova; oko = !s.kamera || s.rez || oko == null ? z_ : oko * Math.exp(Math.log(z_ / oko) * (1 - Math.exp(-dt * 4.5))) } G.exp.value = oko * (s.svjetlina ?? 1) * (mrak ? c?.tip == 'stvar' ? c.cilj?.[1] < .4 ? 2.1 : 1.5 : c?.tip == 'siroko' ? 1.1 : 1.3 : soba == 'iza_kuce' || sc.sjena ? 1.55 : 1);
 F.svjetlaLika(LIK[s.glavni || c?.ostro || c?.likovi?.[0] || v[0]], s.svj?.popuna != null ? {...sc, soba, doba, popuna: s.svj.popuna} : {...sc, soba, doba}, c?._svj || [1, 1], mrak && c?.tip == 'stvar' && c.cilj); if (s.kamera) { SV.kljuc.intensity *= .55; SV.obris.intensity *= .6 }
 const tv = SV.mat.ekran; if (tv) { const f = .55 + .45 * hs(Math.floor(t * 1.7)) * hs(Math.floor(t * .6) + 9); tv.emissive ??= new THREE.Color(); tv.emissive.setRGB(.35 * f, .50 * f, .75 * f); tv.emissiveIntensity = s.tv ? 1.6 : 0 }
 G.fade.value = clamp(s.zatamni ?? 1); G.seed.value = (t * 7.13) % 10; SV.odrazi(s.vrata || {}); SV.sjenke.n = s.rez ? 0 : SV.sjenke.n + 1; if (s.kamera && PRESJEK.L) { // ogledala se nacrtaju prije nego sto se zid odsijece, inace bi se u njima vidjela rupa
  VID_.setFromProjectionMatrix(MVP_.multiplyMatrices(cam.projectionMatrix, cam.matrixWorldInverse)); for (const [g] of SV.ogledala) if (g.visible) { if (VID_.intersectsObject(g)) g.onBeforeRender(K.r, scene, cam); g._stoji = 1 } isjeci(PRESJEK); K.crtaj(); isjeci(); for (const [g] of SV.ogledala) g._stoji = 0 } else K.crtaj(); mjere.slika++; return c;
}
/** Unaprijed izracuna tvrde oblike soba, da igra ne zastane kad se prvi put udje. */
export const pripremiSobe = L => { for (const s of L) _karta(s) };
