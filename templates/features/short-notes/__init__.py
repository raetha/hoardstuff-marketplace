"""Short notes about a collection. An example to start a plugin of your own from: docs/feature-plugins.md."""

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
