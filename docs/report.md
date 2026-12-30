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
Broj različitih zapisa autora smanjen je s 374 na 370.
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
Odbijenih prijedloga ima 56 više nego povučenih.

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

Broj prijedloga povećao se za 31,67 %, a broj
različitih autora za 79,81 %.

Udio povučenih prijedloga se smanjio, dok je udio
prijedloga sa statusom Final ostao sličan.

Statusi predstavljaju stanje na fiksiranom commitu.
Noviji prijedlozi imali su manje vremena za završetak
procesa.

Rezultati pokazuju veće sudjelovanje autora nakon
promjene upravljanja, ali ne dokazuju da je promjena
upravljanja uzrokovala taj rast.



## 3. Praćenje jedne promjene

## 4. Tumačenje