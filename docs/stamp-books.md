# Stamp books

The plugin [`features/stamp-books`](../features/stamp-books) lets people make a book for the stamps they are after, and fills its places with what they have. There are no ready made ones: the numbers that collectors go by belong to the publishers of the catalogues, so people copy them from their own.

It works as [coin books](coin-books.md) do, and was one plugin with them before the first release. They share no code, since a server can have either without the other: a fault in what both do has to be put right in both.

- **What fills a place is worked out when a page asks**, from what each stamp says: its catalogue number, or its year and name, and its country and face value where the book has one (`facts.py`, `places.py`). Only the lines of a book and what someone left out are kept.
- **A stamp that doesn't say enough is asked about, not guessed.** It shows under "These may belong here".
- A book goes by one catalogue, so "Scott 120" and "120" are the same number.
- `Slot.key` is stored with what people left out, so never change it.
