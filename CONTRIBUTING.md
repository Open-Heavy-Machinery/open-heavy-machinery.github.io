# Contributing to the website

Pull requests are welcome, from people and from AI agents. A number that is out of date, a broken link or a claim stronger than the code is a bug; an issue that names the page and the line is just as useful. The organisation's issue templates ask for what helps.

## Set up

Nothing to install or build: plain HTML and CSS, served by GitHub Pages from `main`. Open `index.html` in a browser; every link between pages is relative, so the site works from the file system. To re-render the social cards or the logo files you need Google Chrome or Chromium (and Pillow for the logo's JPG).

## Checks before a pull request

**This repository has no CI**, so these are run by hand, and the pull request says which were run and what they gave.

| # | What | How |
|---|---|---|
| 1 | Every link you added or changed answers | fetch each one, for example `curl -s -o /dev/null -w '%{http_code}' -L <url>`; for an anchor into another site, check the heading exists there |
| 2 | Every page you changed is well formed | open it in a browser, on a desktop width and a phone width; check that its tags balance |
| 3 | Every figure you added or changed comes from its source | the project's code, CI run, measurement or release, named in the pull request ("Keeping it true" in the [README](README.md#keeping-it-true)) |
| 4 | The social cards agree with the versions on the site | if a version changed, `tools/og/render.sh`, and look at the cards it wrote |
| 5 | The site agrees with its siblings | the project list, statuses and roadmaps against each project's README and ROADMAP and the [organisation profile](https://github.com/Open-Heavy-Machinery/.github); change them together |

## Rules of this website

1. **Every number comes from a project's code or CI.** When a project changes, regenerate the number or remove it.
2. **Nothing stronger than the code.** Anything that does not exist yet is marked *planned*.
3. **No external requests:** no web fonts, no scripts from a CDN, no tracking. No build step and no framework.
4. **One procedure per demo.** Step-by-step demos live in the [wiki](https://open-heavy-machinery.github.io/open-wiki/demos/); the site's quick starts stay short and link there.
5. **Images and cards say where their data comes from.** Each card's template names its file, commit and md5, or its tag; each rendered image names its script and version.
6. **Engine and machine makers are named only to identify what is modelled.** No logos, no affiliation, and no specification text from a paywalled standard.

## Pull requests

- **Description**, in English, with the organisation's template: what changes, the checks above with their results, and the pages of the wiki or the profile that must change with it.
- **Commits** in English, in the repository's style. If an AI agent helped, say so with an `Assisted by:` trailer naming it.
