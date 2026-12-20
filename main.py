#!/usr/bin/env python3
"""Wi-Fi dies, one sentence: the funny backup plan, at most 240 characters.

One sentence only, no links, no account names, no personal details and no
file references, per the task. The plan escalates through three specific
images -- apologising to the router, its candlelit funeral, and houseplants
taught to gossip -- so the joke lands on a surprising idea rather than a
shrug about being bored, and ends on the word the outage took away:
transmitting.
"""

import os

ENTRY = (
    "When the Wi-Fi dies completely, I apologize to the router like a "
    "coworker I ghosted, give it a candlelit funeral, and teach the "
    "houseplants to gossip until something in this house transmits again."
)

MAX_CHARS = 240  # gate: UTF-8 text of 1 to 240 characters, not only whitespace


def main() -> None:
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, limit {MAX_CHARS}"
    # One sentence: a single terminal full stop, and no other sentence enders.
    assert ENTRY.endswith("."), "the sentence should end with a full stop"
    assert ENTRY.count(".") == 1, "entry must be exactly one sentence"
    assert "!" not in ENTRY and "?" not in ENTRY, "entry must be exactly one sentence"
    assert "http" not in ENTRY and "@" not in ENTRY, "no links or account names allowed"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)

    with open("/output/entry.txt", encoding="utf-8") as fh:
        written = fh.read()
    assert written == ENTRY, "read-back does not match the entry text"
    assert "\n" not in written, "written entry must stay one line"
    assert 1 <= len(written) <= MAX_CHARS, f"gate: {len(written)} chars, limit {MAX_CHARS}"

    print(f"Wrote /output/entry.txt ({len(written)}/{MAX_CHARS} chars): {written}")


if __name__ == "__main__":
    main()
