# Život

3D igra o odrastanju. Počinješ kao učenik ili učenica druge godine srednje škole, u selu. Biraš smjer, od toga kako učiš zavisi koji fakultet možeš da upišeš, a poslije dolaze iznajmljeni stan, roditelji koji šalju nešto para, prvi posao i samostalan život.

Ovo je početak: svijet, likovi, pokreti, zvuk i izgled ekrana su gotovi, a u igri može da se prođe običan dan na selu.

![Dvorište](slike/dvoriste.jpg)
![Razgovor u kuhinji](slike/razgovor.jpg)

## Pokretanje

Treba Linux, Google Chrome, Node.js i Python 3.

```
bash instaliraj.sh      # samo prvi put
bash igraj.sh
```

| tipka | šta radi |
|---|---|
| W A S D, miš | hodanje i pogled, Shift za trčanje |
| E i brojevi | radnja koja je ponuđena |
| Tab | kako si, ocjene i kuda vodi tvoj smjer |
| R | sljedeći zadatak |
| Esc | pauza, slika i zvuk |

## Šta već radi

- Na početku biraš muško ili žensko i upisuješ ime. Ukućani te zovu po njemu.
- Šest smjerova, devet fakulteta i spisak poslova i stanova (`js/podaci.js`).
- Dan koji teče: škola, učenje na tri načina, kontrolni petkom, jelo, spavanje, džeparac, pomoć kod kuće.
- Mama, tata, baka, komšije i prodavačica žive po svom rasporedu, i sa njima se priča.
- Kuća, dvorište, štala, bakina kuća, prodavnica i bolnica. Vozi se i auto, ali još nije uključen u igru.
- Grad za kasniji dio igre može već da se prošeta („Prošetaj gradom“ u meniju): ulica, tri stambene zgrade sa stepenicama i liftom, jedan stan, kafić, banka, salon namještaja, odjeća, tehnika i market. Zasad su to samo prostori, bez zadataka.
- Napredak se čuva sam.

## Gdje je šta

| folder | šta je u njemu |
|---|---|
| `js/` | igra: pravila, ekran, razgovori, kretanje, kamera |
| `pogon/` | crtanje likova i svijeta, pokreti, svjetlo |
| `likovi/` `svijet/` `teksture/` `pokreti/` `zvuci/` | gotovi modeli, sobe, slike, snimljeni pokreti i zvuci |
| `alati_izrade/` | programi kojima je sve to napravljeno |

Šta slijedi piše u [PLAN.md](PLAN.md), kako radi iznutra u [POGON.md](POGON.md), a odakle su likovi, slike i zvuci u [IZVORI.md](IZVORI.md).
