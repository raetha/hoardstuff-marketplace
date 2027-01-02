# Coin books

The plugin [`features/coin-books`](../features/coin-books) has a book for each series of coins, with a place for every year and mint, and lets people make their own for any others. Stamps have a plugin of their own: [stamp-books.md](stamp-books.md). Coins have no source that lets anyone keep its list, so the books are our own, written from plain facts: which year was made at which mint. `printed.py` has them, and says at its top how a line is written.

## How it works

- **What fills a place is worked out when a page asks**, from what each coin says: year, mint mark, country, face value, variety and title (`facts.py`, `places.py`). Only which books someone started, the lines of their own and what they left out are kept. So a corrected book, or a coin that gets its year, is right everywhere at once.
- **A coin that doesn't say enough is asked about, not guessed.** It shows under "These may belong here". In a book of a US coin that has mint marks, no mark means Philadelphia, as collectors read it.
- Two coins of one face value in one year (the Morgan and Peace dollar of 1921) are told apart by name: `Design.rivals`.
- **A new year comes by itself only for a coin that stays the same** (`today` in its line), and doesn't count until someone checked that it was made (`CHECKED`, `Slot.guessed`).
- Rarities stand beside the book and don't count.
- Thousands of coins are many of the same, so places are looked up once for each different set of facts (`here.alike`), and only the coins that a page shows are fetched whole (`here.known`).

## Changing a book

- `Printed.key` and `Slot.key` are stored with people's books and with what they left out. Never change either for a place that was there: no line of a coin that is there already is changed, only new ones are added.
- Take only facts, from two sources that agree. Never a catalogue's numbers, texts or pictures.
- Raise the version in `plugin.json`.

## Coins of a new year

Some things need someone to look: new designs, coins that end, countries that join the euro. No free source says which coins a mint makes. `.github/workflows/coins.yml` asks monthly whether it is time, and opens an issue in March with the steps. It runs `main`'s copy, so it starts once it is on `main`. `python3 scripts/check_coins.py` says the same by hand.

A server that is never updated shows places for new years, but never says that a coin is missing which nobody made.
