# Translating a package

Write everything in English. Its translations live in the package itself, so they can be made and released without a new version of HoardStuff. Every kind of package has them in the same way: types, themes, services and features.

```
features/short-notes/
  plugin.json
  locale/
    de.po
    pt-br.po
```

There is one file for each language, named by its code in small letters. It is the usual `.po` form, which [Poedit](https://poedit.net), Weblate and most other tools for translators open. Nobody has to compile it.

HoardStuff offers a language once it is translated into that one itself. A package can have more, and they are used from that day on. Until something is translated, it shows in English.

## Making the file

With [HoardStuff](https://github.com/raetha/hoardstuff)'s `dev` beside your package, in its folder (Python 3.15, and nothing else):

```sh
python -m hoardstuff.packages --language de ../short-notes
```

It writes `locale/de.po` with every text that the package has: those in its description, and for a service or a feature those in its code, pages and scripts. Fill in what stands after `msgstr`:

```po
#. In __init__.py:12
msgid "%(count)s note"
msgid_plural "%(count)s notes"
msgstr[0] "%(count)s Notiz"
msgstr[1] "%(count)s Notizen"
```

Run it again after a text changed. What is translated stays. A text that changed a little keeps its translation, marked `fuzzy`: it shows in English until you have looked at it and taken that mark off. With `--language` after the folder and no code, it renews every file that is there.

- Keep what is between `%(` and `)s`, or in braces such as `{n}`, as it is. It can go anywhere in the sentence.
- Keep tags such as `<strong>` too, and write a percent sign as the English does: `%%` where that has two.
- In a text from a page, use the quotation marks of your language, not `"`.
- Leave a text empty to show it in English.
- `Plural-Forms` at the top says how the language counts. It is filled in, and you only need to touch it if it is wrong.

The check says what is wrong, with the line: `python -m hoardstuff.packages ../short-notes`. It is a change like any other, so raise the package's `version`.

## Writing something that can be translated

A description needs nothing: all its words are found. What a version says in `changes` stays in English.

In a service or a feature, mark every text that people read:

| Where | How |
| --- | --- |
| Code | `_("Saved.")`, with values put in afterwards: `_("Saved %(name)s.") % {"name": name}` |
| Code that runs once, at the start, such as the names of views or fields | `gettext_lazy("Notes")` |
| How many | `ngettext("%(n)s note", "%(n)s notes", count) % {"n": count}` |
| One word with two meanings | `pgettext("the month", "May")`, or `pgettext_lazy` |
| A page | `{% translate "Notes" %}`, or `{% blocktranslate trimmed %}…{% endblocktranslate %}` with values or tags in it |
| A script | `gettext("Hold it still")`, `ngettext(…)` or `pgettext(…)` |

Import the marks from `hoardstuff.plugins` in a service and from `hoardstuff.plugins.features` in a feature, at the top of a file that `__init__.py` imports at its top too. They then look in your own translations first and in HoardStuff's after that. So common words such as “Save” and “Cancel” may be translated already, and another word of yours never changes anyone else's.

Don't put a sentence together from parts, since other languages have another order.

In HoardStuff's folder, `python scripts/check_words.py ../short-notes` finds what you forgot to mark.
