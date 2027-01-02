# Audits

Reviews of the whole repository. Repeat before a release and whenever the owner asks for a full review; record each one below, newest first.

## Checklist for a full review

The general checklist is the owner's `repo-review` skill. This repository adds:

1. **Every package passes the check** of HoardStuff's `dev`, and HoardStuff's tests pass with a fresh copy of what is here ([development.md](development.md), "Trying a change").
2. **No code in types and themes**, and none hidden in a picture.
3. **Plugins:** each asks for no more permissions, and names no more websites, than it uses. Read all code that is new since the last review: it runs on people's servers.
4. **What we may offer:** no makers' logos, no data that its owner doesn't let anyone reuse, and a licence file with each plugin that someone else made.
5. **Sources:** `python3 scripts/check_sources.py` in HoardStuff, with the keys set, and `python3 scripts/check_coins.py` here.
6. **Releasing:** `SIGNS_WITH` in `build.yml` is a commit whose `hoardstuff/packages/` was read, the key is only used in the job `release`, and every package that changed has a higher version and says what is new.
7. **Guides:** the examples still work when someone follows each guide from the start.

## Reviews

None of this repository by itself yet. Most of the plugins' code was in HoardStuff until 2026-12-27, whose [full review of 2026-12-26](https://github.com/raetha/hoardstuff/blob/dev/docs/audits.md) covered it there. The first one here is due before the first release.
