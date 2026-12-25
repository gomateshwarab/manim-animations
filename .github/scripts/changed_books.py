"""Which Euclid books need a Lean build? Usage: changed_books.py BEFORE AFTER   (no BEFORE: every book)

Each Euclid_BookN/Euclid_Lean folder is a complete project of its own (Book IV carries its own copy of the Book III
files it uses), so a change in one folder cannot break another. Only .lean files, lake-manifest.json and
lean-toolchain count: READMEs, INDEX.csv and notebooks need no build. Every book is built if the workflow or this script
changes, on a manual run, or if the two commits cannot be compared.
"""
import json, os, re, subprocess, sys

BOOKS = {
    1: {"dir": "Euclid_Book1/Euclid_Lean", "lib": "Book"},
    2: {"dir": "Euclid_Book2/Euclid_Lean", "lib": "Book2"},
    3: {"dir": "Euclid_Book3/Euclid_Lean", "lib": "Book3"},
    4: {"dir": "Euclid_Book4/Euclid_Lean", "lib": "Book4", "proved": "Book3 Book4"},
}
PLAIN = {                                       # no Mathlib: the `build-plain` job
    5: {"dir": "Euclid_Book5/Euclid_Lean", "lib": "Book5"},
    6: {"dir": "Euclid_Book6/Euclid_Lean", "lib": "Book6"},
}
SHARED = (".github/workflows/euclid-lean.yml", ".github/scripts/changed_books.py")


def changed(before, after):
    """Book numbers to build, or None for all of them."""
    if not before or set(before) == {"0"}:
        return None
    r = subprocess.run(["git", "diff", "--name-only", "--no-renames", "-z", before, after], capture_output=True, text=True)
    if r.returncode:
        print("cannot compare the commits, building every book:", r.stderr.strip(), file=sys.stderr)
        return None
    files = r.stdout.split("\0")
    if any(f in SHARED for f in files):
        return None
    hit = (re.fullmatch(r"Euclid_Book(\d+)/Euclid_Lean/(?:.*\.lean|lake-manifest\.json|lean-toolchain)", f) for f in files)
    return {int(m[1]) for m in hit if m}


got = changed(*(sys.argv[1:3] if len(sys.argv) > 2 else ("", "")))
books = [b for n, b in BOOKS.items() if got is None or n in got]
plain = [b for n, b in PLAIN.items() if got is None or n in got]
if got and (unknown := got - set(BOOKS) - set(PLAIN)):
    sys.exit(f"Book {sorted(unknown)} has Lean files but no build job: add it to changed_books.py")
out = f"books={json.dumps(books)}\nplain={json.dumps(plain)}\n"
print(out, end="")
if os.environ.get("GITHUB_OUTPUT"):
    open(os.environ["GITHUB_OUTPUT"], "a").write(out)
