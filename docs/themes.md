# Making a theme

A theme is a set of colours, for light and for dark. It is one file, with no code. [`templates/themes/orchard`](../templates/themes/orchard) is a complete one to start from, and two of ours are in [`themes`](../themes).

For the colours of one server only, there is **Server settings → Colours and logo** in HoardStuff, which needs no package.

## The folder

```
themes/orchard/
  theme.json
```

`locale` can hold translations of its name and what it is about, as with a [collection type](collection-types.md#translations). `theme.json` has a `light` and a `dark`, each with all of these, written like `#1f1428`:

| Colour | Where |
| --- | --- |
| `bg` | Behind everything |
| `panel` | Boxes that stand out from it |
| `ink`, `soft` | Words, and those that matter less |
| `line`, `field` | Lines between things, and the edges of boxes to type in |
| `accent`, `on-accent` | The main button, and the words on it |
| `bad`, `on-bad` | What deletes something or went wrong, and the words on it |
| `bar`, `on-bar`, `bar-mark` | The bar at the top, its words, and the mark under the page that is open |
| `chart`, `chart-hot` | Charts, and what stands out in them |
| `show`, `show-board`, `on-show` | The shelves beside the sign-in form and the top of the statistics, their boards, and the words on them |

The colours of walls, covers and spines aren't part of a theme: people pick those.

A theme needs no icon or screenshot. HoardStuff draws a strip and a sample page in its colours, for light and for dark, so they are always right.

## It has to be readable

The check measures the contrast that WCAG asks for: 4.5 for words, and 3 for edges, marks and charts. It names every pair that has less:

```
“light”: soft on bg is hard to read. Its contrast is 3.9, and it takes 4.5.
```

## Try it

With [HoardStuff's code](https://github.com/raetha/hoardstuff) beside this repository:

```
cd hoardstuff && python -m hoardstuff.packages ../hoardstuff-marketplace/themes/orchard
```

Then make a zip file of the folder, add it under **Server settings → Marketplace → Add from a file**, and pick it on **Your account**. Look at a collection, a thing, the statistics and a form, in light and in dark.

`package`, the name of the folder, is stored for whoever picks the theme, so never change it. Raise `version` with each change, and say what is new in `changes`. What is offered here is given to everyone with [CC0](../LICENSES/CC0-1.0.txt).
