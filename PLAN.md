# Plan

Tok igre: **ljeto pred fakultet, kod kuće u selu → izbor fakulteta → selidba u grad i iznajmljeni stan → posao → svoj život.** Ništa nije zaključano jednom greškom, ali svaki izbor nešto zatvori, a nešto otvori.

> **Stanje 29.12.2026:** odlučeno je da priča kreće ljeto pred fakultet i da je grad glavni posao. Igra za sada još počinje u 2. godini srednje škole.
> **Redoslijed:** grad (dio 2), pa novi početak (dio 1).

## 1. Početak: ljeto pred fakultet

Selo ostaje kakvo jeste. Koriste se postojeća kuća, dvorište, prodavnica i bakina kuća, bez novih prostora.

- [x] Izbor muško ili žensko, ime, običan dan, novac, razgovori.
- [ ] Početak se pomjera na ljeto: srednja škola je završena, nema časova, a drveće i svjetlo su ljetni.
- [ ] Na početku se bira koja je srednja škola završena, jer od nje zavisi koji je fakultet lakši.
- [ ] Izbor fakulteta kroz razgovore sa roditeljima, bakom i komšijama, pa prijava, priprema i prijemni.
- [ ] Ljetni posao kod komšije ili u prodavnici, da se uštedi za selidbu.
- [ ] Izbor smještaja, pakovanje i odlazak autobusom.

## 2. Grad (glavni posao)

Ovdje lik živi najveći dio igre, pa se grad razrađuje mnogo više nego selo. Mali je: dovoljna je jedna ulica iz koje se ulazi svuda.

### Šta mora da postoji

- [ ] **Mali grad, jedna ulica.** Sve na par minuta hoda: zgrada sa stanom, fakultet, banka, market, namještaj, odjeća i tehnika, kafić, kancelarije, autobuska i park.
- [ ] **Oko 20 fakulteta** (sada ih je 9 u `js/podaci.js`): elektrotehnika, računari, mašinstvo, građevina, arhitektura, saobraćaj, medicina, stomatologija, farmacija, veterina, ekonomija, pravo, učiteljski, psihologija, jezici, novinarstvo, sport, dizajn, poljoprivreda, turizam. Zgrada je zajednička, a natpis, predmeti, težina, trajanje i poslovi su svoji.
- [ ] **Poslovi bez fakulteta:** konobar, dostava, prodavac, magacin, građevina, kuvar, vozač, obezbjeđenje. **Sa fakultetom:** 2 do 3 za svaki. Red je: oglas, razgovor, probni rad, stalno, napredovanje. Gledaju se ocjene i iskustvo.
- [ ] **Stan pod kiriju ili kupovina.** Dom, soba kod gazdarice, stan sa cimerom, garsonjera, veći stan. Kupuje se za gotovinu ili na kredit uz učešće. Jeftiniji smještaj znači manje mira za učenje i san.
- [ ] **Lični budžet.** Pregled za mjesec: šta je ušlo, šta je otišlo, šta tek stiže na naplatu i koliko smije da se potroši. Kašnjenje donosi opomenu, pa može i da se izgubi stan.
- [ ] **Banka.** Račun i kartica, štednja, dozvoljeni minus i kredit. Kredit dobija samo ko ima stalan posao i uredne račune.
- [ ] **Prodavnice:** hrana, namještaj, odjeća, tehnika. Stvari nešto i donose: krevet bolji san, radni sto lakše učenje, laptop treba za neke poslove, uredna odjeća pomaže na razgovoru.
- [ ] **Uređivanje stana.** Komad se kupi, pomjeri, okrene i spusti. Mijenjaju se boja zidova i pod. U iznajmljenom se unose samo svoje stvari, a u svom se mijenja sve. Staro može da se proda.
- [ ] **Život:** ispitni rokovi, cimer, kolege, drugari, ljubav, vikend kod kuće, pozivi roditelja. Umor i zdravlje se računaju.

### Redoslijed rada

1. [ ] Ulica.
2. [ ] Stan: soba, mala kuhinja, kupatilo, ulaz. Namještaj je odvojen od zidova, da može da se mijenja i pomjera.
3. [ ] Namještaj i uređivanje.
4. [ ] Fakultet (ulaz, hodnik sa oglasnom tablom, učionica) i spisak fakulteta.
5. [ ] Budžet i banka.
6. [ ] Prodavnice.
7. [ ] Poslovi, sa kafićem i kancelarijom kao mjestima za rad.
8. [ ] Novi početak u selu (dio 1).

### Važi ako se ne odluči drugačije

- Mjesec traje 3 dana igre: dva radna i jedan slobodan.
- Od roditelja stiže za kiriju i nešto hrane, a za ostalo mora da se radi.
- Auto dolazi kasnije, kad sve ovo proradi.
- Prvo samo ljubav i zajednički stan, a porodica poslije.

Gdje se šta upisuje kad se pravi novi prostor:

1. `alati_izrade/mjesta.py`: sobe, vrata, prozori, mjesta za sjedenje, prepreke i zidovi. Slobodno je sve gdje je x veće od 105. Zatim `python3 alati_izrade/mjesta.py`.
2. `alati_izrade/novo.py`: model. Već postoje `ulica`, `zgrada`, `drvce`, `soba_`, `vrata_`, `prozor_` i `uvezi`. Grad ide u svoje pakete, da se učita samo ono što treba.
3. `alati_izrade/svjetlo.py`: `VEL`, `PAKETI`, `GLB`, `LAMPE`, pa pečenje svjetla.
4. `pogon/svijet.js` (`GLB`, `SLIKE`, `LAMPE`, `DNEVNO`), `js/mapa.js` (granice i ograde), `js/kamera.js` (daljina) i `js/osnova.json` (šta se učitava).

## 3. Posao i samostalan život

- [ ] Prijave za posao, razgovor i probni rad. Gleda se šta si završio i sa kakvim ocjenama.
- [ ] Bolji stan, auto, dugovi i štednja.
- [ ] Prijateljstva, ljubav i porodica, onoliko koliko im daš vremena.

## Uvijek važi

- Izgled ekrana ostaje isti: tamne kartice, trake, zadaci lijevo gore, radnje pored lika.
- Nova odjeća i predmeti prvo se pogledaju izbliza i u pokretu, pa tek onda ulaze u igru.
- Niko ne sjeda na mjesto na kom neko već sjedi.
- Prvo pravilo u `js/stanje.js` i proba bez slike, pa tek onda ekran.
