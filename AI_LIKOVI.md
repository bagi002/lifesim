# AI likovi: šta znamo prije nego što ih uvedemo

Ovo su pouke iz jednog ranijeg pokušaja da razgovore u igri u stvarnom vremenu vodi AI (jezički model). Pokušaj je radio, ali nije bio dovoljno dobar i izbačen je. Ovdje je šta iz toga važi za ovu igru.

**U ovoj igri za sada nema AI razgovora.** Prvo se pravi ono što likove zaista čini uvjerljivim, a to ne traži AI.

## Ukratko

1. **Uvjerljivost ne pravi rečenica, nego pamćenje i posljedica.** Najbolji utisak je kad lik zna šta si mu juče obećao i kad se to što je rekao zaista desi.
2. **AI dobro razumije, a slabo vodi priču.** Shvati i loše otkucanu rečenicu, ali razgovor vodi ravno: smiruje, ponavlja se i nema cilj.
3. **Sve što lik kaže, a igra ne izvrši, igrač doživi kao grešku.**
4. **Igrač ne smije da čeka.** Dvije sekunde po odgovoru su malo za AI, a mnogo za razgovor.
5. **Cijena nije problem.** Jedan odgovor je oko 0,00012 $. Skup je rad da se model drži istine.

## Šta je izmjereno

| Šta | Koliko |
|---|---|
| Čekanje na odgovor lika | obično 1,9 s, svaki deseti preko 2,8 s, najduže 7,2 s |
| Tumačenje onoga što je igrač upisao | obično 1,4 s, oko 0,00002 $ |
| Pogođena tema iz slobodno napisane rečenice | 22 od 23 |
| Ponuđene rečenice za igrača koje nisu valjale | 34 od 90, poslije popravki 19 od 90 |
| Pisane scene kojima je prepričavanje promijenilo smisao izbora | 2 od 42 |

## Šta je radilo

- Slobodan upis: igrači ga rado koriste, i kad imaju gotove odgovore.
- Spisak dozvoljenih odluka: model bira sa spiska, a igra izvršava i drži granice.
- Liku se šalje samo ono što on zna. Tajnu koju nije dobio ne može da oda.
- Obični primjeri razgovora u opisu lika. Duhovite izreke prave čudan govor.

## Šta nije radilo

- **Ravan ton.** Ni svađa ni radost ne rastu.
- **Ponavljanje** istih pitanja po tri i četiri puta.
- **Izmišljanje:** imena, mjesta, dan plate, gdje je ko.
- **Prazna obećanja:** „hoću“, a ništa se ne desi.
- **Rečenice koje AI nudi igraču** i **prepričavanje pisanih scena**. Oboje je sporije i lošije od pisanog.
- **Glas:** rečenica koja nastane u trenutku ne može unaprijed da ga dobije.
- **Jezik:** rod, padeži i prirodan govor pucaju dovoljno često da se primijeti.

## Šta iz ovoga slijedi za ovu igru

### Prvo, bez AI-a

Ovo se ugrađuje u likove od početka, jer se kasnije teško dodaje:

- **Ko šta zna.** Svaki događaj ima svjedoke. Lik zna samo ono što je vidio, čuo ili mu je neko rekao, i vijest putuje od jednog do drugog.
- **Pamćenje po liku:** šta se desilo između njega i igrača, kog dana i koliko je važno. Sitnice se zaboravljaju, važno ostaje.
- **Obećanja i dugovi** kao podatak u igri, sa rokom. Ispunjeno i prekršeno se pamti.
- **Svoj dan i svoj cilj.** Lik nešto hoće i sam počinje razgovor o tome.
- **Raspoloženje** koje dolazi iz njegovog dana, a ne samo od igrača.
- **Dnevnik igre** za popravljanje: šta je rečeno, izabrano i šta se promijenilo. Samo na računaru igrača.

### Poslije, gdje AI ima smisla

1. **Pisac prije igre.** Mnogo varijanti kratkih rečenica za prolaznike, komšije, kolege i prodavce, vezanih za sat, vrijeme, mjesto i odnos. Pregledaju se, loše se bace, a dobre uđu kao obične pisane rečenice. Grad tako djeluje živ, a igra radi bez interneta.
2. **Tumač.** Igrač napiše rečenicu, AI samo kaže koja je to od postojećih radnji. Odgovor ostaje pisan.
3. **Misao lika preko noći.** Dok igrač spava, za svakog lika se izabere iz spiska šta ga muči i o čemu će sutra početi. Čekanja nema.
4. **Nevažno ćaskanje** u porukama, bez uticaja na novac, ocjene i odnose.

### Pravila ako AI uđe u igru

1. Igra zna istinu, AI je samo izgovara.
2. Svaka molba: ili se desi, ili lik kaže zašto ne može.
3. Novac, ocjene, posao i odnosi se računaju u igri.
4. Važne scene su pisane.
5. Kad AI ne odgovori, igra ide dalje i igrač to ne primijeti.
6. Igra mora cijela da radi bez interneta i bez ključa.
7. Ključ nikad ne ide u repo ni u stranicu igre. Repo je javan.
8. Igrač zna kad njegove rečenice idu na tuđ server, i to je na početku isključeno.
9. Uputstvo modelu se mijenja samo uz mjerenje na istim razgovorima, prije i poslije.
