from collections import Counter
from datetime import datetime
from statistics import mean, median

from parser import parse_authors, run_git


def analyze_statuses(peps):
    statuses = Counter()

    for pep in peps:
        statuses[pep["Status"]] += 1

    total = len(peps)

    print("\nAnaliza statusa:")

    for status, count in statuses.most_common():
        percentage = count / total * 100
        print(f"{status}: {count} ({percentage:.2f}%)")


def get_status_history(repo_path, commit, file):
    history = run_git(
        repo_path,
        [
            "log",
            "--follow",
            "--format=COMMIT %H %as",
            "-p",
            "-G",
            "^Status:",
            commit,
            "--",
            file,
        ],
    )

    changes = []
    date = None

    for line in history.splitlines():
        if line.startswith("COMMIT "):
            date = datetime.strptime(line.split()[2], "%Y-%m-%d")

        elif line.startswith("+Status:"):
            status = line.split(":", 1)[1].strip()
            changes.append((date, status))

    changes.reverse()

    return changes


def get_decision_days(pep, repo_path, commit, target_status):
    created = datetime.strptime(pep["Created"], "%d-%b-%Y")

    history = get_status_history(
        repo_path,
        commit,
        pep["File"],
    )

    if target_status == "Accepted":
        target_statuses = ["Accepted", "Provisional"]
    else:
        target_statuses = [target_status]

    if history and history[0][1] in target_statuses:
        return None

    for i in range(1, len(history)):
        date, status = history[i]
        previous_status = history[i - 1][1]

        if status in target_statuses and previous_status not in target_statuses:
            days = (date - created).days

            if days >= 0:
                return days

    return None


def analyze_decision_times(peps, repo_path, commit):
    groups = {
        "Accepted": [],
        "Rejected": [],
        "Withdrawn": [],
    }

    missing = Counter()

    for i, pep in enumerate(peps, start=1):
        if i % 25 == 0:
            print(f"Completed: {i}/{len(peps)}", flush=True)

        status = pep["Status"]

        if status in ["Accepted", "Final", "Provisional"]:
            target_status = "Accepted"
        elif status in ["Rejected", "Withdrawn"]:
            target_status = status
        else:
            continue

        days = get_decision_days(
            pep,
            repo_path,
            commit,
            target_status,
        )

        if days is None:
            missing[target_status] += 1
            print(f"Nedostaje datum: PEP {pep['PEP']} ({status})")
        else:
            groups[target_status].append(days)

    print("\nVrijeme do odluke:")

    for status, days in groups.items():
        print(f"\n{status}:")
        print("Broj prijedloga:", len(days) + missing[status])
        print("Pronađen datum odluke:", len(days))
        print("Nije pronađen datum odluke:", missing[status])

        if days:
            print(f"Prosjek: {mean(days):.2f} dana")
            print(f"Medijan: {median(days):.2f} dana")
            print(f"Najkraće vrijeme: {min(days)} dana")
            print(f"Najduže vrijeme: {max(days)} dana")


def analyze_authors(peps):
    authors = Counter()

    for pep in peps:
        for author in set(parse_authors(pep["Author"])):
            authors[author] += 1

    ranked = sorted(
        authors.items(),
        key=lambda item: (-item[1], item[0]),
    )

    total = sum(authors.values())

    print("\nAnaliza autora:")
    print("Broj različitih autora:", len(authors))
    print("Ukupan broj autorstava:", total)

    print("\n10 autora s najviše PEP prijedloga:")

    for author, count in ranked[:10]:
        print(f"{author}: {count}")

    print("\nKoncentracija autorstva:")

    for n in [1, 5, 10]:
        count = sum(count for author, count in ranked[:n])
        percentage = count / total * 100

        print(f"Top {n}: {count} ({percentage:.2f}%)")

    single_authors = sum(1 for count in authors.values() if count == 1)

    print("Autori sa samo jednim PEP-om:", single_authors)
    print(f"Njihov udio: {single_authors / len(authors) * 100:.2f}%")


def analyze_new_authors(peps):
    first_year = {}

    for pep in peps:
        year = datetime.strptime(pep["Created"], "%d-%b-%Y").year

        for author in parse_authors(pep["Author"]):
            if author not in first_year or year < first_year[author]:
                first_year[author] = year

    new_authors = Counter(first_year.values())

    print("\nNovi autori po godinama:")

    for year, count in sorted(new_authors.items()):
        print(f"{year}: {count}")

    print("Ukupan broj novih autora:", sum(new_authors.values()))


def analyze_governance(peps):
    periods = [
        ("Prije promjene", 2011, 2017),
        ("Nakon promjene", 2019, 2025),
    ]

    print("\nAnaliza promjene upravljanja:")

    for name, start, end in periods:
        selected = []
        authors = set()

        for pep in peps:
            year = datetime.strptime(pep["Created"], "%d-%b-%Y").year

            if start <= year <= end:
                selected.append(pep)
                authors.update(parse_authors(pep["Author"]))

        statuses = Counter(pep["Status"] for pep in selected)

        print(f"\n{name} ({start}-{end}):")
        print("Broj PEP prijedloga:", len(selected))
        print("Broj različitih autora:", len(authors))
        print(f"Prosječan broj PEP-ova godišnje: {len(selected) / 7:.2f}")

        for status, count in sorted(statuses.items()):
            percentage = count / len(selected) * 100
            print(f"{status}: {count} ({percentage:.2f}%)")
