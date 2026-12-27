"""An example to start from: a service that looks books up and reads the file people can take out of it."""

from hoardstuff.plugins import (
    Candidate,
    LookupKey,
    Plugin,
    Record,
    amount,
    day,
    fetch,
    filled,
    identifier,
    read_json,
    read_rows,
    whole,
)


class Shelfie(Plugin):
    key = "shelfie"  # stored with people's data, so never change it
    name = "Shelfie"
    about = "Old and rare books, and what you paid for yours."
    kinds = ("books",)
    rank = 30
    lookup_key = LookupKey("Books from before there were ISBNs.", "https://shelfie.example/keys")
    file_help = "In Shelfie: Settings, then Export."
    file_link = "https://shelfie.example/settings/export"

    # Looking things up

    def search(self, words, kind, page=1):
        return [self._candidate(book) for book in self._ask("search", q=str(words), page=page).get("books", [])]

    def by_identifier(self, code, kind):
        return [self._candidate(book, exact=True) for book in self._ask("isbn", code=code).get("books", [])]

    def by_id(self, source_id, kind):
        book = self._ask(f"books/{source_id}")
        return self._candidate(book) if book else None

    def _ask(self, what, **params):
        headers = {"Authorization": f"Bearer {self.lookup_login()[1]}"}
        return read_json(self.name, fetch(self.name, f"https://api.shelfie.example/{what}", params, headers, pace=1))

    def _candidate(self, book, exact=False):
        return Candidate(
            title=book["title"],
            maker=book.get("writer", ""),
            year=book.get("year"),
            identifier=book.get("isbn", ""),
            data={"pages": book.get("pages"), "publisher": book.get("publisher", "")},
            cover_url=book.get("cover", ""),
            source=self.key,
            source_id=str(book["id"]),
            exact=exact,
        )

    # Reading a file

    def recognises(self, file):
        return file.has("Shelfie ID", "Book")  # headings that no other service has together

    def read_file(self, file):
        return read_rows(self.key, file, record_of)


def record_of(row, line):
    return Record(
        title=row["Book"],
        line=line,
        maker=row.get("Writer", ""),
        identifier=identifier(row.get("ISBN", "")) or "",
        data=filled(pages=whole(row.get("Pages", ""))),
        acquired_on=day(row.get("Bought", "")),
        price=amount(row.get("Paid", "")),
        source_id=row["Shelfie ID"],
    )
