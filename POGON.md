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
| `mapa.js`, `kamera.js`, `vodic.js` | prepreke i put, kamera iza lika, tačke do zadatka |
| `padavine.js`, `zvuk.js` | kiša i snijeg, zvuk |
| `osnova.json` | koji likovi, odjeća i prostori se učitaju na početku |

Mjesta (stolica, krevet, kapija) imaju imena u `svijet/mjesta.json`. Lik ide na mjesto sa `lik.idiNa('stolica2', W.t)`.

**Novi lik ili prostor u igri** mora prvo u `osnova.json`, inače se ne učita. Bolnica i auto su napravljeni, ali još nisu na tom spisku.

## Crtanje (`pogon/`)

`jezgro.js` (slika i dorada), `svijet.js` (sobe, svjetlo, doba dana, godišnje doba), `tijelo.js` (koža, oči, bore, kosti), `kosa.js`, `gluma.js` (lica, ruke, sjedenje; tabele `OPIS` i `ODJECA` kažu kako ko izgleda), `pokreti.js` i `poza.js` (snimljeni pokreti), `radnje.js` i `rekviziti.js` (šta ruke rade i šta drže).

## Pravljenje modela (`alati_izrade/`)

Prvo `bash instaliraj.sh izrada`. Za svijet treba i Blender.

- `likovi.cjs`: likovi iz tabele `R` (godine, lice, kosa, odjeća).
- `krojac.py`: jakne, marama i mantili skrojeni po tijelu.
- `mjesta.py`, `kuca.py`, `novo.py`, `auto.py`, `svjetlo.py`: prostori, mjesta i svjetlo.
- `pokreti.py`: snimljeni pokreti ljudi preneseni na likove.
- `proba.cjs`: odigra kratak dio dana bez prozora i sačuva slike u `out/proba`.
