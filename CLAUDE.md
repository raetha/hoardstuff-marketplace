# Notes for Claude sessions

The packages, themes and plugins of [HoardStuff](https://github.com/raetha/hoardstuff), and the guides for making them. How they work inside the app is in that repository's `docs/architecture.md`.

## How we work

- **Branches:** never push to `main`. It gets one squash-merged pull request per release, which the owner merges. Claude runs `dev`: small, settled changes go straight to it, others through a `try/<topic>` branch and pull request that Claude merges once CI is green.
- **No code in collection types and themes.** Only plugins hold code.
- Everything that a type names among services and plugins is optional: it has to work without them.
- One name for each package in the whole marketplace, and one copy on a server, whichever types use it.
- Collection types and themes are CC0. Our plugins are under HoardStuff's licence, others' under MIT or Apache 2.0. No makers' logos, and no data that its owner doesn't let anyone reuse.
- Words are short and plain, and in English. Translations go beside them.
- **Releases:** a push to `main` releases every version that wasn't yet (`release` in `build.yml`, with HoardStuff's `packages/releasing.py`), as release number 1, 2, 3 and so on, with a zip file for each and `list.txt`, which every server reads. Raise a package's `version` with each change to it, and say what is new in `changes`, in one or two sentences for whoever runs a server. When it needs something new in HoardStuff, say from which version in `hoardstuff`.
- **Test versions:** a push to `dev` makes one of every package that changed (`test` in `build.yml`), in the release `testing`. Only test builds of HoardStuff use them, and they are signed with `TEST_SIGNING_KEY`. So a change can be tried on a server without a higher version for each try. How it is set up is in `docs/releasing.md`.
- Names that are stored (a type's field keys, what a plugin keeps) are never dropped or renamed. The release refuses it.
- A package that needs a new HoardStuff goes to `dev` here only once HoardStuff's `dev` has that: the check here uses it.
- Signing keys never go in the repository, a log or a chat. The key is the secret `SIGNING_KEY`, and its other half is in `KEYS` in HoardStuff's `packages/signing.py`.
