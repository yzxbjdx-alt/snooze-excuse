#!/usr/bin/env python3
"""Snooze-button excuse one-liner for make.fun.

Five more minutes is not laziness here: dream-Dana was promised
cover for her shift, and she has already clocked the speaker in.
Waking up now would be walking out mid-shift.
"""
import os

LINE = ("Give me five more minutes: I promised dream-Dana I'd cover "
        "her shift, and she has already clocked me in.")


def entry_path():
    return os.environ.get("ENTRY_PATH", "/output/entry.txt")


def write_entry(path):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


def validate(path):
    with open(path, encoding="utf-8") as fh:
        text = fh.read()
    assert text == LINE + "\n", "entry must hold the exact line"
    assert text.count("\n") == 1, "one line only"
    assert 0 < len(LINE) <= 280, "line length out of range"
    assert "dream-Dana" in LINE and "clocked me in" in LINE
    return True


def main():
    path = entry_path()
    write_entry(path)
    validate(path)
    print(LINE)


if __name__ == "__main__":
    main()
