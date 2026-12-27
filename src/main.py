from pathlib import Path

from parser import load_peps

PEP_COMMIT = "e003f7d714e00bf9432f4caffe9b7f8e3a69282d"
REPO_PATH = Path(__file__).resolve().parent.parent / "data" / "peps"


def main():
    peps = load_peps(REPO_PATH, PEP_COMMIT)

    print("Broj učitanih PEP prijedloga:", len(peps))

    for pep in peps[:5]:
        print(pep.get("PEP"), pep.get("Title"), pep.get("Status"))


if __name__ == "__main__":
    main()
