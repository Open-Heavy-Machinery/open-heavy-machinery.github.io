# open-heavy-machinery.github.io

The website of [Open Heavy Machinery](https://open-heavy-machinery.github.io): open tools to practise and develop embedded control for machines you cannot keep at home, starting with heavy machinery.

Plain HTML and CSS, served by GitHub Pages from `main`. There is no build step and no framework, and no external requests: no web fonts, no scripts from a CDN.

## Pages

| Path | Page |
|---|---|
| `index.html` | The organisation: mission, how it started, the projects, how they fit, verified results, roadmap overview, principles, how to get involved |
| `open-tick/index.html` | open-tick, the core: what runs today, the flywheel example, transports and the fidelity contract, the extraction from open-crank, the Tang Nano 20K bridge on the pins, roadmap |
| `open-crank/index.html` | open-crank, the heavy-duty diesel: J1939 frames, the hoist step chart, how it works, quick start, the board, Level 2, roadmap |
| `open-crane/index.html` | open-crane, the crane in MuJoCo, the first machine in a 3D engine: its images, what runs, how it meets open-crank and open-tick, the board run, quick start, roadmap. `open-crane/img/` holds three images from open-crane's README and two rendered by `tools/crane/render.py` from open-crane v0.3.0 |
| `assets/site.css` | Shared styles. The palette and type are defined once in `:root` |
| `assets/logo/` | The logo as SVG, PNG and JPG (mark, light mark, icon, wordmarks), its inline HTML ready to paste, and the palette, on a page of its own (`assets/logo/index.html`) |

Every page links to open-rig's viewer, served by GitHub Pages at [`/open-rig/`](https://open-heavy-machinery.github.io/open-rig/) from its own repository, and to the wiki, in its top bar and its footer. The wiki is a repository of its own, [`open-wiki`](https://github.com/Open-Heavy-Machinery/open-wiki), served by GitHub Pages at [`/open-wiki/`](https://open-heavy-machinery.github.io/open-wiki/); its links are absolute, because it is not in this repository.

Each page has its own social card (`og-card.png`, `open-tick/og-card.png`, `open-crank/og-card.png`, `open-crane/og-card.png`).

## Preview

Open `index.html` in a browser. Every link between pages is relative, so the site works from the file system as well as from GitHub Pages.

## Social cards

`tools/og/render.sh` renders the four cards from the HTML templates in `tools/og/`, with headless Chrome. The data in each card is real: open-crank's Level 2 run of `hoist_step` on the board (`docs/measurements/2026-11-28-hil/`), its trace for open-crank and its hard-run budget for open-tick, and open-crane's board run of v0.3 (each template says which file, commit and md5, or which tag). Re-render them when a version on the site changes.

## Logo files

The SVGs in `assets/logo/` are the source. `tools/logo/render.sh` renders the PNG and JPG versions from them, with headless Chrome (transparent background) and Pillow.

## Keeping it true

Every number on the site comes from a project's code or CI: the hoist chart from `open-crank-run scenarios/hoist_step.csv`, the flywheel chart from `otk-flywheel examples/flywheel/step.csv`, the trace comparison from open-crank#1's CI. When a project changes, regenerate the number or remove it.

Every link that stays inside the organisation is checked in CI, on every pull request, on every push and daily: the file or directory, the tag, the page and the anchor (`.github/workflows/links.yml`, with the organisation's [`tools/check_links.py`](https://github.com/Open-Heavy-Machinery/.github/blob/main/tools/check_links.py)). To run it here: `python3 <a clone of .github>/tools/check_links.py --self open-heavy-machinery.github.io=. $(git ls-files '*.html' '*.md')`.

The mission, the project list, their statuses and their roadmaps must agree with each project's README and ROADMAP and with the organisation profile ([`.github`](https://github.com/Open-Heavy-Machinery/.github)). Change them together. Anything that does not exist yet is marked *planned*.

## Contributing

The checks before a pull request (this repository has no CI) and the rules of the site: [CONTRIBUTING.md](CONTRIBUTING.md).

## License

Apache-2.0.
