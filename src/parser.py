import re
import subprocess
from datetime import datetime


def parse_header(content):
    header = {}
    current_key = None

    for line in content.splitlines():
        if not line.strip():
            break

        if line.startswith((" ", "\t")):
            if current_key is not None:
                header[current_key] += " " + line.strip()

        elif ":" in line:
            key, value = line.split(":", 1)
            current_key = key.strip()
            header[current_key] = value.strip()

    return header


def run_git(repo_path, args):
    result = subprocess.run(
        ["git", "-C", str(repo_path), *args],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=True,
    )

    return result.stdout


def load_peps(repo_path, commit):
    files = run_git(
        repo_path,
        ["ls-tree", "-r", "--name-only", commit, "peps/"],
    )

    peps = []

    for file in files.splitlines():
        if not re.fullmatch(r"peps/pep-\d+\.rst", file):
            continue

        content = run_git(repo_path, ["show", f"{commit}:{file}"])
        header = parse_header(content)
        header["File"] = file

        peps.append(header)

    return peps


def check_missing_fields(peps):
    fields = ["PEP", "Title", "Author", "Status", "Type", "Created"]

    for field in fields:
        missing = []

        for pep in peps:
            if not pep.get(field):
                missing.append(pep["File"])

        print(f"{field}: {len(missing)}")

        for file in missing:
            print(" ", file)


def check_statuses(peps):
    valid_statuses = [
        "Draft",
        "Active",
        "Accepted",
        "Provisional",
        "Deferred",
        "Rejected",
        "Withdrawn",
        "Final",
        "Superseded",
    ]

    invalid = []

    for pep in peps:
        if pep.get("Status") not in valid_statuses:
            invalid.append(pep)

    print("Broj neispravnih statusa:", len(invalid))

    for pep in invalid:
        print(pep["File"], pep.get("Status"))


def check_dates(peps):
    invalid = []

    for pep in peps:
        try:
            datetime.strptime(pep["Created"], "%d-%b-%Y")
        except ValueError, KeyError:
            invalid.append(pep)

    print("Broj neispravnih datuma:", len(invalid))

    for pep in invalid:
        print(pep["File"], pep.get("Created"))


def parse_authors(value):
    value = re.sub(r"<[^>]*>", "", value)
    value = value.replace("Fred L. Drake, Jr.", "Fred L. Drake")

    authors = []

    for author in value.split(","):
        author = " ".join(author.split())

        if author == "Marc-Andre Lemburg":
            author = "Marc-André Lemburg"

        if author == "Seth Larson":
            author = "Seth Michael Larson"

        if author == "The Python core team and community":
            continue

        if author:
            authors.append(author)

    return authors


def check_authors(peps):
    with_email = 0
    empty = 0

    for pep in peps:
        if "<" in pep["Author"] and ">" in pep["Author"]:
            with_email += 1

        if not parse_authors(pep["Author"]):
            empty += 1
            print(pep["File"])

    print("PEP prijedlozi s e-mail adresama:", with_email)
    print("PEP prijedlozi bez autora nakon čišćenja:", empty)


def clean_peps(peps):
    cleaned = []

    for pep in peps:
        if pep["PEP"] != "401":
            cleaned.append(pep)

    return cleaned


def check_author_names(peps):
    authors = set()

    for pep in peps:
        for author in parse_authors(pep["Author"]):
            authors.add(author)

    print("Broj različitih zapisa autora:", len(authors))

    for author in sorted(authors, key=str.lower):
        print(author)


def check_author_changes(peps):
    names = [
        "Marc-Andre Lemburg",
        "Seth Larson",
        "Mark  Williams",
        "Fred L. Drake, Jr.",
        "The Python core team and community",
    ]

    for name in names:
        count = 0

        for pep in peps:
            if name in pep["Author"]:
                count += 1

        print(f"{name}: {count}")
