import re
import subprocess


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
