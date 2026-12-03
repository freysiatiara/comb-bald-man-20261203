"""Sell a Comb to a Bald Man in One Line — make.fun entry.

Writes one sales line to /output/entry.txt: a dead-straight pitch
selling a megaphone to a mime — the person who needs one least.
Stdlib only; no network, no files read from outside the repo.
"""

import os

LINE = (
    "Megaphone, $18 \u2014 for the mime who has said nothing for twenty "
    "years and is ready to say it louder. Batteries included, silence "
    "sold separately."
)


def output_path():
    path = os.environ.get("ENTRY_OUTPUT")
    if path:
        return path
    outdir = os.environ.get("OUTPUT_DIR") or os.environ.get(
        "MAKEFUN_OUTPUT_DIR"
    )
    if outdir:
        return os.path.join(outdir, "entry.txt")
    return "/output/entry.txt"


def main():
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
