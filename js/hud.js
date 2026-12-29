// Sve sto pise na ekranu: vrijeme, novac, trake, zadaci, radnje, izbor, titlovi, poruke, kartica i meni.
import * as S from './stanje.js'; import * as Z from './zvuk.js';
import {SMEROVI, FAKULTETI, POSLOVI} from './podaci.js';
const el = (t, c, h, p) => { const e = document.createElement(t); if (c) e.className = c; if (h != null) e.innerHTML = h; (p || document.getElementById('hud')).append(e); return e };
const din = n => Math.round(n).toLocaleString('sr-Latn-RS').replace(/\u00a0/g, '.') + ' din', znak = d => (d > 0 ? '+' : '−') + Math.abs(d);
const hud = document.getElementById('hud'), vr = el('div', 'k vreme'), nov = el('div', 'k novac'), tr = el('div', 'k trake'), sk = el('div', 'k kartica'), ob = el('div', 'k obaveze'), uz = el('div', 'uzglavlje'), ak = el('div', 'akcije'), ti = el('div', 'titl'), iz = el('div', 'izbor'), ka = el('div', 'uticaj'), po = el('div', 'poruke'), pan = el('div', 'k panel'), dol = el('div', 'dolazak');
const me = el('div', 'meni', null, document.body), cr = el('div', 'crno', null, document.body); me.id = 'meni';
const upis = (e, h) => { if (e._h !== h) { e._h = h; e.innerHTML = h } };

const BL = {}, klasa = (k, d) => (S.PAR[k]?.[1] || 0) * Math.sign(d) > 0 ? 'plus' : 'minus', TRAKE = [['energija', '#e0c26a'], ['sitost', '#d99a4f'], ['volja', '#7fb2d9'], ['zdravlje', '#86b978']];
const traka = (n, v, b, k) => { const q = BL[k], x = q && performance.now() < q[1] ? q[0] : 0; return `<div class="tr${x ? ' skok' : ''}"><span>${n}</span><i><b style="width:${S.clamp(v).toFixed(0)}%;background:${v < 18 && k != 'znanje' ? '#e0574a' : b}"></b></i>${x ? `<s class=${klasa(k, x)}>${znak(x)}</s>` : ''}<em>${Math.round(v)}</em></div>` };

let kaT = 0; /** Poslije radnje kratko preko ekrana: sta se promijenilo. L: [[sta, prije, poslije]] */
export function uticaj(L, uz_ = '') {
  if (!L.length && !uz_) return; ka.innerHTML = (uz_ ? `<p>${uz_}</p>` : '') + `<div>${L.slice(0, 6).map(([k, a, b]) => `<span class=${klasa(k, b - a)}>${S.PAR[k][0]} <b>${k == 'novac' ? (b > a ? '+' : '−') + din(Math.abs(b - a)) : znak(b - a)}</b></span>`).join('')}</div>`;
  for (const [k, a, b] of L) BL[k] = [b - a, performance.now() + 6000]; ka.classList.remove('ima'); void ka.offsetWidth; ka.classList.add('ima'); clearTimeout(kaT); kaT = setTimeout(() => ka.classList.remove('ima'), 4500 + 450 * L.length);
}
let otvoren = false; export const panelOtvoren = () => otvoren, panel = v => { otvoren = v ?? !otvoren; pan.style.display = otvoren ? 'block' : 'none' };

export function osvezi(s, vodi) {
  const m = Math.floor(s.min) % 1440, h = String(Math.floor(m / 60)).padStart(2, '0'), mi = String(Math.floor(m % 60 / 5) * 5).padStart(2, '0'), pr = S.prosek(s);
  upis(vr, `<b>${h}:${mi}</b><span>${S.DANI[S.danU(s)]}<small>${s.dan}. dan · ${s.godina}. godina srednje</small></span>`); upis(nov, `<b>${din(s.novac)}</b><small>džeparac stiže ponedeljkom</small>`);
  upis(tr, TRAKE.map(([k, b]) => traka(S.PAR[k][0], s[k], b, k)).join(''));
  upis(sk, `<h4>${SMEROVI[s.smer].ime}</h4>${traka('Znanje', s.znanje, '#b9a0d9', 'znanje')}<div class=pop>prosek: <b>${pr ? pr.toFixed(2).replace('.', ',') : 'još nema ocena'}</b>${s.izost ? ` · izostanaka: <b>${s.izost}</b>` : ''}</div>`);
  upis(ob, `<h4>Danas<small>R: sledeći zadatak</small></h4>` + (S.obaveze(s).map(([n, g, , op]) => `<div class="${g ? 'got' : ''}${!g && vodi == n ? ' vodi' : ''}">${g ? '✓' : vodi == n ? '➤' : '○'} ${n}</div>${!g && vodi == n ? `<small class=opis>${op}</small>` : ''}`).join('') || '<div>Ostatak dana je tvoj</div>'));
  if (otvoren) upis(pan, kartica(s));
}
/** Tab: ko si, kako ucis i kuda sve to vodi. */
function kartica(s) {
  const sm = SMEROVI[s.smer], f = sm.vodi.map(k => { const q = FAKULTETI[k], d = q.treba - s.znanje; return `<p><b>${q.ime}</b><br><small>${d <= 0 ? 'sa ovim znanjem možeš' : `treba još ${Math.ceil(d)} znanja`} · ${q.godina} god. · posle: ${q.poslovi.map(p => POSLOVI[p].ime.toLowerCase()).join(', ')}</small></p>` }).join('');
  return `<h3>${s.ime}, ${s.lik == 'ucenica' ? 'učenica' : 'učenik'} ${s.godina}. godine</h3><div class=dva><div><h4>Kako si</h4>${TRAKE.map(([k, b]) => traka(S.PAR[k][0], s[k], b, k)).join('')}<h4>Tvoji</h4>${traka('Roditelji', s.roditelji, '#c9a06a', 'roditelji')}${traka('Baka', s.baka, '#c9a06a', 'baka')}</div><div><h4>${sm.ime}</h4><p>${sm.opis}</p>${traka('Znanje', s.znanje, '#b9a0d9', 'znanje')}<p>Ocene: ${s.ocene.slice(-10).join(', ') || 'još nema, kontrolni je petkom'}</p></div><div><h4>Kuda ovo vodi</h4>${f}</div></div><small>Tab: zatvori</small>`;
}

/** L: [{tekst, tast, ne, uz}] radnje koje su sada moguce */
export const akcije = (naslov, L) => upis(ak, L.length ? `<h4>${naslov}</h4>` + L.map((a, i) => `<div class="${a.ne ? 'ne' : ''}" data-i="${i}"><b>${i ? i + 1 : 'E'}</b>${a.tekst}${a.ne ? `<small class=razlog>${a.ne}</small>` : a.uz ? `<small>${a.uz}</small>` : ''}</div>`).join('') : '');
const IME = {ucenik: 'TI', ucenica: 'TI', mama: 'MAMA', tata: 'TATA', baka: 'BAKA', komsija: 'KOMŠIJA', komsinica: 'KOMŠINICA', prodavacica: 'PRODAVAČICA'}, BOJA = {ucenik: '#f0d9b5', ucenica: '#f0d9b5', mama: '#eab8cc', tata: '#a9c4e0', baka: '#d9c2a0', komsija: '#c4c9b0', komsinica: '#e0a9a4', prodavacica: '#e09a94'};
export const titl = (q, ja) => upis(ti, q ? `<b style="color:${BOJA[q.ko] || '#ddd'}">${/^ucen/.test(q.ko) && ja ? ja.toUpperCase() : IME[q.ko] || ''}</b> ${q.tekst}` : '');
export function izbor(pitanje, L, kraj) {
  akcije('', []); iz.innerHTML = (pitanje ? `<h4>${pitanje}</h4>` : '') + L.map((a, i) => `<button ${a.ne ? 'class=ne' : ''} data-i="${i}"><b>${i + 1}</b>${a.tekst}${a.ne ? `<small class=razlog>${a.ne}</small>` : ''}</button>`).join(''); iz.style.display = 'flex'; let gotov = false;
  const uzmi = i => { if (gotov || !L[i]) return; if (L[i].ne) { const b = iz.querySelector(`[data-i="${i}"]`); b.classList.add('vidi'); setTimeout(() => b.classList.remove('vidi'), 2200); return } gotov = true; iz.style.display = 'none'; iz.innerHTML = ''; izbor.uzmi = null; Z.sitno('klik', {vrsta: 'sucelje'}); kraj(L[i], i) };
  iz.onclick = e => { const b = e.target.closest('button'); if (b) uzmi(+b.dataset.i) }; izbor.uzmi = uzmi;
}
const RED = []; export function poruka(t, vrsta = '') { if (RED.some(q => q[0] == t)) return; RED.push([t, vrsta]); pusti() }
function pusti() { while (RED.length && po.children.length < 5) { const [t, v] = RED.shift(), e = el('div', 'por ' + v, t, po), T = v == 'vazno' ? 8000 : 4200; setTimeout(() => e.classList.add('ode'), T); setTimeout(() => { e.remove(); pusti() }, T + 800) } }
let dolT = 0; export function dolazak(t, m = '') { clearTimeout(dolT); dol.innerHTML = `<b>${t}</b>${m ? `<span>${m}</span>` : ''}`; dol.classList.add('ima'); dolT = setTimeout(() => dol.classList.remove('ima'), 3000) }
export const naslov = (t, m = '') => upis(uz, t ? `<b>${t}</b><span>${m}</span>` : '');
export const zamraci = (v, ms = 350, tekst = '') => { cr.style.transitionDuration = ms + 'ms'; cr.style.opacity = v ? 1 : 0; if (v) cr.innerHTML = tekst; return new Promise(r => setTimeout(r, ms)) };
/** L: [[tekst, radnja, onemoguceno], ...] */
export function meni(naslov_, telo, L) { if (!naslov_) { me.style.display = 'none'; return } me.innerHTML = `<div class=okvir><h1>${naslov_}</h1><div class=telo>${telo || ''}</div><div class=dug>${L.map(([t, , ne], i) => `<button data-i=${i} ${ne ? 'disabled' : ''}>${t}</button>`).join('')}</div></div>`; me.style.display = 'flex'; me.onclick = e => { const b = e.target.closest('button[data-i]'); if (b && !b.disabled) { Z.budi(); L[+b.dataset.i][1]() } } }
export const ucitavanje = (k, t) => { const e = document.getElementById('ucit'); if (!e) return; if (k >= 1) { e.remove(); return } e.querySelector('i').style.width = (k * 100).toFixed(0) + '%'; if (t) e.querySelector('span').textContent = t };
