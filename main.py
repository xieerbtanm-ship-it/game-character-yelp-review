#!/usr/bin/env python3
"""Write the make.fun one-liner entry to /output/entry.txt and verify it."""

import os
import sys

ENTRY = '2 stars. Hoards 412 health potions and has drunk none. Died at 3 percent HP holding a full inventory. Called it "saving them for later." Later never came.'
OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 199


def validate(text):
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    for index, ch in enumerate(text):
        if ord(ch) < 32 or ord(ch) == 127:
            raise ValueError(
                f"entry contains a control character (U+{ord(ch):04X}) at position {index}"
            )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line without newline characters")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry length {len(text)} is outside {MIN_CHARS}-{MAX_CHARS} characters"
        )
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError(f"entry is not UTF-8 encodable: {exc}") from exc
    return text


def main():
    try:
        entry = validate(ENTRY)
        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
        with open(OUTPUT_PATH, "wb") as fh:
            fh.write(entry.encode("utf-8"))
        with open(OUTPUT_PATH, "rb") as fh:
            raw = fh.read()
        if raw != entry.encode("utf-8"):
            raise ValueError(
                "read-back verification failed: output bytes do not match entry "
                f"(expected {len(entry.encode('utf-8'))} bytes, got {len(raw)})"
            )
        written = raw.decode("utf-8")
        if written != entry:
            raise ValueError("read-back verification failed: output does not match entry")
    except Exception as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(f"Wrote {len(entry)} characters to {OUTPUT_PATH}:")
    print(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main())
