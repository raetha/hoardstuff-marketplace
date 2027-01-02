"""Works out how each model of the plugin picture-keywords would see each thing in its things.py, and writes that to
its folder data. Run it after a change there, never on a server, in the same way as make_words.py and with the same
folder. It only needs the models, and takes a minute, with some more for the large one:

    ../hoardstuff/.venv/bin/python scripts/make_things.py /tmp/words [small medium large]"""

import sys
from pathlib import Path

from make_words import DATA, SEES, Say, download, judging, np
from sees import things


def main(folder: Path, size: str) -> None:
    folder.mkdir(parents=True, exist_ok=True)
    which = SEES["models"][size]["looks"]
    weights = download(which["address"], folder / f"{which['name']}.npz")
    say = Say(weights, download(SEES["pieces"]["address"], folder / "tokens.model"))
    numbers = say.say([text for _key, text in things.ASKED])
    np.savez_compressed(
        DATA / f"{which['name']}-things.npz", keys=np.array([key for key, _text in things.ASKED]),
        numbers=np.rint(numbers * judging.FINE).astype(np.int16),
    )  # fmt: skip


if __name__ == "__main__":
    for chosen in sys.argv[2:] or SEES["models"]:
        main(Path(sys.argv[1]), chosen)
