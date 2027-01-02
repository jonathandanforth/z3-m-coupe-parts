#!/usr/bin/env python3
"""Check your changes for private details, oversized files, a forgotten README and missing part numbers, before a pull request.

  check_contribution.py                 compares with origin/main
  check_contribution.py origin/dev/drafts

Looks at everything committed on your branch plus uncommitted and new files.
It can't judge pictures or shapes: look at every picture yourself for plates,
VINs, faces, papers and logos. Exit code 1 if anything fails.
"""
import os, re, subprocess, sys, zipfile

import part_numbers

PARTS = ("source", "cad", "print")
NOT_PARTS = {"catalog", "guide", "tools", "scans", ".github"}
BIG, HUGE = 16e6, 90e6
PRIVATE = [
    (r"(?:/home/|/Users/|/root/|/mnt/|/tmp/)[\w.-]+", "a path on somebody's computer"),
    (r"[A-Za-z]:\\+(?:Users|Documents)\\+[\w.-]+", "a path on somebody's computer"),
    (r"(?<![\w.+-])[\w.+-]{1,64}@(?!users\.noreply\.github\.com|example\.|anthropic\.com)(?:[\w-]{1,63}\.){1,4}"
     r"(?:com|org|net|edu|gov|io|me|info|co|us|uk|ca|de|fr|nl|it|es|eu|au)\b(?![\w(.\[])", "an email address"),
    # The 3D car page is public and linked on purpose.
    (r"claude\.ai/(?!artifact/SVAQA4KYfgMKqn2wbD2Y2a\b)(?:code/|chat/|project/|artifact/)[\w/-]+", "a private Claude link"),
    (r"\bWBS[A-HJ-NPR-Z0-9]{14}\b", "a VIN"),
]
TEXT = (".md", ".txt", ".csv", ".json", ".py", ".scad", ".xml", ".svg", ".step", ".stp", ".dxf",
        ".gltf", ".yml", ".yaml", ".html", ".model", ".config", ".rels")
SKIP = {"tools/check_contribution.py"}


HINT = re.compile(rb"@|claude\.ai|WBS|/home/|/Users/|/root/|/mnt/|/tmp/|:\\")   # skips clean files quickly


def git(*a):
    return subprocess.run(["git", *a], capture_output=True, text=True, check=True).stdout


def scan_text(where, data, add):
    # Only lines with a hint are searched: CAD files run to millions of lines.
    text = "\n".join(l.decode("utf-8", "replace") for l in data.splitlines() if HINT.search(l)) if HINT.search(data) else ""
    for pattern, what in PRIVATE:
        m = re.search(pattern, text) if text else None
        if m:
            add("FAIL", where, f"contains {what}: {m.group(0)[:60]}")


def main():
    if len(sys.argv) > 1 and sys.argv[1].startswith("-"):
        sys.exit(__doc__)
    base = sys.argv[1] if len(sys.argv) > 1 else "origin/main"
    os.chdir(git("rev-parse", "--show-toplevel").strip())
    start = git("merge-base", base, "HEAD").strip()
    changed = [f for f in git("diff", "--name-only", "-z", start).split("\0") if f]
    changed += [f for f in git("ls-files", "--others", "--exclude-standard", "-z").split("\0") if f]
    there = sorted({f for f in changed if os.path.isfile(f)})
    out = []
    add = lambda level, where, what: out.append((level, where, what))

    for f in there:
        size, low = os.path.getsize(f), f.lower()
        if size > HUGE:
            add("FAIL", f, f"{size / 1e6:.0f} MB. GitHub refuses 100 MB; stay under 90")
        elif size > BIG:
            add("WARN", f, f"{size / 1e6:.0f} MB. Is it needed? Every version stays in the history for good")
        if f in SKIP:
            continue
        if low.endswith(TEXT):
            scan_text(f, open(f, "rb").read(), add)
        elif low.endswith((".3mf", ".zip")):
            try:
                with zipfile.ZipFile(f) as z:
                    for i in z.infolist():
                        if i.filename.lower().endswith(TEXT):
                            scan_text(f"{f} > {i.filename}", z.read(i), add)
            except zipfile.BadZipFile:
                add("FAIL", f, "does not open as a zip")
        elif low.endswith((".jpg", ".jpeg", ".png", ".webp", ".heic", ".tif", ".tiff")):
            try:
                from PIL import Image
                exif = Image.open(f).getexif()
            except ImportError:
                add("WARN", f, "not checked for metadata: Pillow is not installed")
            except Exception as e:
                add("FAIL", f, f"picture can't be read ({type(e).__name__})")
            else:
                if exif.get_ifd(0x8825):
                    add("FAIL", f, "holds a GPS position. Strip the metadata")
                elif set(exif) - {0x0112}:
                    add("FAIL", f, "holds camera metadata. Strip it")
        if low.endswith(".3mf"):
            add("WARN", f, "print files are added only when the owner asks for one")

    parts = {f.split("/")[0] for f in changed if f.count("/") >= 2
             and f.split("/")[1] in PARTS and f.split("/")[0] not in NOT_PARTS}
    for p in sorted(parts):
        if f"{p}/README.md" not in changed:
            add("FAIL", p, f"its files changed but {p}/README.md did not. Update its status")
        elif os.path.isfile(f"{p}/README.md") and "tatus" not in open(f"{p}/README.md", encoding="utf-8").read():
            add("FAIL", p, "its README has no status line")
    if parts and "README.md" not in changed:
        add("FAIL", "README.md", "a part changed, so its row in the main README must change in the same pull request")
    if len(parts) > 1:
        add("WARN", ", ".join(sorted(parts)), "several parts in one pull request. One part each is easier to review")

    for where, what in part_numbers.check(there):
        add("FAIL", where, what + ". See tools/part_numbers.py")

    for level, where, what in sorted(out):
        print(f"{level}  {where}: {what}")
    bad = sum(o[0] == "FAIL" for o in out)
    print(f"{len(there)} files checked, {bad} to fix, {len(out) - bad} to look at.")
    sys.exit(bool(bad))


if __name__ == "__main__":
    main()
