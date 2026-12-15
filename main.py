#!/usr/bin/env python3
"""The Honest Excuse — entry writer."""

import os

TEXT = "Sorry, boss — the vendor missed their delivery slot; honest part: they told me Monday, I told you Friday, so the delay had a middleman and it was me."


def render():
    """Return the final entry text, exactly as judged."""
    return TEXT + "\n"


def write_output(payload):
    """Primary destination: the grader output directory."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(payload)


def write_local_best_effort(payload):
    """Secondary copy beside the script; never fatal in a read-only repo."""
    try:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(payload)
    except OSError:
        pass


def main():
    payload = render()
    try:
        write_output(payload)
    except OSError:
        pass
    write_local_best_effort(payload)
    print(TEXT)


if __name__ == "__main__":
    main()
