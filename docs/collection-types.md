# Making a collection type

A type says what a collection holds: what each thing is called, which details it has, how it looks on the shelf, and what its statistics show. It is one file, with no code. [`templates/collections/teapots`](../templates/collections/teapots) is a complete one to start from, and all of ours are in [`collections`](../collections).

You don't need a package for a type that only your household uses: **New collection → Make your own type** in HoardStuff makes one in the browser. A package is for a type that others can use too, or that has statistics, shops or plugins.

For a kind within a type, such as another card game, see [Adding a card game](card-games.md).

## The folder

```
collections/teapots/
  collection.json
  icon.svg
  locale/de.json
```

`icon.svg` is [its icon](#an-icon), `locale` is for translations, and a `README.md` is fine. Nothing else can be in it. This is the least that `collection.json` can say:

```json
{
  "format": 1,
  "package": "teapots",
  "version": "1.0.0",
  "name": "Teapots",
  "about": "Teapots with their material, their glaze and how much they hold.",
  "one": "a teapot",
  "counted": ["{n} teapot", "{n} teapots"],
  "noun": "teapot",
  "shape": "object",
  "fields": []
}
```

- **`package`** is the name of the folder. It is stored with people's collections, so never change it.
- **`version`** goes up with each change. Say what is new in **`changes`**, in a sentence or two.
- **`shape`** is what one looks like on the shelf: `book`, `case` (a film), `sleeve` (a record), `box`, `card`, `coin`, `stamp`, or `object` for what is known by its picture.
- **`hoardstuff`** is the first version of HoardStuff that it works with, when it needs something new there.

It can also have:

| | |
| --- | --- |
| `maker` | What whoever made it is called, such as "Potter or factory" |
| `view` | How a collection opens: `shelf`, `covers`, `album` or `list`. Without it, HoardStuff takes what suits the shape |
| `sections` | What a collection is divided by: `maker`, `series`, or `data.` with the key of a text or a choice |
| `additions` | What the things that belong with another are called, such as "Expansions". Without it, there are none |
| `signable` | `true` when people collect signed ones |

## Details

`fields` has the details, in the order they show. Title, maker, year, series, barcode, place, price, notes, tags and pictures are there already.

```json
{"key": "holds", "label": "Holds", "kind": "number", "unit": "ml", "column": true}
```

- **`key`** is stored with every thing, so never change or drop one. Change the `label` instead.
- **`kind`** is `text`, `long`, `number`, `choice`, `date` or `list`. A choice needs `options`, which are stored too: add to them, and leave the others as they are.
- **`hint`** helps whoever fills it in. **`unit`** goes behind a number.
- **`column`** shows it in the List view. Give a shorter name instead of `true` if the label is long.
- **`filter`** puts a choice above the collection. **`pick`** is for a text or list that people look for one by one, such as the stones of a jewel.
- **`subject`** is for a text, list or choice that says what a thing is about, such as a genre, a character or a team. Following it shows everything that matches, of every type. Leave it out for who made the thing and what it is made of. If the maker itself is what it is about, such as the theme of a building set, give the type the feature `maker_is_subject`.
- **`private`** keeps it from everyone but the owner, like a price. **`report`** puts it in the report for an insurer.
- **`work`** is the same for every edition, such as what a book is about. **`only`** lists the options of the field `format` that it is for.
- **`upto`** names another number, to show both as one: 2 to 4 players.
- **`called`** has other names of its column in files that people bring in.

Leave out what hardly anyone fills in. Most of ours have about ten.

## What its things are looked up as

`lookup` is a name of 2 to 12 small letters. There are three ways:

- **A name of its own**, such as `teapots`. People fill in the details, until there is a [service](services.md) with the same name among its `kinds`.
- **One of ours**, such as `books` or `comics`. Its things are then found where those are, and HoardStuff treats them as those: `features`, `asks`, `shops` and the like come from our type, not from yours.
- **`barcode`**, for any product that has one. Shops then say what it is called.

Without a `lookup`, people fill in everything. These parts say something about all things with the same `lookup`, so they need a name of its own:

- **`features`** is what HoardStuff does for them. [`features.py`](https://github.com/raetha/hoardstuff/blob/dev/hoardstuff/inventory/features.py) lists them all, each with a line on what it is.
- **`asks`** has the boxes of the search, for when there is a service: `title`, `maker`, `publisher`, `number` and `year`, each with its name.
- **`shops`** are links that look for a thing in a shop, with `{q}` where the words go. **`shop_words`** says which words those are.
- **`sold_as`** is how HoardStuff knows one by its barcode, for the scanner that takes anything. `categories` are the names that shops sort it under, and `words` are what stands in a shop's title of one: `{"categories": ["Teapots"], "words": ["teapot", "tea set"]}`. Only give words that hardly ever stand on anything else.
- **`looks_like`** is how HoardStuff knows one by a photo, when recognizing pictures is turned on. It names things from the plugin's own list (`THINGS` in [`features/picture-keywords/things.py`](../features/picture-keywords/things.py)): `["Pottery or glass"]`. With these two, people are also told of your type when they scan such a thing on a server that doesn't have it yet.
- **`called`** has other names of the usual columns in files, such as `{"maker": ["potter"]}`, and **`schema`** what an export calls them, in the words of [schema.org](https://schema.org).
- **`plugins`** names the plugins with a feature that suit it: `{"short-notes": {}}`. What stands between the braces is for that plugin. HoardStuff offers them to whoever installs the type, but nobody has to take them, so the type has to work without.

## Statistics

Every type has the usual charts, such as who made the things and each choice. `statistics` adds to that:

```json
"statistics": {
  "facts": [{"sum": "holds", "per": 1000, "label": "Litres of tea in all", "largest": "The largest", "says": "{n} ml"}],
  "charts": [
    {"count": "data.material"},
    {"spread": "holds", "from": [1, 250, 500, 1000, 2000], "label": "Size, in ml"}
  ]
}
```

A **fact** adds up a number, and names the thing with the most. `per` divides the sum, such as minutes into hours. With `copies`, each copy counts.

A **chart** is one of these. Yours come first, and the usual ones about something else follow.

- `count`: how many there are of each `maker`, `series`, `decade`, or `data.` with the key of a text, choice or list. `most` limits it. `singles` also shows those of which there is one.
- `add`: a number added up `by` one of those.
- `spread`: how many there are of each size, starting `from` these numbers.
- `years`: how many came out in each year. Its text is the name of the chart.

Private details can't be in statistics.

## An icon

`icon.svg` shows beside the type in the marketplace, on its collections and where people choose what they collect. Features and services can have one in the same way. Without it, the first letter of the name shows.

```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">
  <path d="M6 10h11v4a5.5 5.5 0 0 1-11 0z" fill="none" stroke="currentColor" stroke-width="2"/>
</svg>
```

- It starts as this one does, in a box of 24 by 24, and has only paths in it, at most 16. The file is 12 KB at most.
- A path can say `d`, `fill`, `fill-rule`, `stroke`, `stroke-width`, `stroke-linecap` and `stroke-linejoin`. Anything else is refused.
- Use no colour, or `currentColor`: it then takes the colour of the words beside it, in light and in dark. A service's logo can have its own.
- It shows as small as 28 pixels, so draw one thing, with lines about 2 wide.
- Show what is collected, not a maker's logo, unless the maker allows that. A drawing that looks like someone's logo is taken for it too.

## Translations

Write the package in English. `locale/de.json` has the same words in German:

```json
{
  "words": {"Teapots": "Teekannen", "a teapot": "eine Teekanne", "Holds": "Fasst"},
  "counted": ["{n} Teekanne", "{n} Teekannen"],
  "plural": "nplurals=2; plural=(n != 1);"
}
```

What isn't in it shows in English.

## Try it

With [HoardStuff's code](https://github.com/raetha/hoardstuff) beside this repository, check it:

```
cd hoardstuff && python -m hoardstuff.packages ../hoardstuff-marketplace/collections/teapots
```

It says everything that is wrong, in sentences. Then make a zip file of the folder and add it to a server of your own, under **Marketplace → Add from a file**. It holds no code, so every server takes it.

What is offered here is given to everyone with [CC0](../LICENSES/CC0-1.0.txt). It can't have a maker's logo, or data that its owner doesn't let anyone reuse.
