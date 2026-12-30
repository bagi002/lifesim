# Plan

Tok igre: **ljeto pred fakultet, kod kuće u selu → izbor fakulteta → selidba u grad i iznajmljeni stan → posao → svoj život.** Ništa nije zaključano jednom greškom, ali svaki izbor nešto zatvori, a nešto otvori.

> **Stanje 30.12.2026 u 16:35:** gotovi su ulica, tri stambene zgrade iznutra, dva stana, kafić, banka i četiri prodavnice (namještaj, odjeća, tehnika, market). Sve je povezano: iz oba stana se stepenicama ili liftom izađe na ulicu i uđe u svaki od tih prostora. Šta se nije stiglo piše u dijelu „Dokle se stalo“. **Za sada se rade samo 3D modeli i priprema animacija.** Interfejs, dugmad i pravila igre čekaju posebna uputstva. Igra još počinje u 2. godini srednje škole.
> **Redoslijed:** izgled grada bez funkcija, pa funkcije grada (oba u dijelu 2), pa novi početak (dio 1).

## 1. Početak: ljeto pred fakultet

Selo ostaje kakvo jeste. Koriste se postojeća kuća, dvorište, prodavnica i bakina kuća, bez novih prostora.

- [x] Izbor muško ili žensko, ime, običan dan, novac, razgovori.
- [ ] Početak se pomjera na ljeto: srednja škola je završena, nema časova, a drveće i svjetlo su ljetni.
- [ ] Na početku se bira koja je srednja škola završena, jer od nje zavisi koji je fakultet lakši.
- [ ] Biraju se **dva fakulteta**: prvi izbor i rezerva. Bira se kroz razgovore sa roditeljima, bakom i komšijama, pa se na oba ide na prijemni. Ta dva imena stoje na zgradama fakulteta u gradu.
- [ ] Ljetni posao kod komšije ili u prodavnici, da se uštedi za selidbu.
- [ ] Izbor smještaja, pakovanje i odlazak autobusom.

## 2. Grad (glavni posao)

Ovdje lik živi najveći dio igre, pa se grad razrađuje mnogo više nego selo. Mali je: dovoljna je jedna ulica iz koje se ulazi svuda.

### Prvo: izgled grada

Prave se samo prostori, stvari u njima i pokreti likova i vrata, bez interfejsa i bez funkcija. U svakom prostoru odmah postoji sve što će funkcije kasnije tražiti.

1. [ ] **Ulica.** Kolovoz, trotoari, pješački prelaz, drvored, rasvjeta, klupe, kante, parkirana auta, zgrade sa obje strane. Za kasnije: autobusko stajalište, bankomat, tabla sa oglasima, mali gradilišni dio. Dan, veče sa upaljenim prozorima, kiša, sva godišnja doba.
   - **Dokle se stiglo:** model ulice je gotov: 14 zgrada sa obje strane, prolaz do servisa i magacina, ulaz u park, gradilište, stajalište, bankomat, tabla sa oglasima, klupe, bašta kafića, drveće, lampe i parkirana auta. Raspored je u `alati_izrade/grad_plan.py`, gradnja u `alati_izrade/grad.py`, a model u `svijet/grad.glb`.
   - **Popravljeno:** parkirana auta više nemaju crne pukotine, a tekst na ekranu bankomata je cio.
   - **U igri je:** u glavnom meniju stoji „Prošetaj gradom“. Hoda se cijelom ulicom, sjeda se na klupe, stajalište i u baštu kafića. U pauzi se bira doba dana (uveče gore prozori, izlozi i lampe) i godišnje doba (lišće, opalo lišće, snijeg).
   - **Ostaje za ulicu:** kiša, zvuk grada, i da se kroz ulaz u park vidi pravi park kad bude napravljen.
2. [ ] **Tri stambene zgrade i prvi stan.** Svaka zgrada izgleda drugačije: ulaz, stepenište, hodnik sa vratima stanova, sandučići za račune. Ukupno bar 15 stanova. Prvi se pravi mali stan.
   - **Urađeno:** ulaz, stepenište i hodnik za sve tri zgrade: stara (3 sprata, 9 stanova, gvozdena ograda, drveni sandučići), nova (4 sprata, 20 stanova, lift, staklena ograda) i zgrada sa lođama (4 sprata, 16 stanova, stari lift, limeni sandučići). Prvi stan je garsonjera na drugom spratu stare zgrade, stan 5: soba, kuhinja sa predsobljem i kupatilo.
   - **Povezano je:** sa ulice se uđe u svaku od tri zgrade, penje se stepenicama ili vozi liftom do svakog sprata, a u staroj zgradi se uđe i u stan 5. Ostali stanovi su zaključani dok se ne naprave. Sprat u liftu se bira na istom malom spisku na kom već piše „Sedi“.
   - **Pokreti:** hod uz i niz stepenice (svako stopalo na svom stepeniku), vrata zgrade i stana, klizna vrata lifta, sandučići, ormar, frižider, mašina i tuš. Upisana su mjesta za sjedenje, ležanje i stajanje.
   - **Ostaje:** da se na prozoru stana vidi ko je kod kuće kad se gleda sa ulice, sjedanje i ležanje u stanu izbliza, i zvuk koraka i lifta.
3. [ ] **Namještaj, boje i podovi.** Svaki komad je zaseban model, da može da se kupi, pomjeri i okrene. Od važnijih po tri: jeftin, srednji i skup.
   - **Urađeno:** 46 komada, svaki sa imenom, cijenom, mjerama i mjestima za sjedenje ili ležanje. Modeli su u `svijet/namjestaj.glb`, podaci u `svijet/namjestaj.json`, a gradnja u `alati_izrade/komadi.py`. Isti komadi stoje u salonu, kafiću i banci.
   - **Ostaje:** boje zidova i vrste podova koje mogu da se mijenjaju.
4. [ ] **Ostali stanovi.** Tri veličine (garsonjera, jednosoban, dvosoban) i po dvije vrste od svake, dakle 6 različitih stanova koji se u zgradama ponavljaju. Soba kod gazdarice je jedna soba u dvosobnom stanu. Uz to i soba u domu.
5. [ ] **Dva fakulteta, dvije zgrade.** Nose imena dva fakulteta koja je lik izabrao još u selu: prvi izbor i rezervu. Unutra: ulaz, hodnik sa oglasnom tablom, studentska služba, velika učionica, čitaonica, menza i sala koja se mijenja (računari, laboratorija, crtanje, radionica).
6. [ ] **Banka i prodavnice.** Banka: šalteri, čekaonica, sto za kredit. Prodavnice: market od postojećeg, salon namještaja sa istim komadima, odjeća sa kabinom i ogledalom, tehnika.
   - **Urađeno:** banka (šalteri, čekaonica, sto za kredit), salon namještaja, odjeća sa tri kabine koje se otvaraju, tehnika i market (police, rashladne vitrine, voće i povrće, kase). U svaki se ulazi sa ulice, kroz izlog se vidi unutra, a upisana su i mjesta za kupce i zaposlene.
7. [ ] **Mjesta za posao.** Kafić (šank, kuhinja, bašta), kancelarija (stolovi, soba za razgovor), magacin, radionica, ambulanta od postojeće bolnice.
   - **Urađeno:** kafić sa šankom, stolovima, kuhinjom i toaletom, povezan sa baštom na ulici.
   - **Ostaje:** kancelarija, magacin, radionica i ambulanta.
8. [ ] **Park.** Staze, klupe, česma, mali sportski teren.

### Dokle se stalo (30.12.2026. u 16:35)

Nije se stiglo, a radi se ovim redom:

1. **Ostala četiri stana.** Igra sada podržava koliko god stanova, a gotova su dva: `g1` (stara zgrada, 1. sprat) i `g2` (nova zgrada, 2. sprat, savremena garsonjera). Ostaje:

   | Oznaka | Zgrada i sprat | Vrata u hodniku | Kakav je stan | Dokle je |
   |---|---|---|---|---|
   | j2 | nova (`b`), 3. sprat | 3, naprijed | jednosoban sa balkonom na koji se izlazi | raspored započet u `stanovi_plan.py`, modela nema |
   | d1 | nova (`b`), 4. sprat | 2 ili 3, naprijed | dvosoban sa balkonom | nije počet |
   | j1 | sa lođama (`c`), 2. sprat | 2 ili 3, naprijed | jednosoban sa lođom | nije počet |
   | d2 | stara (`a`), 3. sprat | 2, naprijed | gazdaričin stan sa sobom za izdavanje | nije počet |

   Zasad se u stan ulazi samo kroz vrata na prednjem zidu hodnika. Bočna vrata (1 i 4) još nisu podržana, pa su ovdje svuda izabrana prednja. Prednji zid stana je na z=100, a prozori moraju da stoje tačno tamo gdje su na fasadi (`zgrade_plan.py`).

   Novi stan se dodaje ovako:
   1. Raspored, namještaj i mjesta: `stan(...)` u `alati_izrade/stanovi_plan.py`. Ime se upiše u `GOTOVI` tek kad postoji model, pa `python3 alati_izrade/mjesta.py`.
   2. Model: `stan_ime()` u `alati_izrade/stanovi.py`, pa `alati/kuca-venv/bin/python alati_izrade/novo.py stan_ime` i `alati/venv/bin/python alati_izrade/manje.py stan_ime.glb`.
   3. Svjetlo: `bash alati_izrade/peci_zgrade.sh "stan_ime ime_soba ime_kuh ime_kup"`.
   4. Proba: `node alati_izrade/proba_stan.cjs ime`, uveče `… ime vece`, a za sva mjesta `… ime mjesta`.
2. **Soba u domu.**
3. **Dva fakulteta.**
4. **Kancelarija, ambulanta, magacin i radionica.**
5. **Park.**
6. **Ulica:** kiša, zvuk grada, zvuk koraka i lifta, i svjetlo u prozoru kad je neko kod kuće.
7. **Učitavanje.** Sada se cijeli grad učita odjednom, i to traje oko 7 sekundi. Sa svakim novim prostorom biva duže, pa treba učitavati samo dio u kom je lik.
8. **Dotjerivanje:** jastuci, tkanine i druge sitne stvari u prodavnicama su bile uglaste zbog greške u svjetlu. Tamo je popravljeno, a isto treba uraditi i u stanu `g1`, hodnicima i seoskim kućama. Za to se svjetlo u njima računa ponovo, jer su sirovi podaci obrisani.

Novi javni prostor se dodaje ovako:

1. Raspored, namještaj i mjesta u `alati_izrade/lokali_plan.py`, pa `python3 alati_izrade/mjesta.py`.
2. Model kao `lok_ime()` u `lokali.py`, `prodavnice.py` ili `market.py`, pa `novo.py lok_ime` i `manje.py lok_ime.glb`. Model mora da postoji prije nego što se igra pokrene, jer ga ona traži čim je u rasporedu.
3. Svjetlo: `bash alati_izrade/peci_zgrade.sh "lok_ime lok_ime"`. Radi se poslije svake izmjene modela, jedan po jedan prostor. Ako je model isti, a mijenja se samo čišćenje slike, dovoljno je `alati/venv/bin/python alati_izrade/svjetlo.py cisti lok_ime`. Dok traje ne pokreće se proba igre, jer nema dovoljno memorije na grafičkoj.
4. Proba: `node alati_izrade/proba_lokal.cjs ime`, uveče `… ime vece`, a za sva mjesta `… ime mjesta bez`. Ako je unutra presvijetlo ili pretamno, mijenja se `jako` (danju) i `uvece` u `lokali_plan.py`, bez novog računanja svjetla.

Uz svaki prostor se pripremaju i pokreti: penjanje i silazak stepenicama, otvaranje vrata, sandučića i lifta, sjedanje, ležanje i rad na svakom upisanom mjestu. Provjeravaju se na probnim slikama, a ne kroz novi ekran u igri.

„Prošetaj gradom“ u meniju je napravljeno prije ovog dogovora. Ništa se tu ne dodaje.

**Prostor je potpuno slobodan i povezan.** Iz stana se izlazi u hodnik, silazi stepenicama ili liftom, izlazi na ulicu i ulazi u svaku zgradu. Između prostora nema zatamnjenja ni biranja iz menija: vrata se otvore kad im lik priđe. U tuđe stanove se ne ulazi, a sve javno je otvoreno.

Za svaki prostor važi:

- Upisana su mjesta gdje lik sjedi, leži, stoji i radi, i gdje stoji prodavac ili službenik.
- Vrata se otvaraju, a kroz namještaj i zidove se ne prolazi.
- Učitava se samo dio grada u kom je lik.
- Izgled je bar kao kuća u selu i gleda se izbliza prije nego što uđe u igru.

Sada se ne prave: interfejs, dugmad i natpisi za radnje, funkcije, ekrani za banku i budžet, novi početak i novi ljudi.

### Poslije: funkcije grada

- [ ] **Mali grad, jedna ulica.** Sve na par minuta hoda: zgrada sa stanom, fakultet, banka, market, namještaj, odjeća i tehnika, kafić, kancelarije, autobuska i park.
- [ ] **Oko 20 fakulteta** (sada ih je 9 u `js/podaci.js`): elektrotehnika, računari, mašinstvo, građevina, arhitektura, saobraćaj, medicina, stomatologija, farmacija, veterina, ekonomija, pravo, učiteljski, psihologija, jezici, novinarstvo, sport, dizajn, poljoprivreda, turizam. U gradu su dvije zgrade: prvi izbor i rezerva. Natpis, predmeti, težina, trajanje i poslovi su svoji.
- [ ] **Poslovi bez fakulteta:** konobar, dostava, prodavac, magacin, građevina, kuvar, vozač, obezbjeđenje. **Sa fakultetom:** 2 do 3 za svaki. Red je: oglas, razgovor, probni rad, stalno, napredovanje. Gledaju se ocjene i iskustvo.
- [ ] **Stan pod kiriju ili kupovina.** Stanova ima bar 15, ali nisu uvijek svi slobodni: ponuda za kiriju i kupovinu se mijenja. Dom, soba kod gazdarice, stan sa cimerom, garsonjera, veći stan. Kupuje se za gotovinu ili na kredit uz učešće. Jeftiniji smještaj znači manje mira za učenje i san.
- [ ] **Lični budžet.** Pregled za mjesec: šta je ušlo, šta je otišlo, šta tek stiže na naplatu i koliko smije da se potroši. Kašnjenje donosi opomenu, pa može i da se izgubi stan.
- [ ] **Banka.** Račun i kartica, štednja, dozvoljeni minus i kredit. Kredit dobija samo ko ima stalan posao i uredne račune.
- [ ] **Prodavnice:** hrana, namještaj, odjeća, tehnika. Stvari nešto i donose: krevet bolji san, radni sto lakše učenje, laptop treba za neke poslove, uredna odjeća pomaže na razgovoru.
- [ ] **Uređivanje stana.** Komad se kupi, pomjeri, okrene i spusti. Mijenjaju se boja zidova i pod. U iznajmljenom se unose samo svoje stvari, a u svom se mijenja sve. Staro može da se proda.
- [ ] **Život:** ispitni rokovi, cimer, kolege, drugari, ljubav, vikend kod kuće, pozivi roditelja. Umor i zdravlje se računaju.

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
