# Notes for Claude sessions

The packages, themes and plugins of [HoardStuff](https://github.com/raetha/hoardstuff), and the guides for making them. How they work inside the app is in that repository's `docs/architecture.md`, and how this repository works is in `docs/development.md`.

## How we work

- **Branches:** never push to `main`. It gets one squash-merged pull request per release, which the owner merges. Claude runs `dev`: small, settled changes go straight to it, others through a `try/<topic>` branch and pull request that Claude merges once CI is green.
- Never open a draft pull request: a session can't mark one ready, and GitHub won't merge it. Open it ready, and say in its description when it waits for the owner.
- After every push to `dev`, check that its CI run went green: `gh api "repos/raetha/hoardstuff-marketplace/actions/runs?branch=dev&per_page=3"`.
- **No code in collection types and themes.** Only plugins hold code.
- Everything that a type names among services and plugins is optional: it has to work without them.
- One name for each package in the whole marketplace, and one copy on a server, whichever types use it.
- Collection types and themes are CC0. Our plugins are under HoardStuff's licence, others' under MIT or Apache 2.0. No makers' logos, and no data that its owner doesn't let anyone reuse.
- Words are short and plain, and in English. Translations go beside them, in `locale/de.po` of each package (`docs/translations.md`).
- **Releases:** a push to `main` releases every version that wasn't yet (`release` in `build.yml`, with HoardStuff's `packages/releasing.py`), as release number 1, 2, 3 and so on, with a zip file for each and `list.txt`, which every server reads. While there is a `DRAFT` file nothing is released: never remove it, or open a pull request for a release, unless asked. Raise a package's `version` with each change to it, and say what is new in `changes`, in one or two sentences for whoever runs a server. There is no changelog, so what someone else contributed is credited there: `Thanks to @login (#N).` When it needs something new in HoardStuff, say from which version in `hoardstuff`.
- **Test versions:** a push to `dev` makes one of every package that changed (`test` in `build.yml`), in the release `testing`. Only test builds of HoardStuff use them, and they are signed with `TEST_SIGNING_KEY`. So a change can be tried on a server without a higher version for each try. How it is set up is in `docs/releasing.md`.
- Names that are stored (a type's field keys, what a plugin keeps) are never dropped or renamed. The release refuses it.
- A package that needs a new HoardStuff goes to `dev` here only once HoardStuff's `dev` has that: the check here uses it.
- Signing keys never go in the repository, a log or a chat. The key is the secret `SIGNING_KEY`, and its other half is in `KEYS` in HoardStuff's `packages/signing.py`.
- Releases are made by the commit of HoardStuff in `SIGNS_WITH` in `build.yml`, never by a branch. Read what changed in its `hoardstuff/packages/` before moving it (`docs/releasing.md`, "Releasing").

## Validate

- With HoardStuff's `dev` beside this repository, in its folder: `python -m hoardstuff.packages ../hoardstuff-marketplace ../hoardstuff-marketplace/templates` (Python 3.15). CI runs the same.
- After a change to code or to a type's fields, also HoardStuff's tests with a copy of what is here (`docs/development.md`, "Trying a change").
- This repository uses SHA-256: clone it, never `git init`, and never mix it with a SHA-1 repository such as HoardStuff.
