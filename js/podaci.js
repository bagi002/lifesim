// Sve sto se bira u zivotu: smjer u srednjoj, fakultet, posao, stan i kako se uci. Samo spiskovi, bez pravila (pravila su u stanje.js).
// Novi smjer, fakultet ili posao dodaje se ovdje, u jednom redu.
export const SMEROVI = {
  prirodni: {ime: 'Gimnazija, prirodni', opis: 'Matematika, fizika, hemija. Teško, ali otvara mnogo vrata.', tezina: 1.25, vodi: ['etf', 'medicina', 'gradjevina', 'ekonomija']},
  drustveni: {ime: 'Gimnazija, društveni', opis: 'Jezici, istorija, psihologija.', tezina: 1.05, vodi: ['pravo', 'uciteljski', 'ekonomija']},
  racunari: {ime: 'Tehnička, računari', opis: 'Programiranje i mreže. Može i odmah da se radi.', tezina: 1.15, vodi: ['etf', 'visoka_it']},
  medicinska: {ime: 'Medicinska', opis: 'Praksa u bolnici već od treće godine.', tezina: 1.15, vodi: ['medicina', 'visoka_med']},
  ekonomska: {ime: 'Ekonomska', opis: 'Knjigovodstvo i trgovina.', tezina: .95, vodi: ['ekonomija', 'pravo']},
  poljoprivredna: {ime: 'Poljoprivredna', opis: 'Ono što kod kuće već radiš, samo sa ocenom.', tezina: .85, vodi: ['agronomija']},
};
export const FAKULTETI = {
  etf: {ime: 'Elektrotehnički', treba: 78, godina: 4, poslovi: ['programer', 'inzenjer']},
  medicina: {ime: 'Medicinski', treba: 85, godina: 6, poslovi: ['lekar']},
  gradjevina: {ime: 'Građevinski', treba: 70, godina: 4, poslovi: ['inzenjer']},
  ekonomija: {ime: 'Ekonomski', treba: 58, godina: 4, poslovi: ['knjigovodja']},
  pravo: {ime: 'Pravni', treba: 60, godina: 4, poslovi: ['pravnik']},
  uciteljski: {ime: 'Učiteljski', treba: 55, godina: 4, poslovi: ['ucitelj']},
  agronomija: {ime: 'Poljoprivredni', treba: 48, godina: 4, poslovi: ['agronom']},
  visoka_it: {ime: 'Visoka škola, računari', treba: 50, godina: 3, poslovi: ['programer']},
  visoka_med: {ime: 'Visoka medicinska', treba: 52, godina: 3, poslovi: ['medicinar']},
};
// plata je mjesecna, u dinarima; dok studira, radi samo ono sto ima student: 1
export const POSLOVI = {
  konobar: {ime: 'Konobar', plata: 52000, umara: 9, student: 1}, dostava: {ime: 'Dostava', plata: 48000, umara: 10, student: 1}, casovi: {ime: 'Privatni časovi', plata: 30000, umara: 5, student: 1},
  programer: {ime: 'Programer', plata: 165000, umara: 6}, inzenjer: {ime: 'Inženjer', plata: 130000, umara: 7}, lekar: {ime: 'Lekar', plata: 140000, umara: 11}, medicinar: {ime: 'Medicinska struka', plata: 85000, umara: 10},
  knjigovodja: {ime: 'Knjigovodstvo', plata: 88000, umara: 6}, pravnik: {ime: 'Pravnik', plata: 95000, umara: 7}, ucitelj: {ime: 'Učitelj', plata: 92000, umara: 7}, agronom: {ime: 'Agronom', plata: 90000, umara: 7},
};
export const STANOVI = {
  soba: {ime: 'Soba kod gazdarice', kirija: 14000, mir: 40}, cimer: {ime: 'Stan sa cimerom', kirija: 18000, mir: 55}, garsonjera: {ime: 'Garsonjera', kirija: 32000, mir: 85}, dom: {ime: 'Studentski dom', kirija: 5000, mir: 25},
};
// kako se uci: koliko minuta, koliko znanja donese i koliko umori
export const UCENJE = [
  {id: 'pazi', tekst: 'Uči kako treba, sat i po', min: 90, znanje: 4.2, energija: -13, volja: -5},
  {id: 'preleti', tekst: 'Samo preleti, pola sata', min: 30, znanje: 1.1, energija: -4, volja: -1},
  {id: 'zadaci', tekst: 'Vežbaj zadatke, dva sata', min: 120, znanje: 5.6, energija: -20, volja: -8},
];
