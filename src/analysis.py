from collections import Counter


def analyze_statuses(peps):
    statuses = Counter()

    for pep in peps:
        statuses[pep["Status"]] += 1

    total = len(peps)

    print("\nAnaliza statusa:")

    for status, count in statuses.most_common():
        percentage = count / total * 100
        print(f"{status}: {count} ({percentage:.2f}%)")
