# Kako radi iznutra

Igra je stranica u pregledaču, bez ikakvog prevođenja koda. `posluzi.py` daje fajlove samo ovom računaru, a `igraj.sh` otvara prozor na grafičkoj kartici.

## Igra (`js/`)

| fajl | posao |
|---|---|
| `igra.js` | ulaz, unos sa tastature, dan, radnje, razgovori, glavna petlja |
| `stanje.js` | pravila bez slike. Proba: `npm run proba` |
| `podaci.js` | smjerovi, fakulteti, poslovi, stanovi, načini učenja |
| `razgovori.js` | teme za razgovor. `[spreman\|spremna]`: prvo za učenika, drugo za učenicu |
| `hud.js`, `hud.css` | sve što piše na ekranu |
| `motor.js` | jedna slika: likovi, svjetlo, kosa, presjek zida ispred kamere |
| `zivot.js`, `hod.js`, `sjedenje.js` | hodanje, sjedanje, lijeganje, vrata |
| `prostor.js` | grad kao jedan prostor: prelaz sa ulice u zgradu, na sprat i u stan, lift, otvaranje ormara |
| `mapa.js`, `kamera.js`, `vodic.js` | prepreke i put, kamera iza lika, tačke do zadatka |
| `padavine.js`, `zvuk.js` | kiša i snijeg, zvuk |
| `osnova.json` | koji likovi, odjeća i prostori se učitaju na početku |

Mjesta (stolica, krevet, kapija) imaju imena u `svijet/mjesta.json`. Lik ide na mjesto sa `lik.idiNa('stolica2', W.t)`.

**Grad je svoj svijet.** Kad se igra otvori sa `?grad`, učitaju se samo ulica i glavni lik (`osnova_grad.json`), a kuća i selo ne. Prelaz između sela i grada je ponovno otvaranje strane, pa grafička nikad ne drži oboje. Doba dana i godišnje doba u šetnji su u `SET` (`js/igra.js`), a prozori i lampe uveče u `nocniGrad` (`pogon/svijet.js`).

**Ulica, ulazi, spratovi i stanovi** imaju svaki svoje koordinate, jer se svakom posebno peče svjetlo. Kad lik pređe prag, `js/prostor.js` preračuna njegovo mjesto i kameru u koordinate sljedećeg dijela, a dio iz kog je izašao nacrta pomjeren, tačno gdje i treba. Zato kroz vrata ulaza i prozore stana vidiš pravu ulicu, a prelaz se ne primijeti. Hodnik je isti model za sve spratove: mijenjaju se samo brojevi na vratima (`SV.sprat_.n`). Raspored je u `alati_izrade/zgrade_plan.py`, a `POGLED` u njemu kaže kojoj tački fasade odgovara koja tačka iznutra.

**Novi lik ili prostor u igri** mora prvo u `osnova.json`, inače se ne učita. Bolnica i auto su napravljeni, ali još nisu na tom spisku.

## Crtanje (`pogon/`)

`jezgro.js` (slika i dorada), `svijet.js` (sobe, svjetlo, doba dana, godišnje doba), `tijelo.js` (koža, oči, bore, kosti), `kosa.js`, `gluma.js` (lica, ruke, sjedenje; tabele `OPIS` i `ODJECA` kažu kako ko izgleda), `pokreti.js` i `poza.js` (snimljeni pokreti), `radnje.js` i `rekviziti.js` (šta ruke rade i šta drže).

## Pravljenje modela (`alati_izrade/`)

Prvo `bash instaliraj.sh izrada`. Za svijet treba i Blender.

- `likovi.cjs`: likovi iz tabele `R` (godine, lice, kosa, odjeća).
- `krojac.py`: jakne, marama i mantili skrojeni po tijelu.
- `mjesta.py`, `kuca.py`, `novo.py`, `auto.py`, `svjetlo.py`: prostori, mjesta i svjetlo.
- `pokreti.py`: snimljeni pokreti ljudi preneseni na likove.
- `proba_grad.cjs`: prošeta gradom bez prozora i sačuva slike (`dan vece noc jesen zima jutro`), `tok` provjeri hodanje, sjedenje i meni, a `brzina` broj slika u sekundi.
- `lokali_plan.py`, `lokali.py`, `prodavnice.py`, `market.py`, `komadi.py`: raspored i modeli kafića, banke i prodavnica, i 46 komada namještaja sa cijenama. `proba_lokal.cjs` uđe u jedan od njih i obiđe ga.
- `zgrade_plan.py`, `zgrade.py`, `namjestaj.py`: raspored zgrada i stanova, model, i namještaj koji se postavlja jednim pozivom. `novo.py stan_g1` napravi model, a `peci_zgrade.sh` ispeče svjetlo.
- `stanovi_plan.py`, `stanovi.py`: raspored i modeli ostalih stanova. Kako se dodaje novi piše u `PLAN.md`. `proba_stan.cjs` uđe u stan liftom, obiđe ga i vrati se.
- `proba_put.cjs`: prođe cijeli put ulica, ulaz, stepenice, stan i nazad, i lift (`a`, `b`, `c` su zgrade). `proba_korak.cjs`: hod po stepenicama sa strane.
- `proba.cjs`: odigra kratak dio dana bez prozora i sačuva slike u `out/proba`.
