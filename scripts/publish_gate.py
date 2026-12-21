#!/usr/bin/env python3
"""
publish_gate.py: may this change be merged to main with nobody watching?

The weekly verification (.claude/weekly-verify.md) corrects the drift pull
request and then asks this script. The answer is worked out here, in code, so
it does not rest on a model's judgement of its own work. Merging to main
publishes the guide.

  python3 scripts/publish_gate.py --base origin/main

Prints PUBLISH or HOLD, then one line per reason. Exit 0 on PUBLISH, 1 on HOLD.
It compares the working tree with the commit where this branch left BASE.

PUBLISH needs all of these:

  1. .claude/automation.json, as it is on BASE, says "mode": "on". It is read
     from BASE so a pull request cannot switch itself on. Missing file or any
     other value means shadow: Rodney merges.
  2. Only these paths changed: index.html, licensing.html, changes.html,
     sitemap.xml, a365-data.js, PLAN.md and .learn-cache/.
  3. No field note (<aside class="operator-note">) changed, appeared or went.
  4. No section id was added or removed in index.html.
  5. guard_tiers.py --auto passes: no tier moved up, no capability row was
     added or removed. A move down passes.
  6. check_pages.py passes.
  7. At most MAX_LINES lines of index.html changed. A bigger week is read by
     a person.

No dependencies.
"""
import json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ALLOWED = ("index.html", "licensing.html", "changes.html", "sitemap.xml", "a365-data.js", "PLAN.md")
ALLOWED_DIRS = (".learn-cache/",)
MAX_LINES = 120
NOTE = re.compile(r'<aside class="operator-note">.*?</aside>', re.S)
SECTION_ID = re.compile(r'<(?:section|h[1-6])\b[^>]*\bid="(s[0-9][^"]*)"')


def git(*args, check=True) -> str:
    return subprocess.run(["git", *args], cwd=ROOT, check=check, capture_output=True, text=True).stdout


def show(rev: str, path: str) -> str:
    r = subprocess.run(["git", "show", f"{rev}:{path}"], cwd=ROOT, capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else ""


def read(path: str) -> str:
    full = os.path.join(ROOT, path)
    if not os.path.exists(full):
        return ""
    with open(full, encoding="utf-8") as f:
        return f.read()


def mode_on_base(base: str) -> str:
    try:
        return str(json.loads(show(base, ".claude/automation.json")).get("mode", "shadow"))
    except (ValueError, AttributeError):
        return "shadow"


def main() -> int:
    args = sys.argv[1:]
    if "--base" not in args:
        print(__doc__)
        return 2
    base = args[args.index("--base") + 1]
    fork = git("merge-base", base, "HEAD").strip()
    reasons = []

    mode = mode_on_base(base)
    if mode != "on":
        reasons.append(f'automation mode on {base} is "{mode}", not "on": Rodney merges')

    changed = sorted(set(git("diff", "--name-only", fork).split()) |
                     set(git("ls-files", "--others", "--exclude-standard").split()))
    outside = [p for p in changed if p not in ALLOWED and not p.startswith(ALLOWED_DIRS)]
    if outside:
        reasons.append("files outside the publish lane changed: " + ", ".join(outside))

    before, now = show(fork, "index.html"), read("index.html")
    if NOTE.findall(before) != NOTE.findall(now):
        reasons.append("a field note changed; field notes are Rodney's")
    ids_before, ids_now = set(SECTION_ID.findall(before)), set(SECTION_ID.findall(now))
    if ids_before != ids_now:
        moved = sorted(ids_before ^ ids_now)
        reasons.append("section ids added or removed in index.html: " + ", ".join(moved))

    here = os.path.dirname(os.path.abspath(__file__))
    tiers = subprocess.run([sys.executable, os.path.join(here, "guard_tiers.py"), "--auto", "--base", fork],
                           cwd=ROOT, capture_output=True, text=True)
    if tiers.returncode != 0:
        reasons += [l for l in tiers.stdout.splitlines() if "HOLD" in l] or ["guard_tiers.py --auto failed"]

    pages = subprocess.run([sys.executable, os.path.join(here, "check_pages.py")],
                           cwd=ROOT, capture_output=True, text=True)
    if pages.returncode != 0:
        bad = [l for l in pages.stdout.splitlines() if l and not l.startswith("ok")][:5]
        reasons.append("check_pages.py fails: " + "; ".join(bad or ["see its output"]))

    lines = 0
    for row in git("diff", "--numstat", fork, "--", "index.html").splitlines():
        add, rem, _ = row.split("\t")
        lines += (int(add) if add.isdigit() else 0) + (int(rem) if rem.isdigit() else 0)
    if lines > MAX_LINES:
        reasons.append(f"{lines} lines of index.html changed, over the limit of {MAX_LINES}")

    if reasons:
        print("HOLD")
        for r in reasons:
            print(f"- {r}")
        return 1
    print("PUBLISH")
    print(f"- {len(changed)} files changed, {lines} lines of index.html, mode on, tiers and pages pass")
    return 0


if __name__ == "__main__":
    sys.exit(main())
