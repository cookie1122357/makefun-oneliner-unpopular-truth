"""One Sentence, One Unpopular Truth: the entry is a single sentence."""

import os

ENTRY = "Nobody is 'bad at texting' \u2014 replying late is just a polite way of saying you weren't important enough to interrupt your scrolling."
LIMIT = 200


def run():
    text = ENTRY.strip()
    assert text and len(text) <= LIMIT, "entry must be 1-%d chars, got %d" % (LIMIT, len(text))
    assert text.count(".") == 1 and text.endswith("."), "entry must be exactly one sentence"
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    run()
