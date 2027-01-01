# Dnevnik rada


## 1. Provjera potrebnih alata

```powershell
python --version
git --version
code --version
docker --version
```


## 2. Kreiranje projekta

Kreiran je GitHub repozitorij Python-PEP-Analysis.

Pokrenute naredbe:

```powershell
cd $HOME
mkdir Python-PEP-Analysis
cd Python-PEP-Analysis
git init -b main
code .
```

Za izradu projekta odabran je Python zbog jednostavnog
čitanja datoteka i obrade podataka.


## 3. Kreiranje strukture projekta

Kreiran je direktorij za dokumentaciju i programski kod.

Pokrenute naredbe:

```powershell
mkdir docs
mkdir src

New-Item README.md
New-Item LICENSE
New-Item .gitignore
New-Item .gitattributes
New-Item .editorconfig
New-Item pyproject.toml
New-Item requirements.txt

New-Item docs/report.md
New-Item docs/worklog.md
New-Item docs/links.md

New-Item src/main.py
New-Item src/parser.py
New-Item src/analysis.py
```

Programski kod podijeljen je u tri datoteke radi bolje preglednosti.


## 4. Dodavanje licence

Odabrana je MIT licenca zbog jednostavnosti i mogućnosti
slobodnog korištenja programskog koda.


## 5. Instalacija i konfiguracija Ruff alata

Kreirano je virtualno okruženje i instaliran je Ruff
za provjeru kvalitete i formatiranje koda.

Pokrenute naredbe:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install ruff
ruff --version
```

Ispravnost konfiguracije provjerena je naredbama:

```powershell
ruff check .
ruff format --check .
```

## 6. Prvi Git commit

Kreiran je prvi commit i lokalni repozitorij povezan je
s GitHub repozitorijem.

Pokrenute naredbe:

```powershell
git status
git add .
git commit -m "Initialize project structure and configuration"
git remote add origin https://github.com/ivancuric1/Python-PEP-Analysis.git
git push -u origin main
```

## 7. Kloniranje PEP repozitorija

Kloniran je službeni Python PEP repozitorij s potpunom Git povijesti.

Pokrenute naredbe:

```powershell
git clone https://github.com/python/peps.git data/peps
git -C data/peps rev-parse HEAD
$pepCommit = git -C data/peps rev-parse HEAD
git -C data/peps checkout --detach $pepCommit
git -C data/peps status
git -C data/peps rev-parse --is-shallow-repository
```

Fiksirani commit: e003f7d714e00bf9432f4caffe9b7f8e3a69282d

Commit je fiksiran radi ponovljivosti rezultata analize.
Identifikator commita spremljen je u README.md, report.md
i main.py.

Kreiran je drugi Git commit.

```powershell
git add .
git commit -m "Pin Python PEP repository commit"
git push
```

## 8. Analiza dionika i PEP procesa

- Proučeni su službeni dokumenti PEP 1 i PEP 13.
- Identificirani su glavni dionici i njihove uloge.
- Analiziran je način donošenja odluka.
- Opisana je promjena modela upravljanja Pythonom.
- Analizirane su vrste i statusi PEP prijedloga.
- Opisan je životni ciklus PEP prijedloga.
- Objašnjena je razlika između statusa Rejected i Withdrawn.
- Proučena je dokumentacija Python Developer's Guide.
- Popunjeno je prvo poglavlje datoteke docs/report.md.
- Korišteni izvori evidentirani su u datoteci docs/links.md.

Za PEP dokumente korištene su poveznice na fiksirani commit
kako bi izvori odgovarali verziji repozitorija koja se analizira.

Izvršene su provjere kvalitete i formatiranja koda:

```powershell
ruff check .
ruff format --check .
```

Pronađena je nepravilnost u formatiranju datoteke src/main.py,
koja je ispravljena naredbom:

```powershell
ruff format .
```

Ponovno su pokrenute provjere:

```powershell
ruff check .
ruff format --check .
```

Obje provjere uspješno su prošle.


## 9. Implementacija parsera

Pregledana je struktura PEP datoteka i njihovih zaglavlja.
Pronađeno je ukupno 749 PEP datoteka.
U zapisu autora i polja Resolution uočene su razlike.
U datoteci src/parser.py implementirane su funkcije za
učitavanja PEP datoteka i čitanje zaglavlja.
Za dohvaćanje podataka korištene su Git naredbe ls-tree
i show kako bi se čitali podaci iz fiksiranog commita.
Parser je povezan s datotekom src/main.py.

Program je pokrenut naredbom:
```powershell
python src/main.py
```

Učitano je 749 PEP datoteka.
Radi provjere učitani su podaci prvih pet prijedloga.

Pokrenute su naredbe:

```powershell
ruff format src/
ruff check .
ruff format --check .
```

Obje provjere uspješno su prošle.


## 10. Čišćenje podataka

U datoteku src/parser.py dodane su funkcije za provjeru i čišćenje podataka.
Provjerena su nedostajuća polja, statusi, datumi i imena autora.
Učitano je 749 PEP dokumenata. PEP 401 isključen je
iz analize jer ima status April Fool!
Uklonjene su e-mail adrese i nepotrebni razmaci.
Ispravljeni su različiti zapisi imena istih autora.

Za ručnu provjeru korištene su naredbe:

```powershell
git -C data/peps show e003f7d714e00bf9432f4caffe9b7f8e3a69282d:peps/pep-0401.rst

git --no-pager -C data/peps grep -n -E "Marc-Andr.*Lemburg" e003f7d714e00bf9432f4caffe9b7f8e3a69282d -- peps/

git --no-pager -C data/peps grep -n -E "Seth (Michael )?Larson" e003f7d714e00bf9432f4caffe9b7f8e3a69282d -- peps/

git --no-pager -C data/peps grep -n "Mark  Williams" e003f7d714e00bf9432f4caffe9b7f8e3a69282d -- peps/

git --no-pager -C data/peps grep -n -F "Jr." e003f7d714e00bf9432f4caffe9b7f8e3a69282d -- peps/

git --no-pager -C data/peps grep -n "The Python core team and community" e003f7d714e00bf9432f4caffe9b7f8e3a69282d -- peps/
```

Kod spremanja rezultata u tekstualnu datoteku pojavio se
problem s prikazom posebnih znakova.

Problem je riješen korištenjem UTF-8 kodiranja:

```powershell
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
python -X utf8 src/main.py | Out-File -Encoding utf8 results-check.txt
Get-Content results-check.txt -Encoding UTF8 -TotalCount 40
```

Nakon čišćenja preostalo je 748 PEP dokumenata.
Broj različitih zapisa autora smanjen je s 374 na 370.
Rezultati čišćenja zapisani su u docs/report.md,
a korišteni izvori dodani su u docs/links.md.

Kod je provjeren naredbama:

```powershell
ruff format .
ruff check .
ruff format --check .
```

Provjere su prošle bez grešaka.


## 11. Analiza statusa PEP prijedloga

U datoteku src/analysis.py dodana je funkcija za
brojanje PEP prijedloga prema statusu i računanje postotaka.
Funkcija je povezana s glavnim programom u src/main.py.

Program je pokrenut naredbom:

```powershell
python src/main.py
```

Za prikaz samo rezultata analize korištene su naredbe:

```powershell
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
python -X utf8 src/main.py | Select-Object -Last 10
```

Provjereno je da je zbroj svih statusa jednak broju
PEP dokumenata nakon čišćenja (748).

Najviše prijedloga ima status Final (377).
Odbijen je 131 prijedlog, a povučeno je 75 prijedloga.

Rezultati su zapisani u docs/report.md.

Kod je provjeren naredbama:

```powershell
ruff format .
ruff check .
ruff format --check .
```
Sve provjere prošle su bez grešaka.


## 12. Analiza vremena do odluke

Dodane su funkcije za dohvaćanje povijesti statusa i izračun vremena do odluke.

Git povijest pregledana je naredbom:

```powershell
git --no-pager -C data/peps log --follow --format="COMMIT %H %as" -p -G "^Status:" e003f7d714e00bf9432f4caffe9b7f8e3a69282d -- peps/pep-0572.rst
```

Istom naredbom provjereni su i PEP-ovi 100, 825, 666 i 346.

Tijekom izvršavanja pojavio se UnicodeDecodeError.
Problem je riješen dodavanjem errors="replace" u funkciju run_git().

Dodano je prikazivanje napretka tijekom analize.
Nakon ručne provjere PEP-a 825 metoda je proširena na status Provisional.

Program je ponovno pokrenut naredbom:

```powershell
python -X utf8 src/main.py
```

Od 597 odabranih prijedloga pronađeno je 467 datuma odluke, dok je 130 izostavljeno iz izračuna.

Prosječno vrijeme do odluke:

- Accepted: 244,13 dana
- Rejected: 875,56 dana
- Withdrawn: 1446,38 dana

## 13. Analiza autora i promjene upravljanja

U datoteku `analysis.py` dodane su funkcije za analizu
autora, novih autora po godinama i promjene upravljanja.

Pronađeno je 370 različitih autora, čija se imena
ukupno pojavljuju 1168 puta u PEP prijedlozima.
Izračunat je udio najaktivnijih autora i broj autora
koji su sudjelovali u samo jednom prijedlogu.
Za analizu novih autora korištena je godina nastanka prvog PEP-a svakog autora.
Dodatno je provjeren PEP 248 zbog datuma nastanka iz 1996. godine.

Korištene naredbe:

```powershell
git --no-pager -C data/peps grep -n -E "^Created:.*1996" e003f7d714e00bf9432f4caffe9b7f8e3a69282d -- peps/

git --no-pager -C data/peps show e003f7d714e00bf9432f4caffe9b7f8e3a69282d:peps/pep-0248.rst | Select-Object -First 60
```

Utvrđeno je da je dokument nastao prije uvođenja PEP procesa pa je izvorni datum zadržan.
Za analizu promjene upravljanja uspoređena su razdoblja od 2011. do 2017. i od 2019. do 2025.
Nove funkcije povezane su s datotekom `main.py` i zasebno testirane.
Dobiveni rezultati dodani su u poglavlja 2.4 i 2.5 izvještaja.

Pokrenut je cijeli program i potvrđeno je da svi
rezultati odgovaraju prethodnim analizama.

```powershell
python -X utf8 src/main.py
ruff format .
ruff check .
git diff --check
```

## 14. Analiza životnog ciklusa PEP-a 498

Za detaljnu analizu životnog ciklusa odabran je PEP 498.

Pregledani su PEP 498 i raniji PEP 215 na fiksiranom commitu repozitorija.

Korištene naredbe:

```powershell
git --no-pager -C data/peps show e003f7d714e00bf9432f4caffe9b7f8e3a69282d:peps/pep-0498.rst | Select-Object -First 100

git --no-pager -C data/peps show e003f7d714e00bf9432f4caffe9b7f8e3a69282d:peps/pep-0215.rst | Select-Object -First 80

git --no-pager -C data/peps log --follow --format="COMMIT %H %as" -p -G "^Status:" e003f7d714e00bf9432f4caffe9b7f8e3a69282d -- peps/pep-0498.rst | Select-String -Pattern "^COMMIT", "^[+-]Status:"
```

Pregledom Git povijesti utvrđeni su datumi promjena statusa:

- Draft: 7. kolovoza 2015.
- Accepted: 8. rujna 2015.
- Final: 15. travnja 2017.

Pregledane su javne rasprave na mailing listama Python-ideas i Python-dev.

Pronađena je službena odluka o prihvaćanju prijedloga
te je pregledan zadatak implementacije u CPythonu.

Datum objave provjeren je na službenoj stranici Pythona,
a dostupnost f-stringova potvrđena je u dokumentaciji novih funkcionalnosti Pythona 3.6.

Analizirane su uloge sudionika i napravljena je usporedba s općim PEP procesom.

Rezultati analize zapisani su u trećem poglavlju datoteke docs/report.md.

## 15. Tumačenje rezultata

- Dovršeno četvrto poglavlje izvještaja.
- Povezani rezultati prethodnih triju poglavlja.
- Objašnjeno donošenje odluka i sudjelovanje zajednice.
- Protumačeni rezultati prije i nakon promjene upravljanja.
- Opisana ograničenja analize.

## 16. Testiranje na Linuxu

Projekt je testiran u Docker kontejneru na Debianu 13.4.

Priprema kontejnera:

```bash
docker pull python:3.14.3-slim
docker run -it --name pep-linux-test python:3.14.3-slim bash
apt-get update
apt-get install -y --no-install-recommends git ca-certificates
```

Stvaranje običnog korisnika:

```bash
useradd -m -s /bin/bash student
su - student
```

Kloniranje projekta i instalacija ovisnosti:

```bash
git clone https://github.com/ivancuric1/Python-PEP-Analysis.git
cd Python-PEP-Analysis
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Kloniranje PEP repozitorija:

```bash
git clone https://github.com/python/peps.git data/peps
git -C data/peps checkout --detach e003f7d714e00bf9432f4caffe9b7f8e3a69282d
git -C data/peps rev-parse HEAD
git -C data/peps rev-parse --is-shallow-repository
```

Pokretanje analize i provjera koda:

```bash
python -X utf8 src/main.py
ruff format --check .
ruff check .
git diff --check
git status
git status --short --ignored
```

Rezultati testiranja:

- Projekt je uspješno pokrenut bez root ovlasti.
- Rezultati analize jednaki su rezultatima na Windowsu.
- Ruff provjere prošle su bez grešaka.
- Git ignorira preuzete i generirane datoteke.
- Nije bilo izmjena praćenih datoteka.

## 17. Završna provjera projekta

- Ponovno je kloniran i testiran projekt na Linuxu prema uputama iz README-a.
- Dobiveni su isti rezultati analize.