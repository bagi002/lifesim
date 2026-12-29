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

- [ ] **Mali grad, jedna ulica.** Zgrade, trotoar, pješački prelaz, autobusko stajalište, drvored, rasvjeta i izlozi.
- [ ] **Mnogo fakulteta.** Sada ih je 9 u `js/podaci.js`, a treba ih znatno više. Svi mogu da dijele istu zgradu: ulaz, hodnik i učionicu, sa svojim natpisom.
- [ ] **Više vrsta poslova.** Neki su bez fakulteta, a svaki fakultet otvara svoje.
- [ ] **Stan: iznajmljivanje ili kupovina.** Od sobe kod gazdarice i doma do svog stana, za gotovinu ili na kredit.
- [ ] **Lični budžet.** Šta je ušlo, šta je izašlo, šta tek dolazi na naplatu i koliko ostaje do kraja mjeseca.
- [ ] **Prodavnice, više njih.** Hrana (od postojeće), namještaj, odjeća i tehnika.
- [ ] **Banka.** Račun, štednja, kredit i rate.
- [ ] **Uređivanje stana.** Namještaj se kupuje i raspoređuje, boje zidova i podova se mijenjaju. U iznajmljenom stanu može manje nego u svom.

### Prostori, redom

1. [ ] Ulica.
2. [ ] Stan: soba sa krevetom i radnim stolom, mala kuhinja, kupatilo, ulaz. Namještaj je odvojen od zidova, da može da se mijenja i pomjera.
3. [ ] Fakultet: ulaz, hodnik sa oglasnom tablom, učionica.
4. [ ] Banka i prodavnice.
5. [ ] Mjesta za rad: kafić i kancelarija.
6. [ ] Park sa klupama.

### Život u gradu

- [ ] Selidba i mjesečni novac: roditelji šalju onoliko koliko mogu, a kirija, hrana i računi idu odmah.
- [ ] Ispiti po rokovima. Kako učiš tokom semestra važnije je od zadnje noći.
- [ ] Posao uz studije donosi pare, a odnosi snagu i vrijeme.
- [ ] Novi ljudi: cimer, gazdarica, kolege sa fakulteta i sa posla.
- [ ] Odlazak kući vikendom i pozivi roditelja.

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
