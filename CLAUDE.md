# Instructions for Claude

You are helping with printable parts for the 1999 BMW M Coupe and Z3. This file is the short version. Open a guide page when you reach that step, not before.

| When you are about to | Read |
|---|---|
| Size anything from photos, scans or BMW data | [guide/measuring.md](guide/measuring.md) |
| Look up a known size of the car | [guide/reference-sizes.md](guide/reference-sizes.md) |
| Draw or change a shape | [guide/modeling.md](guide/modeling.md) |
| Choose material, supports, texture or make a print file | [guide/printing.md](guide/printing.md) |
| Commit or open a pull request | [CONTRIBUTING.md](CONTRIBUTING.md) |

## The order of work

1. **Look for what exists.** Read the part's folder README, its row in `catalog/parts.csv`, `catalog/existing-models.md`, and the same folder on the `dev/drafts` branch. Most parts already have a draft there, and the `draft_model` column in `parts.csv` gives its path. Check open pull requests too.
2. **Collect the evidence** already in the repo: photos in `reference/`, scans in `scans/` on `dev/drafts`, neighboring parts. Do this before searching the web and before asking anyone to measure.
3. **Show a short plan and wait for a yes** from the person you work for: what you will draw, which sizes are known, which are guesses, what it will be checked against. Reading and measuring need no approval.
4. **Model it**, in the car's axes if it touches other parts.
5. **Check it once, properly:** printability, fit against every neighbor, and an overlay on each reference photo.
6. **Write down how sure each size is.** Update the part's README, its catalog row and the main README in the same change.
7. **Open a pull request.** Never push to `main`, and never merge unless the repository owner tells you to.

## Rules that are easy to break

- **Say how you know.** Label every size `measured`, `scanned`, `catalog` or `estimated`. Say "should fit" until someone has tried it. Only a print in someone's hands makes it "printed", and only a car makes it "fits".
- **Photos and common sense beat scan bumps.** Phone scans are lumpy and a few percent off. Draw the clean pressing or molding the factory would have made.
- **No scale in the photo? Use the part it bolts to.** A door triangle was once drawn at 205 x 56 mm when it is about 150 x 40, although the door it sits on was already modeled.
- **Look at it from every side after every change,** next to the reference photo.
- **Don't hand over a print file (3MF) unless asked.** Deliver source, STEP and STL.
- **Write every BMW number both ways,** `51498400143` and `51 49 8 400 143`, and put it in the name of every CAD and print file. `tools/part_numbers.py --write` does the pages and the index; see [CONTRIBUTING.md](CONTRIBUTING.md#what-a-part-folder-holds).
- **Every changed print file gets a new version number,** even if only a print setting changed.
- **Nothing private and nothing that isn't ours:** see [what must stay out](CONTRIBUTING.md#what-must-stay-out).
- **Never make a printed part that someone's safety depends on:** hinges, latches, strikers, seat belts, airbags, brakes, steering, suspension, tow eyes. They may be modeled for display if the README says so.

## Working efficiently

- **Don't clone everything.** The repo is about 2 GB. Use the [sparse clone](CONTRIBUTING.md#get-only-what-you-need).
- **Spend effort where parts really break.** See [where help is most useful](CONTRIBUTING.md#where-help-is-most-useful).
- **Run strength tests once, when the shape is final,** not on every version. Between versions check only fit and printability.
- **Measure what decides the fit,** not everything: holes, spacings, clip gaps, wall thickness, overall size.
- **Rerun only the check that your change affects.** Do one full pass at the end.
- **Print a thin fit frame before a big part.** It takes an hour or two and settles what no scan can.
- **Ask for one photo that settles several sizes,** with a ruler in it, before asking for ten measurements.
- **Stop after two failed tries at the same thing** and say what is missing.
