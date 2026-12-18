#!/usr/bin/env python3
"""Build report.json, commit it with README.md and extract.txt, push, print the permalink.

Usage:
  python finish.py ASSIGNMENT_ID values.json
where values.json looks like {"D01": 12345, "D02": 67890, ... "D12": 11111}

It refuses to run unless there are exactly 12 whole-number values, and it
refuses to commit anything that looks like a sign-in link, token or email.
"""
import json, re, subprocess, sys, pathlib

REPO = pathlib.Path(__file__).resolve().parent
USER_REPO = "23f3001817/ga6_q2"


def run(*args):
    return subprocess.run(args, cwd=REPO, check=True, capture_output=True, text=True).stdout.strip()


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    assignment = sys.argv[1].strip()
    values = json.loads(pathlib.Path(sys.argv[2]).read_text(encoding="utf-8"))
    if not assignment or re.search(r"[@/?&=]", assignment):
        sys.exit("assignment id looks wrong (must be the plain ID shown on the chart)")
    if len(values) != 12 or not all(re.fullmatch(r"D(0[1-9]|1[0-2])", k) for k in values):
        sys.exit("need exactly the 12 keys D01..D12")
    if not all(isinstance(v, int) and not isinstance(v, bool) for v in values.values()):
        sys.exit("all values must be whole-dollar integers")
    report = {"assignment": assignment, "values": dict(sorted(values.items()))}
    text = json.dumps(report, indent=2)
    (REPO / "report.json").write_text(text + "\n", encoding="utf-8")

    # safety: never publish links, tokens or emails
    for name in ("report.json", "README.md", "extract.txt"):
        body = (REPO / name).read_text(encoding="utf-8")
        if re.search(r"quizSign|questionData|[\w.+-]+@[\w-]+\.[\w.]+|ghp_|github_pat_", body, re.I):
            sys.exit(f"refusing to publish: {name} contains something that looks like a secret or email")

    run("git", "add", "report.json", "README.md", "extract.txt")
    run("git", "commit", "-m", f"Add report for {assignment}")
    run("git", "push", "origin", "main")
    sha = run("git", "rev-parse", "HEAD")
    print(f"https://github.com/{USER_REPO}/blob/{sha}/report.json")


if __name__ == "__main__":
    main()
