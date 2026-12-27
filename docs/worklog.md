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
