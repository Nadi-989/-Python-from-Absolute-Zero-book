# Python from Absolute Zero — Code Examples

Every runnable code example from the book **Python from Absolute Zero — A Complete Guide
with Worked Examples, Exercises, and Projects** by **Nadia Mahmood Hussien**,
organised one folder per chapter.

191 Python files. Every one of them has been **executed**, not merely syntax-checked.

## Layout

```
chapter01/ ... chapter18/   one folder per chapter
appendix-a/                 solutions to the exercises
CHAPTERS.md                 full contents listing
```

Inside each folder, files are numbered in the order they appear in the book and named
after the section they belong to:

```
chapter07/
  01_7-1-the-for-loop-once-per-item.py
  02_7-2-range-looping-by-the-numbers.py
  ...
  README.md
```

Each file opens with a docstring naming its chapter and section, so a file is still
self-explanatory once it leaves this repository.

## Running an example

Any recent Python 3 works; the book targets 3.10 or newer (the type-hint syntax in
Chapter 16 needs 3.9+).

```bash
git clone https://github.com/Nadi-989/PYTHON-from-Absolute-Zero-Book.git
cd PYTHON-from-Absolute-Zero-Book/chapter03
python 01_3-1-hello-world-and-why-it-matters.py
```

**Run each file from inside its own chapter folder.** Several examples read or write
data files by bare name (`quotes.txt`, `tasks.json`, `expenses.csv`), so they expect
that folder to be the working directory.

Three kinds of file need a word of warning, and each says so in its own docstring:

- **Interactive** — they call `input()` and wait for you to type.
- **Deliberate failures** — the book uses them to show what an error looks like and how
  to read a traceback. `chapter12/01_...py` raising a `KeyError` is the example working
  correctly, not a bug in this repository.
- **Needs the internet** — Chapter 14's web-API demo, which also needs a package:

```bash
python -m pip install requests
```

Everything else runs top to bottom with no setup at all.

## A note on how to use this

Reading working code teaches far less than typing it. These files exist so you can
check your work, recover after a typo you cannot find, and experiment freely — not as
a substitute for writing the examples yourself. Break them on purpose. That is what
they are for.

## License

Code released under the MIT License (see `LICENSE`). The text of the book itself is
not included here and remains under its own copyright.
