// Teme za razgovor. red: [[ko, sta kaze], ...], prazno „ko" je igrac. e: sta se promijeni. ako: kad tema postoji. Svaka tema moze jednom na dan (pamti se u s.danas po id).
// U tekstu [spreman|spremna]: prvo za ucenika, drugo za ucenicu. {ime} je ime koje je igrac upisao, vec u obliku za dozivanje (Stefane, Milice).
import {sat} from './stanje.js';
const jutro = s => sat(s) < 11;
export const TEME = {
  mama: {pozdrav: s => jutro(s) ? [['mama', '{ime}, jesi li [spreman|spremna] za školu? Doručak je na stolu.']] : [['mama', 'Reci, dušo.']], teme: [
    {id: 'm_skola', tekst: 'Kako je bilo tebi u školi?', red: [['', 'Kako je bilo tebi u školi?'], ['mama', 'Volela sam geografiju. Znala sam sve reke, a nijednu nisam videla.'], ['mama', 'Ti ćeš ih videti.']], e: {roditelji: 4, volja: 5}},
    {id: 'm_faks', tekst: 'Šta misliš o fakultetu?', red: [['', 'Šta misliš, da upišem fakultet?'], ['mama', 'Mislim da se pare za kiriju skupe, a volja ne može da se pozajmi.'], ['mama', 'Ako je imaš, mi ćemo ostalo.']], e: {roditelji: 5, volja: 6}},
    {id: 'm_pare', tekst: 'Treba mi malo para', ako: s => s.novac < 400, red: [['', 'Mama, treba mi malo para.'], ['mama', 'Evo. I nemoj odmah sve.']], e: {novac: 500, roditelji: -4}}]},
  tata: {pozdrav: s => jutro(s) ? [['tata', 'Kafa pa posao. Ti, knjiga pa škola.']] : [['tata', 'Sedi malo, {ime}.']], teme: [
    {id: 't_ocene', tekst: 'Pričaj mu o ocenama', ako: s => s.ocene.length > 0, red: [['', '[Dobio|Dobila] sam ocenu iz kontrolnog.'], ['tata', 'Vidi se da sediš nad knjigom. Vidi se i kad ne sediš.']], e: {roditelji: 4}},
    {id: 't_posao', tekst: 'Kako si ti birao posao?', red: [['', 'Kako si ti birao posao?'], ['tata', 'Nisam birao. Bio je najbliži.'], ['tata', 'Zato te i pitam šta ti hoćeš, a ne šta je blizu.']], e: {roditelji: 5, volja: 4}},
    {id: 't_imanje', tekst: 'Ko će oko krava kad ja odem?', red: [['', 'Ko će oko krava kad ja odem?'], ['tata', 'Krave će se snaći. Ti ćeš teže.']], e: {roditelji: 3, volja: 2}}]},
  baka: {pozdrav: () => [['baka', 'Uđi, {ime}, uđi. Baš sam nešto stavila da jedeš.']], teme: [
    {id: 'b_jelo', tekst: 'Sedi da jedeš', red: [['', 'Miriše čak do kapije.'], ['baka', 'Pita. Uzmi dva parčeta, jedno je za put.']], e: {sitost: 38, baka: 6, volja: 5}},
    {id: 'b_grad', tekst: 'Je l’ ti žao što ću otići?', red: [['', 'Je l’ ti žao što ću jednom otići u grad?'], ['baka', 'Žao mi je kad neko ode bez pozdrava. Ti se uvek vratiš po pitu.']], e: {baka: 7, volja: 6}},
    {id: 'b_pare', tekst: 'Pitaj da li joj treba nešto', red: [['', 'Treba li ti nešto iz prodavnice?'], ['baka', 'Ne treba. Ali kad si već [pitao|pitala], evo tebi za užinu.']], e: {novac: 200, baka: 5}}]},
  komsija: {pozdrav: () => [['komsija', 'Dobar dan, [komšija|komšinice]. Raste li znanje?']], teme: [{id: 'k_posao', tekst: 'Ima li posla preko leta?', red: [['', 'Ima li kod vas posla preko leta?'], ['komsija', 'Seno. Teško, pošteno i odmah plaćeno. Javi se u junu.']], e: {volja: 5}}]},
  komsinica: {pozdrav: () => [['komsinica', 'Vidi ti [njega, porastao|nje, porasla] preko noći.']], teme: [{id: 'ks_grad', tekst: 'Kako je vašoj ćerki u gradu?', red: [['', 'Kako je vašoj ćerki u gradu?'], ['komsinica', 'Ima cimerku, posao vikendom i jednu šerpu za sve. Kaže da je srećna.']], e: {volja: 4}}]},
  prodavacica: {pozdrav: () => [['prodavacica', 'Izvoli. Kifle su od jutros.']], teme: [{id: 'p_posao', tekst: 'Tražite li nekoga za rad?', red: [['', 'Tražite li nekoga da radi?'], ['prodavacica', 'Subotom, od proleća. Prvo završi godinu.']], e: {volja: 4}}]},
};
