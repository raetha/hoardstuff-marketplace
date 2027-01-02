# Contributing

Bug reports, fixes and new packages are welcome.

- **Issues:** something wrong in a type, a theme, a service or a plugin belongs here. Say which version of it you have (**Marketplace** in HoardStuff shows it). Anything else belongs at [HoardStuff](https://github.com/raetha/hoardstuff/issues).
- **Pull requests** go against the `dev` branch.
- **Before opening one**, run the check, with HoardStuff's `dev` branch in a folder beside this one: `cd hoardstuff && python -m hoardstuff.packages ../hoardstuff-marketplace ../hoardstuff-marketplace/templates`. It needs Python 3.15 and nothing else, and says everything that is wrong in sentences.
- **Raise the package's `version`**, and say in its `changes` what is new, for whoever runs a server.
- **Translations** are in each package, and HoardStuff makes the file to fill in: see [docs/translations.md](docs/translations.md).

The guides for making each kind of package are listed in the [README](README.md), and how this repository works is in [docs/development.md](docs/development.md).

## This repository uses SHA-256

Its commit IDs have 64 characters instead of 40. Clone it with Git 2.30 or newer, and don't start from `git init`, which makes the older format. Git can't mix the two, and some editors and graphical Git programs can't open it yet.

## Licences

[LICENSE.md](LICENSE.md) says which licence each folder has.

- **Types and themes:** by opening a pull request, you give what is in it to everyone with [CC0](LICENSES/CC0-1.0.txt). It can't have a maker's logo, or data that its owner doesn't let anyone reuse.
- **A plugin or service of your own** has a licence file of its own, MIT or Apache 2.0.
- **A change to one of ours, or to anything else here:** the same terms as for [HoardStuff's own code](https://github.com/raetha/hoardstuff/blob/dev/CONTRIBUTING.md#your-code-and-the-licence).
