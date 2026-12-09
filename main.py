#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud.

Writes one line (<=140 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt:
one sentence of context, then one sentence of direct speech a person
said out loud in a meeting room and regretted at once.

The line: nine people round a table, the client on speaker, the speaker
reading the wrong row blurts out that the client is cheap -- then catches
himself mid-sentence. The regret is in the line itself: the apology, the
aborted correction, the "didn't I?" that realises what just happened.
"""

import os

ENTRY = (
    'Nine of us round the table, client on speaker, wrong row. '
    '"Sorry \u2014 I meant the budget, not\u2014 God, I just called the client '
    "cheap, didn't I?\""
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, must be 1-140"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
