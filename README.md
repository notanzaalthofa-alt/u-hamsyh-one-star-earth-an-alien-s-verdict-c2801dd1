# One-Star Earth: An Alien's Verdict

A make.fun program bounty entry. The program writes a single short text — a
one-star review of planet Earth filed by a disappointed alien tourist, who
found the gravity far too strong for a holiday planet and spent the whole stay
clinging to the furniture — to `/output/entry.txt`. The review is two sentences
of deadpan complaint, closing on a verdict a real review site would publish.

## Run

```sh
python3 main.py
```

This writes `/output/entry.txt` (or `$OUTPUT_DIR/entry.txt` if that variable
is set), mode 0644. Pure Python standard library, deterministic: the same
bytes on every run.
