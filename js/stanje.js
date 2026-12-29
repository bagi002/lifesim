// Pravila zivota, bez slike: vrijeme, tijelo, skola, pare. Isto racuna i proba (stanje.proba.mjs).
import {SMEROVI} from './podaci.js';
export const clamp = (x, a = 0, b = 100) => Math.min(b, Math.max(a, x));
export const DANI = ['Ponedeljak', 'Utorak', 'Sreda', 'Četvrtak', 'Petak', 'Subota', 'Nedelja'];
export const PAR = {energija: ['Energija', 1], sitost: ['Sitost', 1], volja: ['Raspoloženje', 1], zdravlje: ['Zdravlje', 1], znanje: ['Znanje', 1], novac: ['Novac', 1], roditelji: ['Roditelji', 1], baka: ['Baka', 1]};
export const BRZINA = .75;                                       // minuta u igri za jednu sekundu
// ---- ime: igrac ga sam upise. Ostanu samo slova, razmak i crtica, jer se ispisuje na ekranu.
export const IMENA = {ucenik: 'Marko', ucenica: 'Ana'};
export const cistoIme = t => { const q = String(t || '').replace(/[^\p{L}\p{M} -]/gu, '').replace(/\s+/g, ' ').trim().slice(0, 16); return q && q[0].toUpperCase() + q.slice(1) };
/** Kako se lik zove kad ga neko pozove: Stefan, Stefane; Milica, Milice. Ostala imena ostaju ista. */
const VOKATIV = {Petar: 'Petre', Aleksandar: 'Aleksandre', Pavle: 'Pavle', Lav: 'Lave'};
export function zovi(ime, lik) {
  if (/[ -]/.test(ime)) return ime; if (lik == 'ucenica') return ime.length > 4 && /ica$/.test(ime) ? ime.slice(0, -1) + 'e' : ime; if (VOKATIV[ime]) return VOKATIV[ime];
  const k = ime.slice(-1), o = {k: 'če', g: 'že', h: 'še'}[k]; return o ? ime.slice(0, -1) + o : /[bdlmnprstvšž]/.test(k) && !/(lj|nj)$/.test(ime) ? ime + 'e' : ime;
}
export const novo = (lik, smer, ime) => ({v: 1, lik, ime: cistoIme(ime) || IMENA[lik], smer, faza: 'selo', godina: 2, dan: 1, min: 6 * 60 + 40, energija: 82, sitost: 55, volja: 64, zdravlje: 88, znanje: 46, novac: 600, roditelji: 66, baka: 60, ocene: [], izost: 0, danas: {}});
export const sat = s => s.min / 60, danU = s => (s.dan - 1) % 7, skolski = s => danU(s) < 5;
export const doba = s => { const h = sat(s) % 24; return h >= 5.5 && h < 9 ? 'jutro' : h >= 9 && h < 18 ? 'dan' : h >= 18 && h < 21.5 ? 'vece' : 'noc' };
/** Vrijeme prodje. Tijelo trosi, a umor i glad vuku raspolozenje. san: spava. */
export function prolaz(s, dm, san = 0) {
  const h = dm / 60; s.min += dm; s.sitost = clamp(s.sitost - h * (san ? 1.6 : 4.2)); s.energija = clamp(s.energija + h * (san ? 11.5 : -2.6 - (s.sitost < 20 ? 1.6 : 0)));
  if (!san) s.volja = clamp(s.volja - h * ((s.energija < 20 ? 2.2 : 0) + (s.sitost < 15 ? 2.2 : 0) + .35)); if (s.sitost < 5 || s.energija < 4) s.zdravlje = clamp(s.zdravlje - h * 2);
}
/** Promijeni vise stvari odjednom. Vraca [[sta, prije, poslije], ...] za ispis na ekranu. */
export function primeni(s, o) { const L = []; for (const k in o) { if (!PAR[k]) continue; const a = s[k]; s[k] = k == 'novac' ? Math.max(0, a + o[k]) : clamp(a + o[k]); if (Math.round(s[k]) != Math.round(a)) L.push([k, Math.round(a), Math.round(s[k])]) } return L }
export const tezina = s => SMEROVI[s.smer]?.tezina || 1;
/** Koliko ucenje donese: umoran i gladan uci slabije, tezi smjer trazi vise, a sto vise zna, to sporije ide. */
export const koliko = (s, osnova) => osnova / tezina(s) * clamp(1.4 - s.znanje / 75, .15, 1) * (.45 + .4 * clamp(s.energija / 60, 0, 1) + .15 * clamp(s.sitost / 50, 0, 1)) * (.75 + .25 * clamp(s.volja / 60, 0, 1));
export function ocena(s, k = Math.random()) { const x = s.znanje + (s.energija - 50) * .12 + (k - .5) * 18; return x > 82 ? 5 : x > 66 ? 4 : x > 48 ? 3 : x > 32 ? 2 : 1 }
export const prosek = s => s.ocene.length ? s.ocene.reduce((a, b) => a + b, 0) / s.ocene.length : 0;
/** Skola: od polaska do 14 h. Petkom je kontrolni. Vraca {zakasnio, ocena}. */
export function skola(s, k) {
  const zakasnio = s.min > 8 * 60 + 5, r = {zakasnio, ocena: 0}; prolaz(s, Math.max(60, 14 * 60 - s.min)); s.danas.skola = 1; if (zakasnio) s.izost++;
  s.znanje = clamp(s.znanje + koliko(s, zakasnio ? 1.2 : 2)); s.energija = clamp(s.energija - 8); if (danU(s) == 4) { r.ocena = ocena(s, k); s.ocene.push(r.ocena); s.volja = clamp(s.volja + (r.ocena - 3) * 5); s.roditelji = clamp(s.roditelji + (r.ocena - 3) * 3) } return r;
}
/** Legne i spava do jutra. Zanemareno znanje polako blijedi. */
export function spavaj(s) {
  const do_ = 24 * 60 + 6 * 60 + 40, koliko_ = do_ - (s.min < 5 * 60 ? s.min + 1440 : s.min), bez = skolski(s) && !s.danas.skola; prolaz(s, Math.max(120, koliko_), 1); if (bez) { s.izost++; s.roditelji = clamp(s.roditelji - 9) } if (!s.danas.ucio) s.znanje = clamp(s.znanje - 1.1 * tezina(s));
  if (!s.danas.pomogao) s.roditelji = clamp(s.roditelji - 1.5); if (s.energija > 70 && s.sitost > 20) s.zdravlje = clamp(s.zdravlje + 2); s.dan++; s.min = 6 * 60 + 40; s.danas = {}; if (danU(s) == 0) { s.novac += 800; return {bez, dzeparac: 800} } return {bez};
}
/** Zadaci za danas: [ime, gotovo, mjesto, opis, [od, do] sat]. */
export const obaveze = s => [
  skolski(s) && ['Škola', s.danas.skola, 'kapija', 'Kapija, autobus ide do 8 h', [6, 12]], ['Doručak', s.danas.jeo, 'stolica2', 'Za stolom u dnevnoj', [6, 11]],
  ['Učenje', s.danas.ucio, 'stolica4', 'Za stolom, kad ima mira', [13, 23]], ['Pomozi oko krava', s.danas.pomogao, 'ispred_kolibe', 'Dvorište, desno od kuće', [13, 21]],
].filter(q => q && (q[1] || sat(s) >= q[4][0] && sat(s) < q[4][1]));
