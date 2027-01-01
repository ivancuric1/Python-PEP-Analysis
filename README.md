# Python PEP Analysis

## Opis projekta

Projekt analizira proces predlaganja i donošenja odluka
o promjenama programskog jezika Python.

## Glavni rezultati

- Analizirano je 748 PEP prijedloga.
- 377 prijedloga ima status Final, 131 Rejected i 75 Withdrawn.
- Pronađeno je 370 različitih autora.
- Medijan vremena do prihvaćanja iznosi 104 dana, do odbijanja 327 dana, a do povlačenja 763 dana.
- Nakon promjene modela upravljanja broj prijedloga porastao je sa 180 na 237, a broj autora sa 104 na 187.

Detaljna analiza nalazi se u [izvještaju](docs/report.md).

## Izvor podataka

Repozitorij: https://github.com/python/peps

Fiksirani commit: e003f7d714e00bf9432f4caffe9b7f8e3a69282d

## Potrebni alati

- Python 3.14.3
- pip 25.3
- Git 2.47.3
- Ruff 0.17.8

Projekt je testiran na Debian GNU/Linux 13.4 (trixie).

## Pokretanje projekta

Naredbe za pokretanje projekta na Linuxu:

Kloniranje projekta:

```bash
git clone https://github.com/ivancuric1/Python-PEP-Analysis.git
cd Python-PEP-Analysis
```

Stvaranje virtualnog okruženja i instalacija ovisnosti:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Kloniranje PEP repozitorija i postavljanje fiksiranog commita:

```bash
git clone https://github.com/python/peps.git data/peps
git -C data/peps checkout --detach e003f7d714e00bf9432f4caffe9b7f8e3a69282d
```

Provjera:

```bash
git -C data/peps rev-parse HEAD
git -C data/peps rev-parse --is-shallow-repository
```

Pokretanje analize:

```bash
python -X utf8 src/main.py
```

## Provjera kvalitete koda

```bash
ruff format --check .
ruff check .
```

## Struktura projekta

- `src/main.py` - pokretanje analize
- `src/parser.py` - učitavanje i čišćenje podataka
- `src/analysis.py` - analiza podataka
- `docs/report.md` - izvještaj
- `docs/worklog.md` - dnevnik rada
- `docs/links.md` - korišteni izvori
- `requirements.txt` - ovisnosti
- `pyproject.toml` - Ruff konfiguracija