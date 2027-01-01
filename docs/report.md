# Analiza PEP procesa
Analiza je provedena nad službenim Python PEP repozitorijem.

Fiksirani commit: e003f7d714e00bf9432f4caffe9b7f8e3a69282d

## 1. Mapa dionika

### 1.1. Dionici i njihove uloge

PEP (Python Enhancement Proposal) je dokument kojim se
predlažu nove funkcionalnosti, promjene i pravila vezana
uz programski jezik Python.

Glavni dionici PEP procesa su:

- **PEP Author** - predlaže promjene, piše PEP i prikuplja povratne informacije.
- **PEP Sponsor** - pomaže autoru tijekom PEP procesa.
- **PEP Editors** - provjeravaju strukturu, format i potpunost prijedloga.
- **Core Developers** - razvijaju Python, pregledavaju kod i biraju Steering Council.
- **Steering Council** - ima konačnu ovlast prihvaćanja ili odbijanja prijedloga.
- **PEP-Delegate** - donosi odluku o prijedlogu prema dodijeljenim ovlastima.
- **Typing Council** - daje preporuke vezane uz sustav tipova.
- **Packaging Council** - sudjeluje u upravljanju procesima vezanim uz pakiranje Python softvera.
- **Python Community** - sudjeluje u raspravama i daje povratne informacije.
- **Krajnji korisnici** - koriste Python i na njih utječu prihvaćene promjene.

U implementaciji prihvaćenih prijedloga mogu sudjelovati
autori prijedloga, glavni razvojni programeri i ostali
suradnici projekta.

Glavni razvojni programeri odgovorni su za odobravanje
promjena izvornog koda i rješavanje problema nastalih
nakon njihova uključivanja. Promjene se pregledavaju,
testiraju i dokumentiraju.

Promjene utječu na korisnike Pythona, autore biblioteka
i razvojne programere drugih implementacija Pythona.

Izvori:

- [PEP 1](https://github.com/python/peps/blob/e003f7d714e00bf9432f4caffe9b7f8e3a69282d/peps/pep-0001.rst) -  PEP Workflow, PEP Audience
- [PEP 13](https://github.com/python/peps/blob/e003f7d714e00bf9432f4caffe9b7f8e3a69282d/peps/pep-0013.rst) - The steering council, The core team.
- [Python Developer's Guide](https://devguide.python.org/core-team/responsibilities/) - Responsibilities
- [Python Developer's Guide](https://devguide.python.org/getting-started/pull-request-lifecycle/) - Lifecycle of a pull request

### 1.2. Donošenje odluka

Konačnu odluku o prihvaćanju ili odbijanju PEP prijedloga
donosi Steering Council, koji se sastoji od pet članova.
Članove vijeća biraju aktivni članovi Core Teama.

Prije donošenja odluke pokušava se postići dogovor između
autora, razvojnih programera i zajednice. Ako je potrebno
glasovanje vijeća, odluka se donosi većinom glasova članova
koji nisu suzdržani.

Steering Council može prenijeti ovlast odlučivanja na
PEP-Delegatea, koji tada odlučuje o konkretnom prijedlogu.

PEP Editors provjeravaju strukturu, format i potpunost
prijedloga, ali ne odlučuju o njegovom konačnom prihvaćanju.

Rasprave o prijedlozima odvijaju se javno, najčešće na
Python Discourse forumu, gdje svi zainteresirani mogu
iznijeti svoje mišljenje.

Članovi vijeća koji su u sukobu interesa moraju biti
suzdržani, a rasprave i glasovanja vijeća trebaju biti
javna kad god je to moguće.

Prije uvođenja Steering Councila glavnu ovlast odlučivanja
imao je Guido van Rossum (BDFL). Nakon njegovog povlačenja
u srpnju 2018. odabran je novi model upravljanja u prosincu
2018. godine.

Izvori:

- [PEP 1](https://github.com/python/peps/blob/e003f7d714e00bf9432f4caffe9b7f8e3a69282d/peps/pep-0001.rst) - Discussing a PEP, PEP Review & Resolution
- [PEP 13](https://github.com/python/peps/blob/e003f7d714e00bf9432f4caffe9b7f8e3a69282d/peps/pep-0013.rst) - The steering council, History
- [Guido van Rossum - Transfer of power](https://mail.python.org/archives/list/python-committers%40python.org/thread/GQONAGWBBFRHVRUPU7RNBM75MHKGUFJN/?sort=date)

### 1.3. Statusi i životni ciklus PEP prijedloga

Svaki PEP ima status koji označava u kojoj se fazi
procesa trenutno nalazi.

Mogući statusi su:

- **Draft** - prijedlog je u izradi i otvoren je za raspravu.
- **Accepted** - prijedlog je prihvaćen.
- **Rejected** - prijedlog je odbijen.
- **Withdrawn** - autor je povukao prijedlog.
- **Deferred** - rad na prijedlogu je odgođen.
- **Provisional** - prijedlog je privremeno prihvaćen i zahtijeva dodatne povratne informacije.
- **Final** - implementacija prijedloga je završena.
- **Active** - dokument je trajno aktivan i nije predviđeno njegovo završavanje.
- **Superseded** - prijedlog je zamijenjen drugim PEP-om.

Postoje tri vrste PEP prijedloga:

- **Standards Track** - predlaže nove funkcionalnosti ili implementacije.
- **Informational** - pruža informacije i smjernice Python zajednici.
- **Process** - opisuje ili predlaže promjene procesa vezanih uz Python.

Tipičan životni ciklus Standards Track PEP prijedloga:

1. Autor predlaže ideju i pokreće raspravu.
2. Pronalazi sponzora ako je potreban.
3. Izrađuje prijedlog sa statusom Draft i šalje ga putem pull requesta.
4. PEP Editors pregledavaju prijedlog i nakon odobrenja dodjeljuju mu broj.
5. Prijedlog se objavljuje u repozitoriju i slijedi javna rasprava.
6. Steering Council ili PEP-Delegate donosi odluku.
7. Ako je prijedlog prihvaćen, slijedi implementacija.
8. Nakon završetka implementacije i uključivanja u glavni repozitorij izvornog koda, prijedlog dobiva status Final.

Ne prolaze svi prijedlozi kroz isti životni ciklus.
Prijedlog može biti odbijen, povučen ili odgođen.
Odgođeni prijedlog može se ponovno vratiti u status Draft.

Privremeno prihvaćeni prijedlog može biti odbijen ili
povučen čak i nakon objave u verziji Pythona.
Prihvaćeni prijedlog također može biti odbijen ili povučen
ako se tijekom implementacije otkriju ozbiljni nedostaci,
ali samo prije objave u verziji Pythona.

Informational i Process PEP-ovi mogu imati status Active
ako se kontinuirano održavaju. Postojeći PEP može biti
zamijenjen drugim PEP-om i dobiti status Superseded.

Glavna razlika između statusa Rejected i Withdrawn je u
tome što kod odbijenog prijedloga odluku donosi nadležno
tijelo ili delegat, dok kod povučenog prijedloga odluku
donosi sam autor.

Izvor:

- [PEP 1](https://github.com/python/peps/blob/e003f7d714e00bf9432f4caffe9b7f8e3a69282d/peps/pep-0001.rst) - PEP Workflow, PEP Header Preamble, PEP Types

## 2. Proces u podacima

### 2.1. Priprema i čišćenje podataka

Učitano je ukupno 749 PEP dokumenata.
Iz svakog dokumenta učitani su broj, naslov, autori, status, vrsta i datum nastanka.
Nisu pronađena nedostajuća polja niti neispravni datumi.
PEP 401 ima status April Fool, zbog toga je isključen iz analize.
Za daljnju analizu preostalo je 748 PEP dokumenata.

#### Čišćenje imena autora

Uklonjene su e-mail adrese i nepotrebni razmaci.
Ispravljeni su različiti zapisi imena istih autora.

Napravljene su sljedeće ispravke:

- Uklonjene su e-mail adrese iz 705 PEP-ova.
- Ispravljeno je ime Marc-André Lemburg u 1 PEP-u.
- Ispravljeno je ime Seth Michael Larson u 2 PEP-a.
- Uklonjen je dvostruki razmak kod imena Mark Williams u 1 PEP-u.
- Uklonjen je nastavak Jr. iz imena Fred L. Drake u 2 PEP-a.
- Izostavljen je autor iz 1 PEP-a jer se radi o grupi ljudi.

Imena istih autora spojena su nakon provjere njihovih e-mail adresa.
PEP 13 nema navedenog pojedinačnog autora, nego
Pythonov razvojni tim i zajednicu. Zbog toga njegov autor nije uključen u statistiku autora.
Nakon čišćenja pronađeno je 370 različitih autora.
Moguće je da postoje još neki različiti zapisi imena istih autora koji nisu pronađeni.
Izvorni PEP dokumenti nisu mijenjani.

Ručno su provjereni sljedeći PEP dokumenti:

- [PEP 401](https://github.com/python/peps/blob/e003f7d714e00bf9432f4caffe9b7f8e3a69282d/peps/pep-0401.rst) - provjera statusa April Fool!
- [PEP 100](https://github.com/python/peps/blob/e003f7d714e00bf9432f4caffe9b7f8e3a69282d/peps/pep-0100.rst) i [PEP 733](https://github.com/python/peps/blob/e003f7d714e00bf9432f4caffe9b7f8e3a69282d/peps/pep-0733.rst) - provjera imena Marc-André Lemburg
- [PEP 761](https://github.com/python/peps/blob/e003f7d714e00bf9432f4caffe9b7f8e3a69282d/peps/pep-0761.rst) i [PEP 770](https://github.com/python/peps/blob/e003f7d714e00bf9432f4caffe9b7f8e3a69282d/peps/pep-0770.rst) - provjera imena Seth Michael Larson
- [PEP 571](https://github.com/python/peps/blob/e003f7d714e00bf9432f4caffe9b7f8e3a69282d/peps/pep-0571.rst) - provjera imena Mark Williams
- [PEP 160](https://github.com/python/peps/blob/e003f7d714e00bf9432f4caffe9b7f8e3a69282d/peps/pep-0160.rst) i [PEP 205](https://github.com/python/peps/blob/e003f7d714e00bf9432f4caffe9b7f8e3a69282d/peps/pep-0205.rst) - provjera imena Fred L. Drake
- [PEP 13](https://github.com/python/peps/blob/e003f7d714e00bf9432f4caffe9b7f8e3a69282d/peps/pep-0013.rst) - provjera autora

### 2.2. Analiza statusa PEP prijedloga

Analizirani su statusi 748 PEP prijedloga.

- Final: 377 (50,40 %)
- Rejected: 131 (17,51 %)
- Withdrawn: 75 (10,03 %)
- Draft: 53 (7,09 %)
- Active: 37 (4,95 %)
- Deferred: 36 (4,81 %)
- Superseded: 25 (3,34 %)
- Accepted: 13 (1,74 %)
- Provisional: 1 (0,13 %)

Najviše prijedloga ima status Final, a najmanje Provisional.

Odbijen je 131 prijedlog, dok je povučeno 75 prijedloga.

### 2.3. Analiza vremena do donošenja odluke

Vrijeme do odluke izračunato je kao razlika između datuma
nastanka PEP-a i datuma promjene statusa u Git povijesti.

Prijedlozi su podijeljeni u tri skupine:

- Accepted: statusi Accepted, Final i Provisional.
- Rejected: status Rejected.
- Withdrawn: status Withdrawn.

Tražen je prvi zabilježeni prijelaz u odgovarajući status.
Za prihvaćene prijedloge tražen je prijelaz u Accepted
ili Provisional.

Početni status bez zabilježene promjene i negativna
trajanja nisu korišteni za određivanje datuma odluke.

Od 748 prijedloga, 597 je odabrano za analizu,
dok je 151 izostavljen zbog trenutnog statusa.

#### Prihvaćeni prijedlozi

- Broj prijedloga: 391
- Pronađen datum: 267
- Nedostaje datum: 124
- Prosjek: 244,13 dana
- Medijan: 104 dana
- Minimum: 0 dana
- Maksimum: 3819 dana

#### Odbijeni prijedlozi

- Broj prijedloga: 131
- Pronađen datum: 127
- Nedostaje datum: 4
- Prosjek: 875,56 dana
- Medijan: 327 dana
- Minimum: 1 dan
- Maksimum: 7761 dan

#### Povučeni prijedlozi

- Broj prijedloga: 75
- Pronađen datum: 73
- Nedostaje datum: 2
- Prosjek: 1446,38 dana
- Medijan: 763 dana
- Minimum: 3 dana
- Maksimum: 8658 dana

#### Ručna provjera

- PEP 572: prihvaćen nakon 133 dana.
- PEP 825: privremeno prihvaćen nakon 204 dana.
- PEP 100: prvi pronađeni status je Final.
- PEP 666: prvi pronađeni status je Rejected.
- PEP 346: prvi pronađeni status je Withdrawn.

Kod posljednja tri prijedloga nije bilo moguće
pouzdano utvrditi datum odluke.

#### Zaključak i ograničenja

Prihvaćeni prijedlozi imaju najkraće, a povučeni
najduže prosječno vrijeme do odluke.
Od 597 prijedloga, za 467 je pronađen datum odluke,
dok je 130 izostavljeno iz izračuna.
Najviše datuma nedostaje kod prihvaćenih prijedloga,
što može utjecati na rezultate usporedbe.
Najmanje su pouzdani rezultati vremena do odluke jer datum
promjene statusa ne mora odgovarati datumu stvarne odluke.

Izvori:

- [PEP 572](https://github.com/python/peps/blob/e003f7d714e00bf9432f4caffe9b7f8e3a69282d/peps/pep-0572.rst)
- [PEP 825](https://github.com/python/peps/blob/e003f7d714e00bf9432f4caffe9b7f8e3a69282d/peps/pep-0825.rst)
- [PEP 100](https://github.com/python/peps/blob/e003f7d714e00bf9432f4caffe9b7f8e3a69282d/peps/pep-0100.rst)
- [PEP 666](https://github.com/python/peps/blob/e003f7d714e00bf9432f4caffe9b7f8e3a69282d/peps/pep-0666.rst)
- [PEP 346](https://github.com/python/peps/blob/e003f7d714e00bf9432f4caffe9b7f8e3a69282d/peps/pep-0346.rst)

### 2.4. Analiza autora

Pronađeno je 370 različitih autora, čija se imena ukupno pojavljuju 1168 puta u PEP prijedlozima.
Kod prijedloga s više autora svaki se autor broji zasebno.

Autori s najviše PEP prijedloga:

- Alyssa Coghlan: 53
- Guido van Rossum: 50
- Barry Warsaw: 45
- Victor Stinner: 35
- Brett Cannon: 34
- Donald Stufft: 23
- Petr Viktorin: 21
- Martin von Löwis: 17
- Steve Dower: 16
- Mark Shannon: 15

Udio najaktivnijih autora:

- Top 1: 4,54 %
- Top 5: 18,58 %
- Top 10: 26,46 %

Samo jedan PEP napisao je 201 autor (54,32 %).

#### Novi autori

Za svakog autora pronađena je godina nastanka njegovog prvog PEP-a.

Najviše novih autora zabilježeno je 2023. godine (27),
2025. godine (25) i 2003. godine (23).

Ručnom provjerom PEP-a 248 utvrđeno je da dokument
potječe iz 1996. godine, prije uvođenja PEP procesa.
Zbog toga su dva autora evidentirana u 1996. godini.
Podaci su zadržani bez promjena.

Izvor:
[PEP 248](https://github.com/python/peps/blob/e003f7d714e00bf9432f4caffe9b7f8e3a69282d/peps/pep-0248.rst)

### 2.5. Promjena upravljanja Pythonom

Uspoređena su dva razdoblja od sedam godina prije
i nakon uvođenja Steering Councila.

Godina 2018. izostavljena je zbog promjene upravljanja,
a 2026. zbog nepotpunih podataka za tu godinu.

#### Prije promjene (2011. - 2017.)

- Broj PEP-ova: 180
- Broj različitih autora: 104
- Prosječan broj PEP-ova godišnje: 25,71
- Final: 55,56 %
- Rejected: 13,89 %
- Withdrawn: 13,89 %

#### Nakon promjene (2019. - 2025.)

- Broj PEP-ova: 237
- Broj različitih autora: 187
- Prosječan broj PEP-ova godišnje: 33,86
- Final: 54,85 %
- Rejected: 12,24 %
- Withdrawn: 7,17 %

Udio povučenih prijedloga se smanjio, dok je udio
prijedloga sa statusom Final ostao sličan.

Statusi predstavljaju stanje na fiksiranom commitu.
Noviji prijedlozi imali su manje vremena za završetak
procesa.

Rezultati pokazuju veće sudjelovanje autora nakon
promjene upravljanja, ali ne dokazuju da je promjena
upravljanja uzrokovala taj rast.

## 3. Životni ciklus - PEP 498

### 3.1. Nastanak prijedloga

Za analizu životnog ciklusa odabran je PEP 498 (Literal String Interpolation).
Autor prijedloga je Eric V. Smith. Prijedlog pripada vrsti Standards Track i ima status Final.

Cilj prijedloga bio je omogućiti jednostavnije formatiranje stringova korištenjem f-stringova.
F-stringovi omogućuju umetanje varijabli i izraza izravno unutar stringova.

U raspravu su se uključili Eric V. Smith i Guido van Rossum.
Mike Miller je 20. srpnja 2015. na mailing listi Python-ideas
predložio jednostavniju sintaksu za formatiranje stringova.
Raspravljali su o sintaksi i mogućnostima implementacije.
Guido van Rossum je 21. srpnja 2015. potaknuo Erica da
napiše formalni PEP prijedlog.

PEP 498 nastao je 1. kolovoza 2015., a prvi zapis sa statusom Draft u Git repozitoriju
zabilježen je 7. kolovoza 2015.

Izvori:

- [PEP 498](https://github.com/python/peps/blob/e003f7d714e00bf9432f4caffe9b7f8e3a69282d/peps/pep-0498.rst)
- [PEP 215](https://github.com/python/peps/blob/e003f7d714e00bf9432f4caffe9b7f8e3a69282d/peps/pep-0215.rst)
- [Početna rasprava Mikea Millera](https://mail.python.org/pipermail/python-ideas/2015-July/034657.html)
- [Rasprava od 20. srpnja 2015.](https://mail.python.org/pipermail/python-ideas/2015-July/034701.html)
- [Rasprava od 21. srpnja 2015.](https://mail.python.org/pipermail/python-ideas/2015-July/034729.html)
- [Prvi zapis PEP-a 498](https://github.com/python/peps/commit/0405ad7da65aadc83ffeb0cbd8b97335ac61fbc9)

### 3.2. Rasprave o prijedlogu

Nakon nastanka PEP-a 498 rasprave su se nastavile na mailing listi Python-dev.

Victor Stinner je 10. kolovoza 2015. iznio primjedbe
vezane uz način implementacije i performanse f-stringova.
Eric V. Smith objasnio je način obrade f-stringova
i smatrao da prvo treba odlučiti o funkcionalnosti,
a zatim o optimizaciji performansi.

Victor Stinner je 11. kolovoza 2015. predložio uklanjanje
posebnog pravila za zanemarivanje početnih razmaka unutar izraza.
Eric je obrazložio da razmaci mogu biti korisni za poravnavanje koda.

Izvori:

- [Victor Stinner - rasprava o implementaciji](https://mail.python.org/pipermail/python-dev/2015-August/141170.html)
- [Odgovor Erica V. Smitha](https://mail.python.org/pipermail/python-dev/2015-August/141171.html)
- [Victor Stinner - rasprava o razmacima](https://mail.python.org/pipermail/python-dev/2015-August/141191.html)
- [Odgovor Erica V. Smitha](https://mail.python.org/pipermail/python-dev/2015-August/141194.html)

### 3.3. Donošenje odluke

Konačnu odluku o prihvaćanju PEP-a 498 donio je
Guido van Rossum, koji je tada imao ulogu BDFL-a.

Odluka je javno objavljena 9. rujna 2015. na mailing listi Python-dev.
Guido je prihvatio prijedlog i zahvalio autoru i ostalim sudionicima rasprave.

U Git povijesti promjena statusa iz Draft u Accepted zabilježena je 8. rujna 2015.
Od datuma nastanka prijedloga do promjene statusa prošlo je 38 dana.

Izvori:

- [Službena odluka o prihvaćanju PEP-a 498](https://mail.python.org/pipermail/python-dev/2015-September/141526.html)
- [Promjena statusa u Accepted](https://github.com/python/peps/commit/5572aeccab0873fd9aca9325ded9ee488107dcd1)

### 3.4. Implementacija

Eric V. Smith otvorio je issue #24965 30. kolovoza 2015. za implementaciju PEP-a 498 u CPythonu.

Rad na implementaciji započeo je prije službenog prihvaćanja prijedloga.
U pregledu koda sudjelovao je Martin Panter.

Implementacija je unesena u izvorni kod CPythona 19. rujna 2015., a issue je zatvoren
sa statusom Closed i oznakom Fixed.

Eric je otvorio zaseban issue #25179 za izradu dokumentacije.

Izvori:

- [Zadatak implementacije PEP-a 498](https://bugs.python.org/issue24965)
- [Zapis unosa implementacije u CPython](https://bugs.python.org/issue24965#msg251100)
- [Otvaranje zadatka za dokumentaciju](https://bugs.python.org/issue24965#msg251102)

### 3.5. Objava

Python 3.6.0 službeno je objavljen 23. prosinca 2016.
U toj verziji f-stringovi postali su dostupni korisnicima.

U službenoj dokumentaciji novih funkcionalnosti Pythona 3.6 naveden je PEP 498.
Dokumentacija opisuje korištenje f-stringova i navodi Erica V. Smitha kao autora i implementatora.

U Git repozitoriju promjena statusa iz Accepted u Final
zabilježena je 15. travnja 2017., nekoliko mjeseci
nakon službene objave Pythona 3.6.0.

Izvori:

- [Objava Pythona 3.6.0](https://www.python.org/downloads/release/python-360/)
- [Nove funkcionalnosti Pythona 3.6](https://docs.python.org/3.6/whatsnew/3.6.html#pep-498-formatted-string-literals)
- [Promjena statusa u Final](https://github.com/python/peps/commit/e0adf8405575da6987234d03bc12a5688e97c89c)

### 3.6. Uloge sudionika i usporedba s općim procesom

U razvoju PEP-a 498 sudjelovali su:

- Mike Miller - pokretač početne rasprave.
- Eric V. Smith - autor prijedloga i implementator.
- Guido van Rossum - donositelj konačne odluke.
- Victor Stinner - iznošenje tehničkih primjedbi.
- Martin Panter - pregled koda.
- Python zajednica - sudjelovanje u javnim raspravama.
- Krajnji korisnici - korištenje nove funkcionalnosti.

Životni ciklus PEP-a 498 uglavnom odgovara općem
procesu opisanom u prvom poglavlju izvještaja.

Prijedlog je nastao iz javne rasprave, nakon koje
je izrađen formalni PEP dokument. Uslijedile su dodatne rasprave, prihvaćanje prijedloga,
implementacija i objava nove funkcionalnosti.

Rad na implementaciji započeo je prije službenog prihvaćanja prijedloga.

Glavna razlika u odnosu na današnji proces je način donošenja konačne odluke.
U slučaju PEP-a 498 odluku je donio BDFL, dok danas tu ovlast ima Steering Council.

## 4. Tumačenje

### 4.1. Raspodjela moći i donošenje odluka

Prema PEP-u 1 i PEP-u 13, sudjelovanje u razvoju Pythona ne znači da svi sudionici imaju jednake ovlasti.
Autori mogu predlagati promjene, a zajednica može sudjelovati u raspravama i iznositi primjedbe.
Prije promjene modela upravljanja konačnu ovlast imao je BDFL. Danas tu ovlast ima Steering Council,
koji donošenje odluka može delegirati drugim osobama ili tijelima.

Primjer PEP-a 498 iz trećeg poglavlja pokazuje da je u razvoju prijedloga sudjelovalo više osoba,
ali je konačnu odluku o prihvaćanju donio Guido van Rossum.
Rezultati analize autora iz drugog poglavlja pokazuju da deset najaktivnijih autora čini 26,46 % ukupnih autorstava.
Ipak, veći broj autorstava ne znači nužno i veću moć odlučivanja.

Iz toga se može zaključiti da je sudjelovanje u razvoju Pythona raspoređeno među većim brojem osoba,
dok je formalna moć odlučivanja koncentrirana među osobama i tijelima koja imaju odgovarajuće ovlasti.

### 4.2. Otvorenost procesa i sudjelovanje zajednice

Prema PEP-u 1, svatko može predložiti promjenu i sudjelovati u javnim raspravama.
Primjer PEP-a 498 pokazuje da se prijedlog tijekom rasprava mijenjao na temelju povratnih informacija.

Analizom je pronađeno 370 različitih autora, od kojih je 201 sudjelovao u samo jednom prijedlogu.
To pokazuje da autorstvo nije ograničeno na malu skupinu stalnih autora.

Proces je otvoren za sudjelovanje zajednice, ali konačne odluke donose ovlaštene osobe ili tijela.
Broj autora ne pokazuje koliko je zajednica utjecala na pojedine odluke.

### 4.3. Trajanje procesa

Rasprave, izmjene prijedloga i donošenje odluka mogu usporiti PEP proces.
Medijan vremena do prihvaćanja iznosi 104 dana, do odbijanja 327 dana, a do povlačenja 763 dana.
Primjer PEP-a 498 pokazuje da rasprave i izmjene pomažu poboljšati prijedlog prije prihvaćanja.
Rezultati pokazuju razlike u trajanju procesa, ali ne i točne razloge kašnjenja.

### 4.4. Promjena modela upravljanja

Guido van Rossum povukao se s uloge BDFL-a 2018. godine nakon rasprava o PEP-u 572.
Prema PEP-u 13, novi model upravljanja temelji se na vijeću od pet članova.
Time je odgovornost za donošenje odluka raspoređena na više osoba.
Promjena se može protumačiti kao način smanjenja ovisnosti projekta o
jednoj osobi i osiguravanja nastavka razvoja Pythona.

### 4.5. Rezultati nakon promjene modela upravljanja

Nakon promjene modela upravljanja broj prijedloga porastao je sa 180 na 237,
a broj različitih autora sa 104 na 187. Veći broj autora i prijedloga pokazuje rast sudjelovanja,
dok je udio prijedloga sa statusom Final ostao sličan. Rezultati su u skladu s idejom šireg sudjelovanja,
ali ne dokazuju da je promjena modela upravljanja uzrokovala taj rast. Noviji prijedlozi imali su manje
vremena za završetak životnog ciklusa, što također utječe na usporedbu statusa.