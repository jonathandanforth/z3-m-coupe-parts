#!/usr/bin/env python3
"""Keep every BMW part number findable, with and without spaces.

  part_numbers.py            checks, and says what is missing. Exit code 1 if anything is
  part_numbers.py --write    fills in the spaced numbers and rebuilds catalog/part-numbers.md

BMW prints 51498400143 as 51 49 8 400 143, and people search for both. So:
  1. a part page gives each number in its "BMW part numbers" section both ways
  2. catalog/parts.csv has both, in bmw_number and bmw_number_spaced
  3. catalog/part-numbers.md lists every number in the catalog both ways
  4. files in cad/ and print/ carry the number they belong to in their name

Needs only Python. Works in a sparse clone that holds catalog/ and your part.
"""
import csv, glob, io, os, re, sys

NUM = re.compile(r"(?<![\d.])\d{11}(?!\d)")
MODELS = (".3mf", ".stl", ".step", ".stp", ".obj", ".glb")
# Parts whose folder is on a branch of its own
ELSEWHERE = {"oem-airbox": "https://github.com/jonathandanforth/z3-m-coupe-parts/tree/dev/oem-airbox/oem-airbox"}
CSV, INDEX = "catalog/parts.csv", "catalog/part-numbers.md"


def spaced(n):
    return f"{n[:2]} {n[2:4]} {n[4]} {n[5:8]} {n[8:]}"


def read(path):
    with open(path, encoding="utf-8", newline="") as f:
        return f.read()


def section(text):
    """The "BMW part numbers" part of a page, or None."""
    m = re.search(r"^## BMW part numbers?[ \t]*\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    return m and m.group(1)


def table_numbers(text):
    """Numbers in the first column of that section: the ones the page is about."""
    return re.findall(r"^\| *(\d{11}) *\|", section(text) or "", re.M)


def fix_page(text):
    """Add the spaced column to the number table, and fill its gaps."""
    old = section(text)
    if not old:
        return text
    new = re.sub(r"^\| Number \| Version \|\n\|---\|---\|$", "| Number | With spaces | Version |\n|---|---|---|", old, flags=re.M)
    if "| Number | With spaces |" in new:
        new = re.sub(r"^\| *(\d{11}) *\| *(?:\d\d \d\d \d \d{3} \d{3} *\| *)?(.*)$",
                     lambda m: f"| {m[1]} | {spaced(m[1])} | {m[2]}", new, flags=re.M)
    return text.replace(old, new, 1)


def fix_csv(text):
    rows = list(csv.DictReader(io.StringIO(text)))
    names = [c for c in rows[0] if c != "bmw_number_spaced"]
    names.insert(names.index("bmw_number") + 1, "bmw_number_spaced")
    for r in rows:
        r["bmw_number_spaced"] = spaced(r["bmw_number"]) if NUM.fullmatch(r["bmw_number"]) else ""
    out = io.StringIO()
    w = csv.DictWriter(out, names, lineterminator="\r\n" if "\r\n" in text else "\n")
    w.writeheader()
    w.writerows(rows)
    return out.getvalue()


def make_index():
    found = {}

    def add(n, what, where):
        whats, wheres = found.setdefault(n, ([], []))
        if what and not whats:
            whats.append(what.strip().replace("|", "/"))
        if where not in wheres:
            wheres.append(where)

    for r in csv.DictReader(io.StringIO(read(CSV))):
        page = f"[{r['folder']}]({ELSEWHERE.get(r['folder'], '../' + r['folder'] + '/')})"
        if r["bmw_number"]:
            add(r["bmw_number"], r["part"] + (f", {r['version']}" if r["version"] else ""), page)
        for n in NUM.findall(r["alternative_to"]):
            add(n, f"Replaced by: {r['part']}", page)
    for r in csv.DictReader(io.StringIO(read("catalog/photographed-interior.csv"))):
        for n in NUM.findall(" ".join(v or "" for v in r.values())):
            add(n, r["part"] if n in r["bmw_number"] else f"Named with: {r['part']}", f"[interior list](photographed-interior.md), {r['id']}")
    for page, name in (("not-for-printing.md", "not for printing"), ("photographed-parts.md", "photographed parts"),
                       ("photographed-interior.md", "interior list"), ("reference-car.md", "reference car")):
        for line in read("catalog/" + page).splitlines():
            for n in NUM.findall(line):
                link = f"[{name}]({page})"
                if n in found and any(w.startswith(link) for w in found[n][1]):
                    continue
                cell = line.split("|")[1] if line.startswith("|") else ""
                add(n, re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", cell), link)
    rows = "\n".join(f"| {spaced(n)} | {n} | {(found[n][0] or [''])[0]} | {', '.join(found[n][1])} |" for n in sorted(found))
    return f"""# BMW part numbers

All {len(found)} BMW part numbers in this catalog, each written both ways. Use your browser's **Find in page** (Ctrl+F, or Cmd+F on a Mac) and type the number with or without spaces. The last seven digits are often all that is molded into a part, so `8 400 143` works too.

A number listed here doesn't mean that a printable part exists. Follow the link to see. The number molded into a part can differ from the one BMW sells it under.

This page is made by `tools/part_numbers.py --write`. Don't edit it by hand.

| With spaces | Without | Part | Where |
|---|---|---|---|
{rows}
"""


def check(files=None):
    """Problems as (where, what). files limits the check of pages and names to those paths."""
    bad = []
    parts = {r["folder"] for r in csv.DictReader(io.StringIO(read(CSV)))} if os.path.exists(CSV) else set()
    pages = sorted(glob.glob("*/README.md")) if files is None else sorted({f.split("/")[0] + "/README.md" for f in files if "/" in f})
    for page in pages:
        if not os.path.isfile(page):
            continue
        folder, text = page.split("/")[0], read(page)
        part = section(text)
        if part is None:
            if folder in parts:
                bad.append((page, 'has no "BMW part numbers" section. If there is no number, say so there'))
            continue
        gaps = [n for n in dict.fromkeys(NUM.findall(re.sub(r"\(http[^)]*\)", "", part))) if spaced(n) not in part]
        if gaps:
            bad.append((page, f"{gaps[0]} is not also written {spaced(gaps[0])}" + (f", and {len(gaps) - 1} more" if gaps[1:] else "")))
        numbers = table_numbers(text)
        for f in sorted(glob.glob(f"{folder}/cad/**", recursive=True) + glob.glob(f"{folder}/print/**", recursive=True)):
            if numbers and f.lower().endswith(MODELS) and (files is None or f in files) and not any(n in os.path.basename(f) for n in numbers):
                bad.append((f, f"its name has no BMW number. Put it after the part's name and before the version, as in part-name-{numbers[0]}-0.1.0. A left and a right part each get their own"))
    if os.path.exists(CSV):
        if fix_csv(read(CSV)) != read(CSV):
            bad.append((CSV, "bmw_number_spaced is missing or wrong"))
        if not os.path.exists(INDEX) or make_index() != read(INDEX):
            bad.append((INDEX, "is out of date"))
    return bad


def write():
    def save(path, text):
        if not os.path.exists(path) or read(path) != text:
            with open(path, "w", encoding="utf-8", newline="") as f:
                f.write(text)
            print("updated", path)
    for page in sorted(glob.glob("*/README.md")):
        save(page, fix_page(read(page)))
    save(CSV, fix_csv(read(CSV)))
    save(INDEX, make_index())


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["--write"]):
        sys.exit(__doc__)
    os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    if sys.argv[1:]:
        write()
    problems = check()
    for where, what in problems:
        print(f"FAIL  {where}: {what}")
    print(f"{len(problems)} to fix." + (" Run tools/part_numbers.py --write first." if problems and not sys.argv[1:] else ""))
    sys.exit(bool(problems))
