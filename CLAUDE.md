# Notes for Claude sessions

The packages, themes and plugins of [HoardStuff](https://github.com/raetha/hoardstuff), and the guides for making them. How they work inside the app is in that repository's `docs/architecture.md`.

## How we work

- **Branches:** never push to `main`. It gets one squash-merged pull request per release, which the owner merges. Claude runs `dev`: small, settled changes go straight to it, others through a `try/<topic>` branch and pull request that Claude merges once CI is green.
- **No code in collection types and themes.** Only plugins hold code.
- Everything that a type names among services and plugins is optional: it has to work without them.
- One name for each package in the whole marketplace, and one copy on a server, whichever types use it.
- Collection types and themes are CC0. Our plugins are under HoardStuff's licence, others' under MIT or Apache 2.0. No makers' logos, and no data that its owner doesn't let anyone reuse.
- Words are short and plain, and in English. Translations go beside them.
- Signing keys never go in the repository, a log or a chat.
