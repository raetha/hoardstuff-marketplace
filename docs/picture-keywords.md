# Keywords from pictures

The plugin [`features/picture-keywords`](../features/picture-keywords) recognizes what is in a picture, and how well a picture fits any phrase. What HoardStuff itself does for it is in [its architecture](https://github.com/raetha/hoardstuff/blob/dev/docs/architecture.md), "Keywords from pictures", and what a plugin like this gets is in [feature-plugins.md](feature-plugins.md), "What is in a picture". It is a model with one task, not a language model, and runs on the server itself.

- **The model** is SigLIP 2 from Google, which turns a picture and a text into numbers that are alike when they fit. Its licences, Apache 2.0 for the code and the model and CC BY 4.0 for the rest, allow a paid service. The better known models for tags don't all.
- **No second container.** Immich has one because it goes through tens of thousands of photos and faces. A household has some hundreds of pictures, looked at once each. The usual library for this (ONNX Runtime) doesn't run on Alpine, so `model.py` does the few steps of the model with numpy, in whole numbers of 8 bits. It takes 0.16 seconds for a picture on one core of a server and about 170 MB, only in the job, and gives nearly what the full model does (a cosine of 0.999).
- **Only half of the model is needed.** The words are fixed, so `scripts/make_words.py` works out their numbers beforehand (`data/`, a file for each size), and a server only downloads the half that looks.
- **Three sizes** (`sees` in `plugin.json`), and an administrator picks one by what the server can do. Immich uses the same family, by default about our medium one. Measured in December 2026, one core each:

  | | Small (B/32) | Medium (B/16) | Large (So400m/16) |
  | --- | --- | --- | --- |
  | Time for a picture, memory | 0.15 s, 170 MB | 0.44 s, 170 MB | 1.9 s, 510 MB |
  | 3,097 photos (Open Images), 82 words: how well right and wrong are told apart (AUC) | 0.83 | 0.84 | 0.84 |
  | 480 animals made of random colored shapes: the right one of 40 comes first | 35% | 48% | 62% |
  | The 24 turtles among them that get the keyword "Turtle" | 42% | 83% | 96% |

  A graphics card isn't used: its libraries need another image, several times as large.
- **A word fits** when a picture is much more like it than pictures usually are (`judging.py`). What is usual was measured on 2,600 museum pictures and 1,500 photos, for each size by itself. The words in `more_words.py` have to fit better than the first ones: with 600 more, one often fits a little by chance.
- **A kind comes with its broader word** (`BROADER`): a robin is also under Birds. Of the kinds under one word only the best can be right, and only when it stands out. Otherwise the picture gets the broader word alone. On photos the right bird was first in 78% and the right dog breed in 70%.
- **Styles** (`STYLES`) are only those that a picture can tell. Impressionist paintings of the Metropolitan Museum were recognized in 87%, 96% and 67% (small, medium, large), and other paintings beside them wrongly in 6%, 11% and none. No museum picture was wrongly called abstract. Cubism, surrealism, expressionism, art deco and art nouveau weren't told apart well enough.
- **Writing** is for pieces with words in them. A signature doesn't set it off: it is too small. That is also why nothing here says whether something is signed or numbered. No model could tell in a photo of the whole piece, let alone whether a signature is printed.
- **No word says someone's sex or origin,** which a model guesses badly.
- Jewelry gets one kind, and at most three materials.
- **Which words for which type** is in the package of the type, as names of groups (`GROUPS` in `words.py`).

## What a thing is

Someone can show a thing without a barcode to HoardStuff's scanner, which then suggests where it goes. The words above say what is *in* a picture, and a painting of a chair has a chair in it. So `things.py` has a second, short list: what the thing itself is, such as a painting, a coin or a piece of furniture, each asked for in several ways.

- **Only one can be right**, so they are compared with each other, and with what a camera sees when it isn't held at a thing at all (`NOTHING`). HoardStuff names those that are likely enough, at most three.
- **The package of a type names its own** in `looks_like`. A thing that no type names is still recognized, so that a type from someone else can name it.
- Tried on 459 photos of Open Images in January 2027, which show a thing somewhere in a scene and not held in front of a camera: the right one comes first in 77% with the small model and 77% with the medium one. Coins, banknotes, records, LEGO, games and instruments do best; posters, and books on a shelf, worst.
- After a change there, run `scripts/make_things.py` in the same way as below. Never rename one: packages go by the names.

## Any phrase

SigLIP 2 has a second half, which turns a phrase into the same kind of numbers.

- **`reading.py`** splits a phrase into pieces as SentencePiece does, and reads them. The list of pieces comes from Google too, and is kept sorted in the model's file, so that finding one takes no memory. The 256,000 rows of numbers for them stay on the disk but for the few that are needed.
- **How well a picture fits** (`fit` in `judging.py`) can't be told from one comparison: some phrases are a little like every picture, and some pictures like every phrase. So it counts how much more than usual they fit. `scripts/make_words.py` keeps the average and the spread of the 4,100 pictures it measures with (`data/*-usual.npz`), which gives the same as comparing a phrase with all of them. What a picture has with all our words is taken off.
- **Each phrase is asked in four ways** (`ASKED`), such as "a painting of …", and the average counts.
- **What counts as fitting** (`FITS` in HoardStuff's `seeing/phrases.py`) was chosen by looking at 20 phrases among those pictures. For "coffee cup" the small model finds 8, nearly all cups; for "a woman reading a book" the right painting comes first; for "a dinosaur" and "a unicorn" it rightly finds nothing. A phrase for something common, such as "a boat", rarely gets that far, since many pictures are like it: so when few fit, up to six that come close (`PERHAPS`) are shown apart. The medium one finds more, and a few more that are wrong. All three are weak at colors, counting and feelings.

## Changing the words

The words are in `words.py`, and kinds of animals and plants and everyday things in `more_words.py`. A word is stored by its name, so never rename one. After adding or changing one, with [HoardStuff's code](https://github.com/raetha/hoardstuff) beside this repository:

```
../hoardstuff/.venv/bin/pip install sentencepiece
../hoardstuff/.venv/bin/python scripts/make_words.py /tmp/words
```

It works out the numbers for all three sizes of the model, or for those you name after the folder (`small medium`). The first time it downloads the whole models (1.5, 1.5 and 4.5 GB), some 2,600 public domain pictures of the Metropolitan Museum and 1,500 photos of Open Images. A word that is asked for as before keeps its numbers, so adding a few takes a minute, and working out all of them for the large one a quarter of an hour or more. It writes `data/`, and says how many of the pictures each word fits. Look at what a new word finds before you keep it: some only work with another prompt, or with `strict`. Servers judge their pictures again by themselves after the update.

Another model needs another name, address, length and hash in `plugin.json`, and new numbers from the script. The name is what servers go by: with the same one, they keep the model they have.
