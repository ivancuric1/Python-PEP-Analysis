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

## 3. Praćenje jedne promjene

## 4. Tumačenje