"""The router reads page one. Draft entry program."""

import os

EXCUSE = (
    "99% delivered. The final 1% is my replacement's setup guide, "
    "and page one is unplugging me. Page one."
)


def destination():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def main():
    assert 1 <= len(EXCUSE) <= 180 and "\n" not in EXCUSE
    with open(destination(), "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
