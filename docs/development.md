# How this repository works

For whoever changes something here. How to make each kind of package is in the guides that the [README](../README.md) lists, and how HoardStuff uses them is in its [architecture.md](https://github.com/raetha/hoardstuff/blob/dev/docs/architecture.md), "The marketplace".

| Folder | What it has |
| --- | --- |
| `collections/`, `themes/` | Types and themes: descriptions, words and pictures, never code |
| `services/`, `features/` | Plugins, which are Python |
| `templates/` | The examples of the guides, checked like the rest but not offered |
| `scripts/` | `check_coins.py` says when the coin books need a new year, `make_words.py` makes the words for picture keywords |
| `docs/` | The guides, [how to translate](translations.md), this page, [releasing.md](releasing.md) and [audits.md](audits.md) |

## Trying a change

Nothing has to be installed here: the check and the tests are HoardStuff's. With both repositories side by side, on `dev`:

1. `cd hoardstuff && python -m hoardstuff.packages ../hoardstuff-marketplace ../hoardstuff-marketplace/templates` checks every package, with Python 3.15. CI does the same.
2. For a change to code, or to a type's fields, commit it here and run `.venv/bin/python scripts/get_packages.py ../hoardstuff-marketplace` in HoardStuff, which copies everything into it. `bash scripts/run_tests.sh` then runs its tests with the change, and makes `.venv` the first time.
3. Look at it in the app: `python manage.py demo` there, as its [guide](https://github.com/raetha/hoardstuff/blob/dev/docs/development.md) says.

A package that needs something new in HoardStuff goes to `dev` here only once HoardStuff's `dev` has that.

## Versions, and what is new

There is no changelog here. Each package has a `version`, and says in `changes` what is new in it, in one or two sentences for whoever runs a server. The notes of a release are made from those.

- Raise `version` with each change to what a package has: the last number for a fix, the middle one for something new. A release refuses a package that changed and has the same version.
- What someone else contributed is credited in `changes`: `Thanks to @login (#N).` GitHub names everyone whom the notes of a release mention as its contributors.
- Names that are stored (a type's field keys, what a plugin keeps) are never dropped or renamed.

## Branches and releases

| Branch | What goes there | What a push does |
| --- | --- | --- |
| `main` | One squash-merged commit per release. Never pushed to directly. | Releases every package with a new version, unless there is a `DRAFT` file. Then resets `dev` to `main`. |
| `dev` | Adopted work, and Dependabot's updates. | Makes a test version of every package that changed. |
| `try/<topic>` | Experiments, branched from `dev`. | Nothing by itself; open a pull request into `dev` to run CI. |

Claude runs `dev`: small, settled changes go straight onto it, larger ones through a pull request that Claude squash-merges once CI is green. No pull request is ever a draft, since a session can't mark one ready and GitHub won't merge it: one that waits for the owner says so in its description. Only the owner merges into `main`, and a pull request for a release is opened only when the owner asks.

How to release, the keys and the repository's settings are in [releasing.md](releasing.md).

## What CI does

`.github/workflows/build.yml`, on every push and pull request: no code in types and themes, and every package passes HoardStuff's own check. `CI passed` waits for both and is the one check `main` requires. A push to `dev` then makes test versions, and one to `main` a release.

**A test version by hand:** **Actions → Build → Run workflow**, with `dev` as the branch, makes one of every package, changed or not. It helps when test versions have to be made again, such as after a change to how HoardStuff reads them. GitHub shows the button because `main` has a workflow with the same name.

`.github/workflows/coins.yml` opens an issue once a year, when the coin books need the coins of a new year. It runs from `main`, so it starts with the first release.
