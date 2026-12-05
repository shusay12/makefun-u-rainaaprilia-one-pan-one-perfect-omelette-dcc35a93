"""One Pan, One Perfect Omelette — make.fun entry program.

Writes one complete omelette recipe as plain text to /output/entry.txt
(or $MAKEFUN_OUTPUT when set). Python 3 stdlib only, deterministic:
the same entry is written on every run.

Gate (per the kit's RULES.txt): the entry must be UTF-8 text of
1 to 1000 characters and not only white space. validate() enforces it
before anything is written.
"""

import os

ENTRY = (
    "The Perfect Omelette \u2014 One Pan, Serves 1\n"
    "3 large eggs \u00b7 1 tbsp cold water \u00b7 1/4 tsp fine salt \u00b7 pinch black pepper "
    "\u00b7 1 tbsp unsalted butter \u00b7 2 tbsp grated nutty Gruy\u00e8re \u00b7 1 tbsp chopped chives\n"
    "1. Whisk eggs, water, salt and pepper 20 seconds, just until blended, no foam.\n"
    "2. Melt butter in a 20 cm non-stick pan over medium heat, 1 minute, until foaming, not brown.\n"
    "3. Pour in eggs; stir slowly with a spatula 20 seconds, then leave 30 seconds to set.\n"
    "4. Scatter Gruy\u00e8re and chives on one half; fold the other half over and slide onto "
    "a warm plate, glossy side up, and serve at once.\n"
    "Variations: (1) Mushroom & Swiss \u2014 saut\u00e9 4 sliced mushrooms 2 minutes first, "
    "swap in Swiss. (2) Smoked salmon & dill \u2014 add 30 g salmon and 1 tsp dill with the cheese.\n"
    "Tips: (1) Cold water turns to steam and keeps it fluffy. (2) Take it off the heat while "
    "the top is still glossy \u2014 it finishes on the plate. (3) Golden, never brown: about "
    "90 seconds in the pan, or it turns rubbery."
)

MIN_CHARS = 1
MAX_CHARS = 1000


def _check_type_and_length(text):
    """Entry must be text whose character count is inside the gate."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            "entry is %d characters, outside the 1-1000 gate" % len(text)
        )


def _check_nonblank_and_utf8(text):
    """Entry must not be only white space and must encode as UTF-8."""
    if not text.strip():
        raise ValueError("entry must not be only white space")
    text.encode("utf-8")  # must be encodable UTF-8


def validate(text):
    """Enforce the kit gate: 1-1000 UTF-8 chars, not only white space."""
    _check_type_and_length(text)
    _check_nonblank_and_utf8(text)
    return text


def verify_written(output_path, expected_bytes):
    """Re-read the written file and compare its bytes to the entry bytes.

    Raises ValueError if the bytes on disk differ from the intended entry,
    so a truncated or corrupted write fails loudly instead of silently
    submitting the wrong text.
    """
    with open(output_path, "rb") as f:
        actual_bytes = f.read()
    if actual_bytes != expected_bytes:
        raise ValueError(
            "written file mismatch: %d bytes on disk, expected %d bytes"
            % (len(actual_bytes), len(expected_bytes))
        )


def main():
    output_path = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    text = validate(ENTRY)
    expected_bytes = text.encode("utf-8")
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    verify_written(output_path, expected_bytes)
    print("wrote %s (%d chars, %d bytes)"
          % (output_path, len(text), len(expected_bytes)))


if __name__ == "__main__":
    main()
