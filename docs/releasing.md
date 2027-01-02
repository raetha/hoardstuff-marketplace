# Releases

This is for whoever owns this repository. Steps 1 to 4 are done once.

| | Releases | Test versions |
| --- | --- | --- |
| Made by | Merging into `main` | Each push to `dev` |
| What | Every package with a new version, as release 1, 2, 3 and so on | Every package that changed, such as `1.0.1-dev.2612271430`, in the release `testing` |
| For | Releases of HoardStuff | Test builds of HoardStuff |
| Key | `SIGNING_KEY` | `TEST_SIGNING_KEY` |

There are two keys so that nothing on `dev` can ever be signed as a release.

## 1. The signing key

Every package is signed, and HoardStuff only trusts what this key signed. Make it on your own computer:

```
openssl genpkey -algorithm ed25519 -out signing.pem
docker run --rm -i --network none --entrypoint python3 ghcr.io/raetha/hoardstuff:dev -m hoardstuff.packages.other_half < signing.pem
```

The first line makes the key. Whoever has it can put code on every server that uses this marketplace, so it goes in two places only: the secret of step 2, and somewhere safe of your own, such as a password manager. Never put it in a chat, a message or a repository. If it is lost, servers need an update of HoardStuff before they trust a new one.

The second line shows its public half, which starts with `Key(`. That one is no secret. It goes in `KEYS` in HoardStuff's `packages/signing.py`. The container only works it out, and has no network.

Everything is signed in two ways with this one key: with Ed25519, and with ML-DSA-65, which a quantum computer can't forge either. HoardStuff wants both to be right. Why one key is enough is in its `docs/architecture.md`, "The marketplace". Each run that signs something also shows the public half in its log, after `Signed with`.

If your computer's `openssl` doesn't know Ed25519, as an older Mac's may not, install a newer one first.

## 2. The secret

1. **Settings → Environments → New environment**, with the name `release`.
2. Under **Deployment branches and tags**, choose **Selected branches and tags**, and add `main`. No other branch can then use the key.
3. **Add environment secret**: the name is `SIGNING_KEY`, and the value is everything in `signing.pem`.

## 3. The key for test versions

Make another key in the same way, with `test-signing.pem` as its name. Then make another environment:

1. **Settings → Environments → New environment**, with the name `test`.
2. Under **Deployment branches and tags**, add only `dev`.
3. **Add environment secret**: the name is `TEST_SIGNING_KEY`, and the value is everything in `test-signing.pem`.

Its public half goes in `TEST_KEYS`, in the same file. Losing this one does no harm: the next test build of HoardStuff can trust another.

## 4. The settings of the repository

- **Settings → General → Pull Requests:** only squash merging, and **Automatically delete head branches**.
- **Settings → Rules → Rulesets**, one for `main`, set to **Active**: no deletion, no force pushes, a pull request before merging, only squash, the status check `CI passed`, and code scanning results from CodeQL.
- **Settings → Code security:** CodeQL's default setup. It finds the languages on `main`.
- **Settings → Branches**, a classic rule for `dev`: nothing required, no deletion, force pushes allowed.

## Releasing

Nothing is released while there is a `DRAFT` file. After the first release, merging into `main` releases every package with a new version.

1. Do a full review and record it in [audits.md](audits.md).
2. Set `SIGNS_WITH` in `.github/workflows/build.yml`. It is the full commit ID of the HoardStuff that makes and signs the release, since its code runs beside the key. Use the commit of HoardStuff's latest release (`gh api repos/raetha/hoardstuff/commits/<version> --jq .sha`), or one from its `dev` while there is none. Before changing it, read what changed in `hoardstuff/packages/` between the two. If a package needs something newer, release HoardStuff first.
3. For the first release, delete `DRAFT`.
4. Open a pull request from `dev` into `main`. Its check uses `SIGNS_WITH` too, so what the release would refuse shows there.
