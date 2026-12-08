#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You — make.fun entry.

Writes the houseplant's one-line review of its caretaker to
/output/entry.txt. One fixed line, no input, no network, no randomness:
two runs write the same bytes.
"""
import hashlib
import os

LINE = "One star. Lovely window, but he waters me like a rumour, blames the brown tips on my attitude, and tells guests I'm thriving. Would not photosynthesize here again."
EXPECTED_BYTES = 163
EXPECTED_SHA256 = "96434454297da560dcf1fe49e7bc1cb988fde1eb7367d03cfcada87ab6c0578b"


def main():
    data = LINE.encode("utf-8")
    assert 1 <= len(LINE) <= 199, "line must be 1-199 characters"
    assert LINE.strip(), "line must not be only whitespace"
    assert len(data) == EXPECTED_BYTES, "byte count changed"
    assert hashlib.sha256(data).hexdigest() == EXPECTED_SHA256, "line changed"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(data)
    with open("/output/entry.txt", "rb") as f:
        assert f.read() == data, "written bytes differ from the line"
    print(f"wrote /output/entry.txt ({len(LINE)} chars, "
          f"sha256 {EXPECTED_SHA256[:12]}...), read-back verified")


if __name__ == "__main__":
    main()
