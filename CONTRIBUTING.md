# Contributing

Anyone can help, with or without Claude. If you use Claude Code, it reads [CLAUDE.md](CLAUDE.md) on its own. You can start with something as short as:

> Pick up the glove box catch from the parts catalog. Follow CLAUDE.md, show me your plan first, then open a pull request.

Photos with a ruler, caliper sizes and "I printed it and it fits" reports are as valuable as models. Open an issue or a pull request with them.

## Where help is most useful

Parts with evidence that they break come first:

| Part | What happens | Where it stands |
|---|---|---|
| [Window switch trim](shifter-surround/) | switches push through the console | the glue-in brace was rejected because the console had to come out. A repair that goes in with the console in place is being planned, [one-piece trim](https://github.com/jonathandanforth/z3-m-coupe-parts/tree/dev/drafts/shifter-trim) in progress |
| [Inner door handle](door-handle-inner/) | the pull handle's mount breaks. [Several](https://zroadster.org/threads/48891/) [owners](https://zroadster.org/threads/60829/) report it | [bracket draft](https://github.com/jonathandanforth/z3-m-coupe-parts/tree/dev/drafts/door-handle-bracket) needs real sizes |
| [Luggage cover end cover](roller-blind-end-cover/) and [support](roller-blind-support/) | cracks, and the screw disc breaks off | both are ready for a first test fit |
| [Heater control lever](heater-control-lever/) | the plastic pin snaps off | 0.2.1 with a steel pin is ready for a first test fit, and needs its bore, thickness and cable end measured |

After those, any "Good" part in the [catalog](catalog/). Most have a draft model but no measurements, so a few caliper sizes with photos help more than a new drawing.

## Get only what you need

The repository is about 2 GB. This gets the text and one part:

```
git clone --filter=blob:none --no-checkout https://github.com/jonathandanforth/z3-m-coupe-parts
cd z3-m-coupe-parts
git sparse-checkout set --no-cone '/*.md' '/guide/' '/tools/' '/.github/' '/catalog/' '/glove-box-catch/'
git checkout main
```

Swap in your part's folder. Without write access, fork first and clone your fork.

## Branches

| Branch | Holds | Send here |
|---|---|---|
| `main` | the catalog, guides, and parts with a printed or measured version | those, and new measurements |
| `dev/drafts` | designs that are not measured yet, the whole car model, scans | first drafts, and changes to them |

Start your branch from the branch you are sending to. Name it after the part, such as `glove-box-catch-0.1.0`.

## What a part folder holds

```
part-name/
  README.md       status, BMW numbers, sizes with their source, how to fit and print it
  CHANGELOG.md    what changed in each version, and what was printed
  source/         editable files
  cad/            STEP and STL
  print/          3MF, only when the owner asks for one
  reference/      your own photos and scans
  images/         renders
```

- **Status line:** near the top of the README. Say whether it is drawn, printed, fitted or in use, which version, and what is still a guess.
- **Sizes:** each one labeled `measured`, `scanned`, `catalog` or `estimated`.
- **Part numbers:** people find a part by its BMW number, so it has to be findable for good.
  - The page's "BMW part numbers" table gives each number twice: `51498400143` and `51 49 8 400 143`. No number? Keep the section and say so.
  - Every file in `cad/` and `print/` has the number in its name, after the part and before the version: `door-covering-left-51418407767.step`, `cargo-cover-end-covers-51478400135-51478400136-5.4.0-asa.3mf`. A left and a right part each get their own. If only the color differs, use the black one. If it isn't certain which number applies, name the candidates and say so on the page.
  - `python3 tools/part_numbers.py --write` fills in the spaced numbers and rebuilds [catalog/part-numbers.md](catalog/part-numbers.md).
- **Versions:** see [Revisions](README.md#revisions). Every changed print file gets a new number.

**Update the READMEs in the same pull request.** When a part is added, changed, printed or tried in a car, change its own README, its status in `catalog/README.md` and `catalog/parts.csv`, and its row in the main [README](README.md). Nobody should have to ask for that.

If a new part is printed and used, or a file shown in [START-HERE.md](START-HERE.md) moves, update that page too. It is written for people who have never used GitHub, so keep it in plain words.

## What must stay out

This repository is public, and its history is permanent.

- **Private details:** names, email addresses, faces, license plates, VINs, receipts, home or garage surroundings, photo location data, file paths from your computer, links to private pages
- **Other people's work:** photos from listings, forums, shops or BMW manuals, and models whose license doesn't allow it. Link to them instead. Overlays drawn on such photos count too.
- **Trademarks:** BMW roundels, M badges, model lettering, copied label text, and DOT, SAE or E approval marks. Leave the badge blank.
- **Big files:** 100 MB is GitHub's limit, so stay under 90. Leave out STEP files over about 16 MB unless they are the point of the change. Don't commit the same large file again and again.

## Before you open the pull request

```
pip install -r tools/requirements.txt
python3 tools/check_print.py your-part/cad/part.stl
python3 tools/part_numbers.py --write        # after adding or changing a BMW number
python3 tools/check_contribution.py          # add origin/dev/drafts if that is your target
```

The last one looks for private details, oversized files, a forgotten README and missing part numbers. It can't judge pictures, so look at each one yourself.

## The pull request

- One part per pull request, with small commits that say what changed and why.
- Fill in the template. Include a render, and an overlay if you own the photo.
- Say plainly what was not checked.
- The repository owner reviews and merges. Claude instances don't merge their own pull requests unless the owner says so.
- Answer review comments with a new commit, not a force push.

By contributing you agree that your work is shared under the repository's license, [CC BY-NC 4.0](LICENSE). If a file has to keep another license, put a license note beside it, as the [antenna plug](antenna-plug/print/LICENSE.md) does.
