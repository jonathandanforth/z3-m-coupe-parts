# Start here

New to this? You don't need to know anything about GitHub or 3D modeling, and you don't need an account. You're looking at a 1999 BMW M Coupe being rebuilt on a computer, one part at a time, so that anyone can see how it goes together and, in time, print the plastic pieces that break.

## 1. Play with the car

[![Yellow M Coupe computer model](guide/images/start-car.jpg)](https://claude.ai/artifact/SVAQA4KYfgMKqn2wbD2Y2a)

### [Open the 3D car](https://claude.ai/artifact/SVAQA4KYfgMKqn2wbD2Y2a)

It opens in your web browser, with nothing to install. Give it a moment to load.

- **Drag** to spin the car. **Pinch or scroll** to zoom.
- **Tap a door** to open it.
- **Inside** puts you in the driver's seat. **Under the hood** shows the engine.
- **Take apart** pulls the whole car into pieces. Tap any piece to see its name.

If a part says "Rough shape, not measured", that one is still an educated guess.

## 2. Look at single parts

Click a picture. It opens in a free 3D viewer on another website. Drag to spin, scroll or pinch to zoom. Large ones can take up to a minute.

| | | |
|:---:|:---:|:---:|
| [![Body](guide/images/start-body.jpg)](https://3dviewer.net/#model=https://raw.githubusercontent.com/jonathandanforth/z3-m-coupe-parts/dev/drafts/m-coupe-master/airflow/m-coupe-no-spoiler.stl)<br>**Body shape**, an early version | [![Intake manifold](guide/images/start-intake.jpg)](https://3dviewer.net/#model=https://raw.githubusercontent.com/jonathandanforth/z3-m-coupe-parts/dev/drafts/engine-bay/cad/stl/intake-manifold.stl)<br>**Intake manifold**, feeds air to the engine | [![Crankshaft](guide/images/start-crankshaft.jpg)](https://3dviewer.net/#model=https://raw.githubusercontent.com/jonathandanforth/z3-m-coupe-parts/dev/drafts/engine-bay/cad/stl/crankshaft.stl)<br>**Crankshaft**, from deep inside the engine |
| [![Console lid](guide/images/start-console-lid.jpg)](https://3dviewer.net/#model=https://raw.githubusercontent.com/jonathandanforth/z3-m-coupe-parts/main/console-lid/cad/console-lid-0.5.0.stl)<br>**Console lid**, printed and in use in the car | [![Scan of the engine bay](guide/images/start-scan-engine-bay.jpg)](https://3dviewer.net/#model=https://raw.githubusercontent.com/jonathandanforth/z3-m-coupe-parts/dev/drafts/scans/engine-bay.glb)<br>**The real engine bay**, scanned with a phone | [![Scan of the center console](guide/images/start-scan-console.jpg)](https://3dviewer.net/#model=https://raw.githubusercontent.com/jonathandanforth/z3-m-coupe-parts/dev/drafts/scans/center-console-and-stack.glb)<br>**The real center console**, scanned with a phone |

The gray ones are drawn on a computer. The colored ones are scans of the real car. They look ragged because a phone can't see into every corner, and they are what the drawings get checked against.

## 3. Find your way around this website

GitHub is a website for sharing project files. This project is a big set of folders, most of them named after one car part.

- **To read about a part,** click its folder on the [front page](https://github.com/jonathandanforth/z3-m-coupe-parts). The description appears under the list of files. Many folders hold only a description so far.
- **To look up a part number,** open the [part number list](catalog/part-numbers.md) and use your browser's Find in page. Type the number with or without spaces. The search box at the top of GitHub only looks inside files if you have an account.
- **To see a shape,** open a file ending in `.stl`. GitHub shows most of them in 3D, right on the page.
- **To save one file,** open it and click the download arrow above it, on the right.
- **Skip "Download ZIP"** under the green Code button. It takes everything at once, and you almost never want that.

Good places to wander:

- [What has been printed so far](README.md#printed-and-in-use)
- [Photos of the interior taken apart](catalog/photos-2026-12-31/README.md)
- [The parts list](catalog/), with what is done and what isn't
- [What is being worked on](README.md#drafts). These are drafts, so they may be wrong.

## 4. Want to print a part?

**Three designs have been made and used so far:** the [console lid](console-lid/), the [antenna hole plug](antenna-plug/) and the [speaker adapter](speaker-adapter/). Each page has the files and says what is known and what is still unproven. Read it before you print. Treat everything else as something to look at.

You need a 3D printer, or someone who has one. Many libraries, maker spaces and online print shops will print a file you bring them. Ask for the material the page names, often ASA, because ordinary PLA plastic goes soft in a hot car.

These are hobby designs, free for non-commercial use. Check the fit and strength yourself before relying on one.

## 5. Want to help?

You don't have to model anything. If you own a Z3 or M Coupe, a photo of a part next to a ruler helps a lot, and so does "I printed it and it fits".

[Open an issue](https://github.com/jonathandanforth/z3-m-coupe-parts/issues/new), type what you want to say, and drag your photo in. This is the one step that needs a free GitHub account. Issues are public, so keep license plates, faces and papers out of the picture.

If you do model or write code, go to [CONTRIBUTING.md](CONTRIBUTING.md).

## Words you'll run into

| Word | What it means |
|---|---|
| **Repository**, or repo | This whole project and its folders |
| **README** | The page that explains a folder |
| **STL** | A 3D shape. Good for looking and printing |
| **STEP** | A 3D shape that design programs can edit |
| **3MF** | A shape with its printer settings included |
| **GLB** | A 3D shape with color. The scans here use it |
| **Scan** | A 3D picture of a real thing, made by walking around it with a phone |
| **Draft** | Drawn, but not proven to fit. Don't count on it |
| **Branch** | A separate copy of the project where unfinished work sits. Here it's called `dev/drafts`, and the links on these pages take you there |
| **Issue** | A public message to the project: a question, a photo or a problem |
| **Pull request** | Someone's proposed change, waiting for the owner's yes |
| **ASA, PETG, PLA** | Kinds of printer plastic. ASA handles sun and heat best of the three |
| **OEM** | The original part, as the car maker sold it |
