# HoardStuff marketplace

Collection types, themes, services and plugins for [HoardStuff](https://github.com/raetha/hoardstuff), the self-hosted home for everything your household collects.

It has four sections:

| Section | Holds | Code |
| --- | --- | --- |
| Collections | Types of things to collect, such as books, and kinds within them, such as Magic among card games | Never |
| Themes | Colours for light and dark | Never |
| Services | Where details, prices and sync come from. Each names the websites it asks, and can't ask others | Yes |
| Features | Plugins such as decks, coin books, stamp books, card scanning, keywords from pictures and round years | Yes |

HoardStuff comes with everything made here, so a server without internet lacks nothing. With internet it finds newer versions between its releases, under **Marketplace**. What is offered here has been checked, tested and signed. The first release is still to come.

## Making your own

- [A collection type](docs/collection-types.md), with an [example](templates/collections/teapots). No code
- [A theme](docs/themes.md), with an [example](templates/themes/orchard). No code
- [A service](docs/services.md), with an [example](templates/services/shelfie) to start from
- [A card game](docs/card-games.md)
- [A plugin with a feature](docs/feature-plugins.md), with an [example](templates/features/short-notes), also for the camera and for recognizing what is in a picture

Each can bring [its own translations](docs/translations.md).

HoardStuff takes any of them as a zip file, under **Marketplace → Add from a file**. Services and features that weren't signed here also need a setting of the container.

To change something that is here, see [CONTRIBUTING.md](CONTRIBUTING.md). How releases are set up, for the owner: [docs/releasing.md](docs/releasing.md).
