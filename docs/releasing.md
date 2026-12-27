# Setting up releases

This is for whoever owns this repository. It is done once. Until then nothing is released, and HoardStuff asks GitHub for nothing.

## 1. The signing key

Every package is signed, and HoardStuff only trusts what this key signed. Make it on your own computer:

```
openssl genpkey -algorithm ed25519 -out signing.pem
openssl pkey -in signing.pem -pubout
```

The first line makes the key. Whoever has it can put code on every server that uses this marketplace, so it goes in two places only: the secret of step 2, and somewhere safe of your own, such as a password manager. Never put it in a chat, a message or a repository. If it is lost, servers need an update of HoardStuff before they trust a new one.

The second line shows its public half, from `-----BEGIN PUBLIC KEY-----` to the end. That one is no secret. It goes in `KEYS` in HoardStuff's `packages/signing.py`.

If your computer's `openssl` doesn't know Ed25519, as an older Mac's may not, install a newer one first.

## 2. The secret

1. **Settings → Environments → New environment**, with the name `release`.
2. Under **Deployment branches and tags**, choose **Selected branches and tags**, and add `main`. No other branch can then use the key.
3. **Add environment secret**: the name is `SIGNING_KEY`, and the value is everything in `signing.pem`.

## 3. The settings of the repository

- **Settings → General → Pull Requests:** only squash merging, and **Automatically delete head branches**.
- **Settings → Rules → Rulesets**, one for `main`, set to **Active**: no deletion, no force pushes, a pull request before merging, only squash, and the status check `CI passed`.
- **Settings → Branches**, a classic rule for `dev`: nothing required, no deletion, force pushes allowed.

After that, merging into `main` releases every package with a new version.
