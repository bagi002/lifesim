// Svako na svoje mjesto (R14): niko nikom ne sjeda u krilo. Zi su zivi likovi, z jedan od njih, n i mj imena mjesta, P napravljena scena.
import {M} from './motor.js';
const R = .45, GRUPE = [['stolica2', 'stolica4', 'stolica1', 'stolica3'], ['ugaona_tv', 'ugaona_prozor', 'ugaona_kraj'], ['klupa', 'klupa2'], ['krevet', 'krevet_lijevo'], ['baka_stolica1', 'baka_stolica2', 'baka_stolica3', 'baka_stolica4', 'gos_hoklica'], ['baka_otomana', 'baka_otomana2'], ['baka_klupa', 'baka_klupa2'], ['bol_klupa', 'bol_klupa2'], ['cek1', 'cek2', 'cek3'], ['ord_pacijent', 'ord_pacijent2']], SVA = GRUPE.flat().filter(n => !/^krevet|^ord_/.test(n));
/** Gdje stane kome nema mjesta: odrasli i djeca. */
const STOJI = {dnevna: ['vrata_dnevna', 'vrata_dnevna'], dvoriste: ['ispred', 'sredina_dvorista'], spavaca: ['sredina_spavaca', 'sredina_spavaca']};
const m = n => M.mjesta[n], sjedi = n => m(n)?.tip == 'sjedi' && m(n).h > .1 && !m(n).nema, dalj = (a, b) => Math.hypot(a.x - b.x, a.z - b.z), blizu = (a, b) => dalj(a, b) < R, dete = z => /^dje/.test(z.ime), grupa = n => GRUPE.find(q => q.includes(n)) || [];
const stani = (z, n) => STOJI[m(n).soba]?.[dete(z) ? 1 : 0] || null, naPutu = z => z.red.length && sjedi(z.mj);
/** Ko vec sjedi na tom mjestu, ili upravo ide ka njemu. */
export const naMjestu = (Zi, n, osim) => Object.values(Zi).find(z => z !== osim && z.tu && (naPutu(z) ? blizu(m(z.mj), m(n)) : z.stanje == 'sjedi' && blizu(z, m(n)))) || null;
/** Najblize slobodno: prvo na istoj klupi ili za istim stolom, pa bilo gdje blizu u istoj prostoriji. van: tacke koje se cuvaju za druge. */
function slobodno(Zi, n, z, van = []) {
 const moze = q => sjedi(q) && q != n && !blizu(m(q), m(n)) && !van.some(p => blizu(p, m(q))) && !naMjestu(Zi, q, z), po = (a, b) => dalj(m(a), m(n)) - dalj(m(b), m(n));
 return grupa(n).filter(moze).sort(po)[0] || SVA.filter(q => m(q).soba == m(n).soba && dalj(m(q), m(n)) < 5 && moze(q)).sort(po)[0] || null;
}
/** Odraslom na istoj klupi mjesto ustupi dijete, ako je bas ono zauzelo drugi kraj. */
const odDeteta = (Zi, n, z, van) => dete(z) ? null : grupa(n).find(q => q != n && !van.some(p => blizu(p, m(q))) && (k => k && dete(k))(naMjestu(Zi, q, z))) || null;
/** Raspored kaze gdje ko sjedi. Ako tu vec neko jeste, sjedne na drugo slobodno i tu ostane, a ako ga nema, stoji. */
export function svoje(Zi, z, r, P) {
 if (!r || !sjedi(r.mj)) { z.zam = null; return r } const van = P ? uSceni(P) : [], zauz = n => van.some(p => blizu(p, m(n))) || naMjestu(Zi, n, z), q = z.zam;
 if (q && q.od == r.mj && z.tu && z.mj == q.na && (sjedi(q.na) ? !zauz(q.na) || !dete(z) && dete(naMjestu(Zi, q.na, z) || {}) : P || zauz(r.mj))) return {...r, mj: q.na, radi: null}; if (!zauz(r.mj)) { z.zam = null; return r }
 const na = slobodno(Zi, r.mj, z, van) || odDeteta(Zi, r.mj, z, van) || stani(z, r.mj); if (!na) return r; z.zam = {od: r.mj, na}; return {...r, mj: na, radi: null};
}
/** Mjesta na koja u sceni neko sjeda. */
const uSceni = P => P.scene.flatMap(s => Object.values(s.likovi).flatMap(l => l.baza.map(b => b.sj).filter(Boolean)));
/** Prije scene: ko nije u njoj, a sjedi tamo gdje ce neko iz nje sjesti, pomjeri se. Kad je klupa puna, dijete ustupi mjesto. Vraca [[lik, kuda, odakle]]. */
export function pomjeranja(Zi, P) {
 const O = [], L = P.scene[0].likovi, T = uSceni(P); for (const z of Object.values(Zi)) {
  if (!z.tu || z.ime in L || z.ime == 'mama' || O.some(q => q[0] == z)) continue; const mj = naPutu(z) || z.stanje == 'sjedi' ? z.mj || z.sj?.mj : null; if (!sjedi(mj) || !T.some(t => blizu(t, m(mj)))) continue;
  let na = grupa(mj).includes(mj) && slobodno(Zi, mj, z, T); const d = !na || !grupa(mj).includes(na) ? odDeteta(Zi, mj, z, T) : null; if (d) { const k = naMjestu(Zi, d, z); if (!(k.ime in L)) { O.push([k, slobodno(Zi, d, k, [...T, m(mj)]) || stani(k, d), d]); na = d } } na ||= stani(z, mj); if (na) O.push([z, na, mj]);
 } return O;
}
/** U sceni koja se igra tu gdje su: ko je dobio isto mjesto kao neko drugi, prebaci se na slobodno. sj(n): sjediste sa svim mjerama. */
export function razmakni(Zi, P, sj) {
 for (const s of P.scene) { const Z = []; for (const n of Object.keys(s.likovi).sort((a, b) => (b == 'mama') - (a == 'mama'))) for (const b of s.likovi[n].baza) { if (!b.sj) continue; if (n != 'mama' && b.sj.mj && s.likovi[n].baza.length == 1 && Z.some(q => q.n != n && blizu(q, b.sj))) { const na = slobodno(Zi, b.sj.mj, Zi[n], Z); if (na) b.sj = sj(na) } Z.push({n, x: b.sj.x, z: b.sj.z}) } } return P;
}
