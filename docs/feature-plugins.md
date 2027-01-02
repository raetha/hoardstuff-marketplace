# Making a plugin with a feature

A plugin adds something to collections that a description can't: pages of its own, and things it keeps, such as decks. [`features/decks`](../features/decks) and [`features/coin-books`](../features/coin-books) are complete examples, and [`features/round-years`](../features/round-years) is a small one that [adds to every type](#on-hoardstuffs-own-pages). If you only want another type of collection, or colours, you don't need one: types and themes hold no code. To connect another site, make a [service](services.md).

The interface is new, and can still change until HoardStuff's first release.

## The folder

```
features/short-notes/
  plugin.json
  icon.svg
  __init__.py
  templates/notes.html
```

`icon.svg` is [its icon](collection-types.md#an-icon). More `.py` files are fine, and a `README.md`. A plugin for the camera also has a folder `files`. Nothing else can be in it. Start from [`templates/features/short-notes`](../templates/features/short-notes), which has all three files. This is `plugin.json`:

```json
{
  "format": 1,
  "package": "short-notes",
  "version": "1.0.0",
  "name": "Short notes",
  "about": "Short notes about a collection.",
  "keeps": {
    "note": {"says": {"text": {"text": 500}}}
  }
}
```

The names of the plugin and of what it keeps are stored with people's data, so never change them.

And `__init__.py`:

```python
from hoardstuff.plugins.features import Away, Feature, Here, Shown, _, gettext_lazy, page


class ShortNotes(Feature):
    views = {"notes": gettext_lazy("Notes")}

    def view(self, here: Here, key):
        return Shown("notes.html", {"notes": here.bundles("note"), "can_add": here.shelf.can_manage})

    @page("new/", post=True)
    def new(self, here: Here):
        name = here.posted.get("name", "").strip()
        if not name:
            here.complain(_("Give the note a name."))
        elif here.is_full("note"):
            here.complain(_("This collection has as many notes as there can be."))
        else:
            here.start("note", name, {"text": here.posted.get("text", "")})
            here.say(_("Saved."))
        return Away(here.view_address("notes"))

    @page("<n>/delete/", post=True)
    def delete(self, here: Here, n: int):
        here.delete(here.bundle("note", n, change=True))
        here.say(_("The note is gone."))
        return Away(here.view_address("notes"))
```

A collection has the plugin when its type names it, in `collection.json`: `"plugins": { "short-notes": {} }`. What stands between the braces is for the plugin to read, in `here.shelf.says`. A kind within a type, such as a card game, can tell it more, and `here.shelf.about(maker)` gives that.

## What you get

Everything comes from `hoardstuff.plugins.features`, and [`here.py`](https://github.com/raetha/hoardstuff/blob/dev/hoardstuff/plugins/here.py) has all of it, each with a line on what it does. The most important is `Here`: one person, looking at one collection. It already knows what that person may see and change, and refuses the rest.

To go over everything of a type that a person can see, in this collection and their others, use `here.alike(how)`. You give it a function that turns what a thing says into the few facts you care about, and get the things grouped by those. It is remembered until something changes, so it stays quick with thousands. `here.known(numbers)` then gives you the ones a page shows.

| Ask for | To |
| --- | --- |
| `"things": "read"` | See the things in the collection: `here.things()`, `here.thing()`, `here.alike()` |
| `"things": "change"` | Also put them in what you keep, and take them out: `here.put()`, `here.take_out()` |
| `"places": true` | Know where something you keep is, and let people pick a place |
| `"loans": true` | Know what is lent out: `thing.lent` |
| `"people": true` | Know whose a thing is, and who made what you keep |
| `"camera": true` | Run scripts of your own on the pages with the camera |
| `"everywhere": true` | Be there for every type of collection, without a type that names the plugin |

People read these before they install a plugin, so ask for as little as you can. Prices, notes about a copy and private details are never given.

## What you keep

Each kind in `keeps` can have:

- **`says`**: what one says of itself, each with the longest text it can be (`{"text": 500}`), or as a list of so many texts of such a length (`{"words": 20, "each": 60}`). Anything else is cut or dropped. Fill in `takes` to look it over once more: it also gets what comes out of an export that someone may have changed.
- **`owned`**: it is of one person, who can change it. Otherwise it is of whoever manages the collection.
- **`open`**: the names in `says` that everyone who can add things may change, such as what nobody in the household is looking for.
- **`holds`**: things are really in it, as cards are in a deck, and not in their place meanwhile. HoardStuff then shows it on the page of a thing, in places, in the search and where things are scanned, with the `words` you give it. A copy can be in one such thing at a time.
- **`parts`**: the parts that a thing can be in, such as a sideboard.
- **`most`**: how many a collection can have. It is 200 without this.

HoardStuff stores it all, so it is in backups and exports, and goes when someone deletes their account.

## Pages

- `@page("<n>/edit/")` makes a method a page at `/collections/<collection>/<plugin>/<n>/edit/`, and gives it the number. `<n>/` is the page of something you keep, and `new/` starts one.
- A page that is just opened can't change anything. Check `here.is_form`, or use `@page(…, post=True)`. Call `here.alone()` first in a form that looks at what there is before it starts something, so that two clicks don't start two.
- `here.only_managers()` keeps everyone else off a page.
- Answer with `Shown("a.html", {…}, title)` or `Away(address)`. If something isn't there: `raise here.not_there()`.
- Templates are [Django's](https://docs.djangoproject.com/en/stable/ref/templates/language/). They have `here`, what you give them, and these: `{% picture thing %}`, `{% front thing %}`, `{% place where %}`, `{% whose_in thing %}`, `{% field one %}`, `{% address "new/" %}`, `{% scan_into bundle %}`. Every form needs `{% csrf_token %}`.
- Use HoardStuff's own classes (`btn`, `row`, `sections`, `grid`), so that every theme fits. No scripts, and no colours written out.
- Mark every text that people read: `_("…")` in code, `{% translate "…" %}` in a page. A plugin brings its own translations: see [Translating a package](translations.md).

Fill in `begin` to offer something in a collection that is still empty.

## On HoardStuff's own pages

A plugin can add a part to the page of a thing, and one to the home page. Say which in `plugin.json`, and fill in the method for each:

```json
"permissions": { "things": "read", "everywhere": true },
"shows": ["things", "home"]
```

```python
class RoundYears(Feature):
    home = gettext_lazy("Round years"), gettext_lazy("What turns 25, 50, 75 or 100 this year")

    def on_things(self, around: Around, things):
        return {thing.n: Shown("thing.html", {"years": 50}, _("Round years"), data={"years": 50}) for thing in things}

    def on_home(self, around: Around):
        return Shown("home.html", {"rows": []}, data={"things": []})
```

- **`on_things`** gets several things at once, and answers by the number of each. Leave out those that you have nothing to say about. Ask for what you need for all of them in one go, since a program can ask about hundreds.
- **`on_home`** answers with one part, or None when there is nothing. `home` has its heading and a line below it. People can move it or leave it out.
- **`data`** is the same as plain data, for programs that ask HoardStuff instead of reading a page: texts, numbers, yes and no, lists and dicts. Fill it in whenever there is something to show.
- **`Around`** is one person, and all the collections they can see that the plugin is for: `around.shelves`, `around.alike(how, kinds)`, `around.known(numbers)`, `around.bundles(kind)`, `around.learned(kind, names)` and `around.made_by_address(name)`. It only looks. HoardStuff asks for a part on every visit, so keep to `alike`, which is remembered.
- Both are left out when they fail, and never show on public pages.

## Work that happens by itself

A plugin can look things up while nobody waits. [`features/about-makers`](../features/about-makers) asks Wikidata who made what people have:

```json
"jobs": { "look_up": 6 },
"websites": ["www.wikidata.org"],
"learns": { "maker": { "says": { "born": { "text": 10 } }, "days": 180 } }
```

```python
    def look_up(self, work: Work):
        makers = work.alike(by_maker, ["books"])
        for name in work.due("maker", makers):
            work.learn("maker", name, find(work, name))
```

- **`jobs`** has the names of your methods, with the hours between two runs.
- **`websites`** has every website that it asks. `work.ask(address, {…})` gives the answer in JSON, or None when there is nothing. It raises `SourceError` when the website can't answer. Anything else than these websites is refused.
- **`learns`** says what you keep of what you found out: what one can say, as in `keeps`, and for how many days. `work.due(kind, names)` gives those to ask about now, `work.learn(kind, name, {…})` keeps an answer, and `{}` notes that there was none. Keep only what is about the name itself. Nothing in it may say who has it.
- **A run** asks at most 200 questions in at most five minutes. HoardStuff then ends it, and the next one goes on, so keep each answer as soon as you have it.
- A job sees what things say, and not whose they are. It can't change anything that people have.
- **A plugin with both `jobs` and `websites` starts off.** People turn it on themselves, because it tells a website what they have. Say in `about` which one it asks.

## The camera

A plugin can recognize things that have no barcode. [`features/card-scanning`](../features/card-scanning) does it for cards. Ask for `"camera": true`, put your scripts in the folder `files`, and name them in the order they load:

```json
"scripts": { "camera": ["camera.js"], "photo": ["card-photo.js"] }
```

Those for `camera` are on the pages where people scan. Those for `photo` are where they add a photo of their own copy.

**In the browser**, `camera.js` adds a function to the list `window.hoardstuffCameras`. HoardStuff calls it with these:

| | |
| --- | --- |
| `video`, `held` | The camera's picture, and how high the frame on screen is, as a part of what shows |
| `ask(what)` | Asks the server. `{ picture: "…" }`, with fingerprints and a dot between them, says whether it is `sure`. With `near: 1` it gives what it could be, and with `printings: 1` every version of the likeliest |
| `say(text)`, `ready(yes)` | Tells the person something, and says whether things can be recognized yet |
| `texts` | The addresses of a text reader, Tesseract |
| `keepsPhoto()` | Whether the person wants a photo of what they scan |

It gives back an object with `hint` (what to do, in a sentence), `looking`, `opened()`, and three that look: `look(high, goesOn)` for each look of the open camera, `closest(high)` for the button, and `photo(picture)`. `look` gives nothing, or a function that says what was seen. All of them say it the same way: `{ picture, closer, photo }`, with the fingerprint to search by, how a closer look sorts what is found, and a photo or nothing.

**On the server**, name the file with everything you can recognize, and HoardStuff gets it, checks it and keeps it up to date:

```json
"fetches": {
  "cards": {
    "name": "List of cards", "address": "https://example.org/cards-1.gz", "days": 7,
    "usual": 15, "most": 40, "unpacked": 100, "kept": 1.75, "memory": 13
  }
}
```

It has to be packed with gzip. `usual`, `most` and `unpacked` are megabytes. `kept` and `memory` say how many times the download it takes on the disk and in memory, which people see before it is fetched. Put a new number in the address when you change what is in the file.

Your `Feature` then has `camera` (the words on the two buttons), `fetched` (what the page of services says about the file), and `read(name, body)`, which makes a `Recognizer` of it. A fingerprint has 32 bytes. `Prints` compares one with hundreds of thousands at once.

Pictures of what people have never go to the server. That is a rule, and whoever reads your scripts looks for it.

## What is in a picture

A plugin can also look at the pictures of things on the server, and say which words fit. [`features/picture-keywords`](../features/picture-keywords) does it, and [picture-keywords.md](picture-keywords.md) says how. A server uses one such plugin at a time. Ask for `"pictures": true`, make your class a `Sight` instead of a `Feature`, and fill in all its methods, which say what they want.

- Name the models under `sees`, as ours does: exactly `small`, `medium` and `large`, each with the half that `looks` and the one that `reads`, and the file with the `pieces` of words. HoardStuff gets them, compares the hash, and tells people first what they take: `kept` is the share of the download that stays, and `works` the megabytes of memory on top of the file.
- A file reaches you as an array of numbers up to 255, which is only read from the disk as far as you use it.
- Calculate with `np` from the interface. It is numpy without what reads or writes files. Import it inside the function that needs it, or in a file that is only imported there, since it takes memory that most of a server never uses.
- Files that you need yourself go in the folder `data`, as `.npz`. `self.data("name.npz")` gives what is in one, and `arrays` of the interface reads it.
- HoardStuff keeps what you say of a picture apart from everything that people fill in, and never brings back a word that someone took away.

## What isn't allowed

The check refuses other imports than the interface, your own files and harmless parts of Python (`re`, `datetime`, `json`, `math` and the like), names that start with an underscore on anything but `self`, `open`, `eval`, `getattr` and their kind, and `.format()`. In pages: scripts, `|safe`, `{% load %}` and `{% extends %}`.

That is no guarantee, since a plugin runs inside HoardStuff. It keeps mistakes out, and helps whoever reads your code before it is offered here.

## Check it

With [HoardStuff's code](https://github.com/raetha/hoardstuff) beside this repository:

```
cd hoardstuff && python -m hoardstuff.packages ../hoardstuff-marketplace
```

To try it on a server of your own, set `HOARDSTUFF_UNSIGNED_PLUGINS=true` for the container. Then make a zip file of the folder, and add it under **Marketplace → Add from a file**, with a type that names it.
