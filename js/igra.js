// Zivot: ulaz, unos, dan koji tece, ukucani po rasporedu, radnje i razgovori. Crtanje je u motor.js, pravila u stanje.js, a spiskovi u podaci.js.
import {F, K, SV, M, LIK, slika, pripremiSobe} from './motor.js';
import * as MP from './mapa.js'; import * as Z from './zvuk.js'; import * as U from './hud.js'; import * as S from './stanje.js'; import * as VO from './vodic.js';
import {Zivi, vrata, zatvorene, ispred, mjesto} from './zivot.js'; import {Kamera, svaKrila} from './kamera.js';
import * as PR from './prostor.js'; import {SMEROVI, UCENJE} from './podaci.js'; import {TEME} from './razgovori.js';
const {clamp} = K, GRAD = SV.GRAD /* otvoreno sa ?grad: setnja gradom, bez dana koji tece i bez cuvanja */, DOM = GRAD ? 'grad' : 'kuca', KLJUC = 'zivot_igra', LJUDI = GRAD ? ['ucenik', 'ucenica'] : ['ucenik', 'ucenica', 'mama', 'tata', 'baka', 'komsija', 'komsinica', 'prodavacica'];
const podesavanja = {slika: 1600, glasnoca: .8, muzika: .35, mis: 1, ...JSON.parse(localStorage.getItem('zivot_podesavanja') || '{}')};
export const W = window.W = {s: null, t: 50, rezim: 'meni', soba: 'spavaca', doba: 'jutro', rez: 1, tv: 0, vodi: 0};
const Zi = W.zivi = {}, kam = new Kamera(); for (const n of LJUDI) Zi[n] = new Zivi(n); let ja = Zi.ucenik;
const ceka = ms => new Promise(r => setTimeout(r, ms)), crt = n => n == 'iza_kuce' ? 'dvoriste' : GRAD ? PR.crt(n) : n, kod = () => Object.values(Zi).filter(z => z.tu && z !== ja), daljina = z => Math.hypot(z.x - ja.x, z.z - ja.z);
const ljudiOko = z => Object.values(Zi).filter(q => q !== z && q.tu && /stoji|hoda/.test(q.stanje) && Math.abs(q.x - z.x) < 2.5 && Math.abs(q.z - z.z) < 2.5).map(q => ({x: q.x, z: q.z, r: .19}));

// ---- unos
const TIP = {}, SMER = {KeyW: [0, 1], KeyS: [0, -1], KeyA: [-1, 0], KeyD: [1, 0], ArrowUp: [0, 1], ArrowDown: [0, -1]}, platno = K.r.domElement, pustiMis = () => document.pointerLockElement && document.exitPointerLock(); let MOZE = [], vuce = false;
addEventListener('keydown', e => {
  if (e.target.matches?.('input')) return; /* pise ime */ if (/^(Tab|Space|Arrow)/.test(e.code)) e.preventDefault(); if (e.repeat) return; TIP[e.code] = 1; Z.budi(); const br = /^Digit([1-9])$/.exec(e.code);
  if (br && U.izbor.uzmi) return U.izbor.uzmi(br[1] - 1); if (W.rezim == 'titl' && /Space|KeyE|KeyX/.test(e.code)) { W.dalje?.(); return } if (W.rezim != 'slobodno') return;
  if (e.code == 'KeyE') radnja(0); else if (br) radnja(br[1] - 1); else if (e.code == 'Tab') U.panel(); else if (e.code == 'KeyR') W.vodi++; else if (e.code == 'Escape') pauza();
});
addEventListener('keyup', e => { delete TIP[e.code] }); addEventListener('blur', () => { for (const k in TIP) delete TIP[k] });
platno.addEventListener('click', () => { Z.budi(); if (W.rezim == 'slobodno' && !document.pointerLockElement) platno.requestPointerLock?.()?.catch?.(() => 0) });
document.addEventListener('pointerlockchange', () => { if (document.pointerLockElement) W.mis = 1; else if (W.mis) { W.mis = 0; if (W.rezim == 'slobodno') pauza() } });
addEventListener('mousedown', () => vuce = true); addEventListener('mouseup', () => vuce = false); addEventListener('mousemove', e => { if (W.rezim == 'slobodno' && (document.pointerLockElement || vuce)) kam.mis(clamp(e.movementX, -200, 200), clamp(e.movementY, -200, 200)) });
document.getElementById('hud').addEventListener('click', e => { const d = e.target.closest('.akcije div'); if (d) radnja(+d.dataset.i) });
const radnja = i => { const a = MOZE[i]; if (!a || a.ne || W.rezim != 'slobodno') return; Z.sitno('klik', {vrsta: 'sucelje'}); a.radi() };

// ---- gdje je ko, po satu
function raspored(ime, s) {
  const h = S.sat(s), rad = S.skolski(s), noc = h < 6.3 || h > 22.5;
  if (ime == 'mama') return noc ? 'krevet_lezi' : h < 8 ? 'sporet' : h < 11 ? 'sudopera' : h < 14 ? 'klupa' : h < 16 ? 'radna_ploca' : h < 18 ? 'ispred' : h < 20 ? 'sporet' : 'ugaona_prozor';
  if (ime == 'tata') return noc ? 'krevet_lezi2' : h < 7.3 ? 'stolica1' : rad && h < 16 ? null : h < 18.5 ? 'ispred_kolibe' : h < 20 ? 'stolica1' : 'ugaona_tv';
  if (ime == 'komsija') return h > 16 && h < 18.5 ? 'kapija' : null; if (ime == 'komsinica') return h > 10 && h < 12.5 ? 'klupa2' : null;
  if (ime == 'baka') return h < 7 || h > 21 ? null : h < 12 ? 'baka_sporet' : h < 17 ? 'baka_stolica1' : 'baka_otomana'; if (ime == 'prodavacica') return h > 7 && h < 20 ? 'iza_kase' : null; return null;
}
const vani = so => MP.vani(so) && MP.paket(so) == DOM;
function poRasporedu(odmah) {
  if (GRAD) return; const s = W.s, pk = MP.paket(W.soba); for (const n of LJUDI) {
    const z = Zi[n]; if (z === ja || W.sa == n) continue; const mj = raspored(n, s); if (!mj) { if (z.tu && (odmah || !vidi(z))) z.nestani(); continue }
    if (z.tu && z.zeli == mj) continue; z.zeli = mj; if (odmah || !z.tu || MP.paket(mjesto(mj).soba) != pk || pk != DOM) z.stavi(mj, W.t); else z.idiNa(mj, W.t, ljudiOko(z)); z.tr.spava = mjesto(mj).tip == 'lezi' ? [[-1e9, 1e9]] : [];
  }
  W.tv = Zi.tata.tu && Zi.tata.mj == 'ugaona_tv' && Zi.tata.miran;
}
const vidi = z => z.soba == W.soba || daljina(z) < 9;
/** Napolju po hladnom svi nose jaknu, a u kuci je skinu. */
const obuci = () => { if (GRAD) return; for (const n of ['ucenik', 'ucenica', 'mama', 'tata', 'komsija', 'komsinica']) if (Zi[n].tu) Zi[n].obuci(MP.vani(Zi[n].soba || W.soba) && S.sat(W.s) < 10 ? 'napolju' : '') };

// ---- radnje: sta moze tu gdje stoji
const kraj = n => { const [x, z] = ispred(n); return mjesto(n).soba == ja.soba && Math.hypot(x - ja.x, z - ja.z) < 1.15 };
function sadaMoze() {
  const s = W.s, d = s.danas, h = S.sat(s), L = []; if (ja.red.length) return ['', []]; if (GRAD) return gradMoze();
  const lik = kod().filter(z => z.soba == ja.soba && !z.tr.spava.length && daljina(z) < 1.7).sort((a, b) => daljina(a) - daljina(b))[0]; if (lik && TEME[lik.ime]) L.push({tekst: `Pričaj ${{mama: 'sa mamom', tata: 'sa tatom', baka: 'sa bakom', komsija: 'sa komšijom', komsinica: 'sa komšinicom', prodavacica: 'sa prodavačicom'}[lik.ime]}`, radi: () => razgovor(lik)});
  if (kraj('kapija')) { if (S.skolski(s) && !d.skola && h < 12) L.push({tekst: 'Idi u školu', uz: 'do 14 h', radi: skola}); L.push({tekst: 'Idi u prodavnicu', uz: '15 min', ne: h < 7 || h > 19.5 ? 'zatvoreno je' : null, radi: () => put('prod_ulaz', 15, 'Prodavnica')}, {tekst: 'Idi kod bake', uz: '25 min', ne: h < 7 || h > 20 ? 'baka spava' : null, radi: () => put('baka_kapija', 25, 'Kod bake')}) }
  if (/^prod_isp|^baka_dvor/.test(ja.soba)) L.push({tekst: 'Idi kući', uz: '20 min', radi: () => put('kapija', 20, 'Kod kuće')});
  if (kraj('kasa')) L.push({tekst: 'Kupi užinu', uz: '180 din', ne: s.novac < 180 ? 'nemaš dovoljno' : null, radi: () => posao('', 5, {novac: -180, sitost: 22, volja: 3}, 'Kifla i jogurt')}, {tekst: 'Kupi mami kafu', uz: '320 din', ne: s.novac < 320 ? 'nemaš dovoljno' : null, radi: () => posao('', 5, {novac: -320, roditelji: 7}, 'Mama nije tražila. Baš zato će joj značiti')});
  for (const n of ['stolica2', 'stolica3', 'stolica4']) if (kraj(n)) { L.push({tekst: 'Uči', ne: s.energija < 12 ? 'ne vidiš slova od umora' : null, radi: () => uci(n)}); if (h < 11 && !d.jeo) L.push({tekst: 'Doručkuj', uz: '20 min', radi: () => { d.jeo = 1; posao(n, 20, {sitost: 42, volja: 3}, 'Hleb, kajmak i čaj') }}); break }
  if (kraj('frizider')) L.push({tekst: 'Uzmi nešto da jedeš', uz: '10 min', ne: s.sitost > 88 ? 'ne staje više' : null, radi: () => { if (h < 11) d.jeo = 1; posao('', 10, {sitost: 28}, 'Ostalo je od juče, i to je najbolje') }});
  if (kraj('ugaona_kraj')) L.push({tekst: 'Gledaj televiziju', uz: '1 sat', radi: () => posao('ugaona_kraj', 60, {volja: 9, energija: 3})}); if (kraj('tus')) L.push({tekst: 'Istuširaj se', uz: '15 min', ne: d.tus ? rod('već si [čist|čista]') : null, radi: () => { d.tus = 1; posao('', 15, {volja: 7, zdravlje: 2}) }});
  if (kraj('ispred_kolibe')) L.push({tekst: 'Pomozi oko krava', uz: '1 sat', ne: d.pomogao ? 'danas je urađeno' : h < 13 ? 'tek popodne' : s.energija < 15 ? 'jedva stojiš' : null, radi: () => { d.pomogao = 1; posao('', 60, {roditelji: 8, energija: -10, zdravlje: 2}, 'Tata nije rekao ništa. To mu je pohvala') }});
  if (kraj('klupa')) L.push({tekst: 'Sedi malo na klupu', uz: '20 min', radi: () => posao('klupa', 20, {volja: 6, energija: 2})}); if (kraj('krevetic1')) L.push({tekst: h > 20 || h < 5 ? 'Idi na spavanje' : 'Lezi i odmori', uz: h > 20 || h < 5 ? 'do jutra' : '1 sat', radi: h > 20 || h < 5 ? spavanje : () => posao('krevetic1_lezi', 60, {energija: 12, volja: 2})});
  return [L.length ? lik ? {mama: 'Mama', tata: 'Tata', baka: 'Baka', komsija: 'Komšija', komsinica: 'Komšinica', prodavacica: 'Prodavačica'}[lik.ime] : 'Možeš' : '', L.slice(0, 5)];
}
/** [ucenik|ucenica] u tekstu: uzme se ono sto odgovara liku. {ime}: ime koje je igrac upisao, onako kako se neko zove. */
const rod = t => t.replace(/\{ime\}/g, () => S.zovi(W.s.ime, W.s.lik)).replace(/\[([^|\]]*)\|([^\]]*)\]/g, (_, a, b) => W.s?.lik == 'ucenica' ? b : a);
const nastavi = () => { W.rezim = 'slobodno'; W.rez = 1; sacuvaj() };
/** Sjedne ili legne ako treba, ekran potamni, vrijeme prodje i ispise se sta se promijenilo. */
async function posao(mj, min, o, rec = '') {
  W.rezim = 'prelaz'; U.akcije('', []); if (mj) { let ok = 0; ja.idiNa(mj, W.t, ljudiOko(ja), () => ok = 1); for (let i = 0; i < 160 && !ok; i++) await ceka(50); await ceka(900) }
  await U.zamraci(true, 420); S.prolaz(W.s, min); const L = S.primeni(W.s, o); poRasporedu(1); W.rez = 1; await ceka(350); await U.zamraci(false, 420); U.uticaj(L, rec); nastavi();
}
function uci(mj) {
  const s = W.s; W.rezim = 'izbor'; pustiMis(); U.izbor('Kako ćeš da učiš?', [...UCENJE.map(q => ({...q, ne: s.energija < -q.energija ? 'nemaš snage za to' : null})), {tekst: 'Ipak ne sad'}], q => { if (!q.id) return nastavi(); s.danas.ucio = 1; posao(mj, q.min, {znanje: +S.koliko(s, q.znanje).toFixed(1), energija: q.energija, volja: q.volja}, s.energija < 30 ? 'Čitaš isti red treći put' : s.sitost < 20 ? 'Stomak ti je glasniji od knjige' : '') });
}
async function put(mj, min, ime) { W.rezim = 'prelaz'; U.akcije('', []); await U.zamraci(true, 420, ime); S.prolaz(W.s, min); ja.stavi(mj, W.t); W.soba = ja.soba; poRasporedu(1); obuci(); kam.iza(ja.h.ry); W.rez = 1; await ceka(700); await U.zamraci(false, 420); U.dolazak(ime); nastavi() }
async function skola() {
  const s = W.s; W.rezim = 'prelaz'; U.akcije('', []); await U.zamraci(true, 500, 'Autobus, pa sedam časova'); const r = S.skola(s); ja.stavi('kapija', W.t); poRasporedu(1); kam.iza(ja.h.ry + Math.PI); await ceka(1500); W.rez = 1; await U.zamraci(false, 500); U.dolazak('Kod kuće', 'škola je gotova');
  if (r.zakasnio) U.poruka(rod('[Zakasnio|Zakasnila] si. Upisan je izostanak'), 'minus'); if (r.ocena) U.poruka(`Kontrolni: ${r.ocena}`, r.ocena > 3 ? 'plus' : r.ocena < 3 ? 'minus' : 'vazno'); nastavi();
}
async function spavanje() {
  W.rezim = 'prelaz'; U.akcije('', []); let ok = 0; ja.idiNa('krevetic1_lezi', W.t, ljudiOko(ja), () => ok = 1); for (let i = 0; i < 160 && !ok; i++) await ceka(50); await ceka(1200); await U.zamraci(true, 700, 'Laku noć'); const r = S.spavaj(W.s); poRasporedu(1); W.doba = S.doba(W.s); await ceka(1200); ja.stavi('krevetic1_uz', W.t); kam.iza(ja.h.ry); W.rez = 1; await U.zamraci(false, 700); U.dolazak(S.DANI[S.danU(W.s)], `${W.s.dan}. dan`); if (r.bez) U.poruka('Zvali su iz škole. Juče te nije bilo', 'minus'); if (r.dzeparac) U.poruka(`Džeparac: +${r.dzeparac} din`, 'plus'); nastavi();
}

// ---- razgovor: tema, odgovor, i sta ostane poslije njega
const usta = (z, t0, T) => { const n = Math.ceil(T * 30) + 2, viz = {jawOpen: Array.from({length: n}, (_, i) => i > n - 6 ? 0 : .05 + .17 * Math.abs(Math.sin(i * .37 + Math.sin(i * .11) * 2)))}; z.tr.govor.push({t0, t1: t0 + T, viz, gest: 'mirno'}); if (z.tr.govor.length > 6) z.tr.govor.shift() };
async function reci(ko, tekst) { tekst = rod(tekst); const z = Zi[ko], T = 1.1 + tekst.length * .055; W.rezim = 'titl'; U.titl({ko, tekst}, W.s.ime); usta(z, W.t + .1, T); await new Promise(r => { const q = setTimeout(r, T * 1000 + 700); W.dalje = () => { clearTimeout(q); r() } }); W.dalje = null; U.titl(null) }
async function razgovor(z) {
  obuci();
  const s = W.s; W.rezim = 'prelaz'; U.akcije('', []); pustiMis(); W.sa = z.ime; if (/stoji/.test(z.stanje)) z.idiDo(z.x, z.z, Math.atan2(ja.x - z.x, ja.z - z.z), W.t); z.gledaj({lik: ja.ime}, W.t); ja.gledaj({lik: z.ime}, W.t); ja.h.idi(ja.x, ja.z, Math.atan2(z.x - ja.x, z.z - ja.z)); await ceka(500);
  for (const [ko, t] of TEME[z.ime].pozdrav(s)) await reci(ko || ja.ime, t);
  for (;;) { const L = TEME[z.ime].teme.filter(q => !s.danas[q.id] && (!q.ako || q.ako(s))); W.rezim = 'izbor'; const q = await new Promise(r => U.izbor('', [...L, {tekst: 'Završi razgovor'}], r)); if (!q.id) break; s.danas[q.id] = 1; for (const [ko, t] of q.red) await reci(ko || ja.ime, t); S.prolaz(s, 8); U.uticaj(S.primeni(s, q.e || {})) }
  W.sa = null; z.gledaj(null, W.t); if (z.stanje == 'stoji') z.zeli = null; nastavi();
}

// ---- cuvanje i meni
const sacuvaj = () => GRAD || localStorage.setItem(KLJUC, JSON.stringify({s: W.s, mj: [ja.x, ja.z, ja.h.ry, ja.soba]})), ima = () => { try { return JSON.parse(localStorage.getItem(KLJUC)) } catch { return null } };
function udji(s, mj) { W.s = s; s.ime ||= S.IMENA[s.lik]; ja = Zi[s.lik]; for (const n of ['ucenik', 'ucenica']) if (Zi[n] !== ja) Zi[n].nestani(); if (mj) ja.staniNa(...mj); else ja.stavi('krevetic1_uz', W.t); W.soba = ja.soba; W.doba = S.doba(s); ja.h.nakorak = (_, v) => Z.sitno(MP.vani(W.soba) ? 'korak_vani' : 'korak', {jac: clamp(.16 + v * .16, .1, .5)}); poRasporedu(1); kam.iza(ja.h.ry); W.rez = 1; U.meni(null); U.zamraci(false, 700); W.rezim = 'slobodno'; hudT = 0; Z.budi() }
function novaIgra(lik = 'ucenik', ime = '') {
  const polje = () => document.getElementById('ime'), dalje = () => smer(lik, S.cistoIme(polje().value) || S.IMENA[lik]);
  U.meni('Ko si ti?', `<div class=likovi>${[['ucenik', 'Muško'], ['ucenica', 'Žensko']].map(([k, n]) => `<button data-lik="${k}"><img src="/w/likovi/${k}.jpg" alt=""><span>${n}</span></button>`).join('')}</div><label class=ime>Ime<input id=ime maxlength=16 autocomplete=off spellcheck=false></label>`, [['Dalje', dalje], ['Nazad', pocetak]]);
  const L = [...document.querySelectorAll('[data-lik]')], izaberi = k => { lik = k; for (const b of L) b.classList.toggle('on', b.dataset.lik == k); polje().placeholder = S.IMENA[k] }; for (const b of L) b.onclick = () => { Z.sitno('klik', {vrsta: 'sucelje'}); izaberi(b.dataset.lik); polje().focus() }; polje().value = ime; polje().onkeydown = e => { if (e.key == 'Enter') dalje() }; izaberi(lik); polje().focus();
}
const smer = (lik, ime) => U.meni('Koji je tvoj smer?', '<p>Od smera zavisi koliko moraš da učiš i na koje fakultete možeš posle.</p>', [...Object.entries(SMEROVI).map(([k, q]) => [`${q.ime}<br><small>${q.opis}</small>`, () => { udji(S.novo(lik, k, ime)); sacuvaj(); U.dolazak('Ponedeljak', 'autobus za školu ide do osam') }]), ['Nazad', () => novaIgra(lik, ime)]]);
function pocetak() { if (GRAD) return gradMeni(); const q = ima(); W.rezim = 'meni'; U.meni('Život', '<p>Selo, škola, fakultet, prvi stan i prvi posao. Biraš ti.</p>', [...(q ? [['Nastavi', () => udji(q.s, q.mj)]] : []), ['Nova igra', () => novaIgra()], ['Prošetaj gradom', () => { location.search = '?grad' }]]) }
function pauza() { sacuvaj(); W.rezim = 'pauza'; pustiMis(); U.panel(false); const V = [1920, 1600, 1280, 960], P = k => { localStorage.setItem('zivot_podesavanja', JSON.stringify(podesavanja)); primeniPod(); pauza() }; U.meni('Pauza', GRAD ? '<p><b>W A S D</b> hodanje, <b>Shift</b> trčanje, miš pogled, <b>E</b> sedi. Ovde biraš i kad gledaš grad.</p>' : '<p><b>W A S D</b> hodanje, <b>Shift</b> trčanje, miš pogled, <b>E</b> i brojevi radnje, <b>Tab</b> kako si i kuda vodi smer, <b>R</b> sledeći zadatak.</p>', [['Nastavi', () => { U.meni(null); W.rezim = 'slobodno' }], ...(GRAD ? gradIzbor(P) : []), [`Slika: ${podesavanja.slika}`, () => { podesavanja.slika = V[(V.indexOf(+podesavanja.slika) + 1) % V.length]; P() }], [`Zvuk: ${Math.round(podesavanja.glasnoca * 100)}%`, () => { podesavanja.glasnoca = podesavanja.glasnoca > .95 ? 0 : +(podesavanja.glasnoca + .2).toFixed(1); P() }], ['Glavni meni', pocetak]]) }
const primeniPod = () => { Z.jacina('sve', +podesavanja.glasnoca); Z.jacina('muzika', podesavanja.muzika * .7); kam.osjet = +podesavanja.mis; K.velicina(+podesavanja.slika) };

// ---- setnja gradom: samo gledanje. Doba dana i godisnje doba biraju se u pauzi
const SET = {doba: 'dan', god: 'leto'}, DOBA_ = {jutro: ['Jutro', 420], dan: ['Dan', 720], vece: ['Veče', 1170], noc: ['Noć', 1400]}, GODINA = {prolece: ['prolece', 5, 0, 'Proleće'], leto: ['leto', 7, 0, 'Leto'], jesen: ['jesen', 10, 0, 'Jesen'], zima: ['zima', 1, .85, 'Zima']};
function gradDoba() { const g = GODINA[SET.god]; SV.godisnje(g[1], g[2], 0); if (W.s) { W.s.min = DOBA_[SET.doba][1]; W.doba = SET.doba; ja.obuci(SET.god == 'zima' || SET.god == 'jesen' ? 'napolju' : '') } W.rez = 1 }
const dalje_ = (o, k) => { const L = Object.keys(o); return L[(L.indexOf(k) + 1) % L.length] };
const gradIzbor = P => [[`Doba dana: ${DOBA_[SET.doba][0]}`, () => { SET.doba = dalje_(DOBA_, SET.doba); gradDoba(); P() }], [`Godišnje doba: ${GODINA[SET.god][3]}`, () => { SET.god = dalje_(GODINA, SET.god); gradDoba(); P() }]];
function setnja(lik = 'ucenik') { document.getElementById('hud').classList.add('setnja'); udji(S.novo(lik, 'racunari')); ja.stavi('ul_sredina', W.t); W.soba = 'ulica'; kam.iza(ja.h.ry); gradDoba(); U.dolazak('Grad', 'za sada samo za razgledanje') }
function gradMeni() { W.rezim = 'meni'; const l = ima()?.s?.lik; U.meni('Grad', '<p>Ulica na kojoj ćeš živeti, studirati i raditi. Još se gradi, pa se za sada samo šeta.</p>', [...(l ? [['Prošetaj', () => setnja(l)]] : [['Prošetaj kao momak', () => setnja('ucenik')], ['Prošetaj kao devojka', () => setnja('ucenica')]]), ['Nazad u selo', () => { location.search = '' }]]) }
function gradMoze() { if (ja.stanje == 'sjedi') return ['', []]; const lf = PR.liftMoze(ja); if (lf) return ['Lift', lf]; const n = Object.keys(M.mjesta).filter(n => /^ul_(klupa|kafic|stajaliste_)/.test(n) && kraj(n)).sort((a, b) => { const p = ispred(a), q = ispred(b); return Math.hypot(p[0] - ja.x, p[1] - ja.z) - Math.hypot(q[0] - ja.x, q[1] - ja.z) })[0]; return n ? ['Možeš', [{tekst: 'Sedi', radi: () => ja.idiNa(n, W.t, ljudiOko(ja))}]] : ['', []] }

// ---- slika i petlja
const lampe = (soba, d) => { if (GRAD) return {dob: GODINA[SET.god][0], bijelo: SET.god == 'zima' ? 1 : 0, obl: SET.god == 'zima' ? .8 : 0, exp: {jutro: 1.35, dan: SET.god == 'zima' ? 1.1 : 1.6, vece: 1.25, noc: 1.25}[SET.doba]}; if (MP.paket(soba) != DOM) return {}; const o = {}, U_ = ['dnevna', 'hodnik', 'kupatilo', 'spavaca']; o.jos = (d == 'vece' ? U_ : d == 'noc' ? ['dnevna'] : ['hodnik', 'kupatilo']).filter(n => n != soba); if (soba == 'spavaca' && d == 'noc') o.lampa = 'nocna'; return o }, UVEK = [[-1e9, 1e9]];
let SC = null, hudT = 0, sporT = 0, zadnja = 0, okoT = 0;
function scena(vid) { const likovi = {}; for (const n of LJUDI) { const z = Zi[n]; if (!z.tu || MP.paket(z.soba) != MP.paket(W.soba)) continue; z.tr.vidljiv = UVEK; likovi[n] = z.tr } const kl = Object.entries(likovi).map(([n, q]) => n + (q.odj || '')).join(); /* nov predmet kad se neko pojavi ili presvuce: po tome crtanje zna da ga ponovo obuce */ if (SC?.kl != kl) SC = {kl, t0: 0, t1: 1e9, ormari: {}, stvari: [], kamera: []}; return Object.assign(SC, {soba: crt(W.soba), doba: W.doba, likovi, vrata: Object.fromEntries(vid.map(n => [n, 1]))}) }
export function korak(dt) {
  W.t += dt; const s = W.s, slob = W.rezim == 'slobodno'; if (slob && !GRAD) S.prolaz(s, dt * S.BRZINA); if (S.doba(s) != W.doba && !slob) W.doba = S.doba(s); else if (S.doba(s) != W.doba && W.t > okoT) { okoT = W.t + 20; if (ja.stanje != 'hoda') W.doba = S.doba(s) }
  let u = {}; if (slob) {
    let x = 0, z = 0; for (const k in SMER) if (TIP[k]) { x += SMER[k][0]; z += SMER[k][1] } if (TIP.ArrowLeft) kam.mis(-900 * dt, 0); if (TIP.ArrowRight) kam.mis(900 * dt, 0); const n = Math.hypot(x, z);
    if (n) { if (/sjedi|lezi/.test(ja.stanje)) { if (!ja.red.length) ja.ustani(W.t) } else { const a = Math.sin(kam.yaw), c = Math.cos(kam.yaw); u = {dx: (a * z - c * x) / n, dz: (c * z + a * x) / n, v: ((TIP.ShiftLeft || TIP.ShiftRight) && s.energija > 12 ? 2.3 : 1.32) * (s.energija < 15 ? .82 : 1)} } }
    ja.h.hod = s.volja < 22 ? 'tuzan' : 'obican'; u.stil = s.volja < 22 ? 'tuzno' : 'obicno'; const bl = kod().filter(z => z.soba == W.soba && !z.tr.spava.length && daljina(z) < 2.1)[0]; ja.gledaj(bl ? {lik: bl.ime} : null, W.t); for (const z of kod()) if (!z.tr.spava.length) z.gledaj(z === bl ? {lik: ja.ime} : null, W.t);
  }
  const zt = zatvorene(); if (GRAD) zt.push(...PR.dodatne(ja)); if (ja.red.length || ja.stanje != 'stoji') ja.korak(dt, W.t, true, ljudiOko(ja), zt); else { ja.h.korak(dt, W.t, u, ljudiOko(ja), zt); ja.t = W.t; ja.soba = MP.soba(ja.h.x, ja.h.z, ja.soba) } if (GRAD) PR.korak(ja, kam, dt); W.soba = ja.soba;
  for (const n of LJUDI) { const z = Zi[n]; if (z !== ja && z.tu) z.korak(dt, W.t, vidi(z), z.soba == W.soba ? ljudiOko(z) : [], []) } if (slob && W.t > sporT) { sporT = W.t + .5; poRasporedu(); obuci() }
  const hodaci = Object.values(Zi).filter(z => z.tu && /stoji|hoda/.test(z.stanje)).map(z => z.h), V_ = vrata(dt, GRAD ? PR.prilaze(hodaci) : hodaci, (n, x, z) => { const d = Math.hypot(x - ja.x, z - ja.z); if (d < 9) Z.sitno(n, {jac: .5 / (1 + d * .35), bas: d > 4 ? 1500 : 0}) }), vid = Object.keys(V_).filter(n => V_[n] > .003);
  const L = slob && !GRAD && S.obaveze(s).filter(q => !q[1]) || [], cilj = L[W.vodi % (L.length || 1)]; if (slob) VO.vodi(cilj ? {ime: cilj[0], mj: cilj[2]} : null, ja, W.t); else VO.ugasi();
  const h = /sjedi|lezi/.test(ja.stanje) ? {x: ja.x, z: ja.z, ry: ja.h.ry, v: 0, nisko: ja.stanje == 'lezi' ? .75 : .32} : ja.h, so = crt(W.soba); if (GRAD) { h.soba = W.soba; if (W.soba == 'ulica') SV.ulicnaLampa(h.x, h.z) }
  slika({sc: scena(vid), t: W.t, dt, soba: so, glavni: ja.ime, svjetlina: W.doba == 'vece' && MP.vani(W.soba) ? 1.4 : 1, doba: W.doba, svj: lampe(so, W.doba), vrata: V_, ormari: GRAD ? PR.otvorenost(dt) : {}, vidi: vid, tv: W.tv, sat: s.min % 1440, rez: W.rez, kamera: () => kam.prati(h, LIK[ja.ime], dt, zt)}); W.rez = 0;
  if (W.t > hudT) { hudT = W.t + .2; let nas = ''; if (slob) { [nas, MOZE] = sadaMoze(); U.akcije(nas, MOZE) } if (!GRAD) U.osvezi(s, cilj?.[0]); const d = W.doba == 'noc' ? 'noc' : W.doba == 'vece' && vani(W.soba) ? 'vece' : 'dan'; Z.traje('okolina', vani(W.soba) ? `okolina_dvoriste_${d}` : W.soba == 'prodavnica' ? 'okolina_prodavnica_dan' : `okolina_dnevna_${d == 'vece' ? 'dan' : d}`, .34) }
}
function petlja(sada) { requestAnimationFrame(petlja); const dt = Math.min(.05, (sada - (zadnja || sada)) / 1000); zadnja = sada; if (dt > 0 && W.s && W.rezim != 'meni') korak(dt) }

U.ucitavanje(.5, 'Zvuci'); primeniPod(); await Z.pripremi(); GRAD ? (PR.pripremi(), gradDoba()) : SV.godisnje(4, 0, 0); U.ucitavanje(.7, GRAD ? 'Priprema grada' : 'Priprema kuće'); pripremiSobe(GRAD ? ['ulica'] : ['dnevna', 'hodnik', 'spavaca', 'dvoriste']); U.ucitavanje(1); U.zamraci(true, 0); W.spremno = window.spremno = 1; pocetak(); requestAnimationFrame(petlja);
window.IGRA = {SET, gradDoba, W, U, S, K, SV, MP, LIK, kam, korak, udji, sadaMoze, radnja, posao, put, razgovor, poRasporedu, ja: () => ja};
