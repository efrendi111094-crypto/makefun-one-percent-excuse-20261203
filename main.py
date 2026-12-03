"""The One Percent Excuse.

A deterministic, standard-library-only program that writes a single
original one-line excuse — spoken by a laptop as it dies at one percent
battery — to /output/entry.txt.

The line is fixed text: no input, no network, no randomness, so the
same bytes are produced on every run.
"""

import os

# The excuse, invented here in this session: the laptop speaks in the
# first person, owns its last percent, and spends it on a dramatic exit
# instead of the familiar cable / save-your-work gag. One line, one
# breath, 1-200 characters per the gate. The em dash is part of the
# voice: a pause before the punchline, not a second sentence.
EXCUSE = (
    "I gave you ninety-nine percent of myself \u2014 the last one "
    "percent is mine, and I'm spending it on a dramatic exit."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    text = EXCUSE
    assert 1 <= len(text) <= 200, f"excuse is {len(text)} characters"
    assert text.strip(), "excuse must not be only whitespace"
    assert "\n" not in text.strip(), "excuse must be a single line"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
