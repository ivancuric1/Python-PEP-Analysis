from pathlib import Path

from analysis import (
    analyze_authors,
    analyze_decision_times,
    analyze_governance,
    analyze_new_authors,
    analyze_statuses,
)
from parser import (
    check_author_changes,
    check_author_names,
    check_authors,
    check_dates,
    check_missing_fields,
    check_statuses,
    clean_peps,
    load_peps,
)

PEP_COMMIT = "e003f7d714e00bf9432f4caffe9b7f8e3a69282d"
REPO_PATH = Path(__file__).resolve().parent.parent / "data" / "peps"


def main():
    peps = load_peps(REPO_PATH, PEP_COMMIT)

    print("Broj učitanih PEP prijedloga:", len(peps))

    print("\nNedostajuća polja:")
    check_missing_fields(peps)

    print("\nProvjera statusa:")
    check_statuses(peps)

    print("\nProvjera datuma:")
    check_dates(peps)

    print("\nProvjera autora:")
    check_authors(peps)

    cleaned = clean_peps(peps)

    print("\nČišćenje podataka:")
    print("Broj isključenih prijedloga:", len(peps) - len(cleaned))
    print("Broj prijedloga za analizu:", len(cleaned))

    print("\nIspravke imena autora:")
    check_author_changes(cleaned)

    print("\nPopis autora:")
    check_author_names(cleaned)

    analyze_statuses(cleaned)
    analyze_decision_times(cleaned, REPO_PATH, PEP_COMMIT)
    analyze_authors(cleaned)
    analyze_new_authors(cleaned)
    analyze_governance(cleaned)


if __name__ == "__main__":
    main()
