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
