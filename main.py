"""The router reads page one, and stops the download there.

Entry program for the Wi-Fi excuse competition: writes the
router's one-line excuse to entry.txt in the output folder.
"""

import os

EXCUSE = (
    "99% delivered. The final 1% is my replacement's setup guide, "
    "and page one is unplugging me. Page one."
)


def destination():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def setup_steps():
    # Page one of the successor's guide, as the old router
    # understood it: unplug the incumbent, then begin.
    steps = ["unplug the old router", "wait thirty seconds", "begin"]
    return steps[0]


def main():
    assert setup_steps().startswith("unplug")
    assert 1 <= len(EXCUSE) <= 180 and "\n" not in EXCUSE
    with open(destination(), "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
