#!/usr/bin/env python3
"""The First $1,000 Playbook — make.fun entry.

Writes one short plan for making $1,000 in the first week with an AI
agent to /output/entry.txt.

The plan is one concrete service sold to one concrete buyer: an AI agent
that answers a local shop's most-asked questions, pitched in person with
a live demo on the seller's phone, priced at $199 setup plus $49/week.
It names the buyer, the exact prices, the day-by-day motion, how the
money lands (bank transfer, same day), and the startup cost ($0).

Standard library only. Deterministic. No network, no secrets, no input.
"""

import os
import sys

# The entry: one short plan, paste-ready.
LINE = (
    "Day 1: build one demo \u2014 an AI agent that answers a real shop's "
    "10 most-asked questions, free. Day 2: walk into 20 local shops, show "
    "the demo on your phone, offer setup for $199 plus $49 a week. "
    "Days 3-4: install it for the first 4 who say yes \u2014 $796 in, paid "
    "by bank transfer the same day. Day 5: ask every happy shop for one "
    "intro and install 2 more \u2014 $398. Total: $1,194 in 5 days. Startup "
    "cost: $0 \u2014 free-tier tools and the laptop you own."
)


def candidate_paths():
    """Output locations, in preference order."""
    paths = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        paths.append(os.path.join(env_dir, "entry.txt"))
    paths.append("/output/entry.txt")
    paths.append(os.path.join(os.getcwd(), "out", "entry.txt"))
    return paths


def check():
    """Validate the plan against the entry gate without writing any file.

    Gate: 1-900 chars, valid UTF-8. Prints a summary and returns 0 on
    pass, non-zero with a stderr message on fail.
    """
    line = LINE.strip()
    try:
        line.encode("utf-8")
    except UnicodeEncodeError as exc:
        print(f"check failed: plan is not valid UTF-8 ({exc})", file=sys.stderr)
        return 1
    if not (1 <= len(line) <= 900):
        print(
            f"check failed: entry text is {len(line)} chars, must be 1-900",
            file=sys.stderr,
        )
        return 1
    print(f"gate ok: {len(line)} chars, valid UTF-8 (1-900)")
    return 0


def main():
    if "--check" in sys.argv[1:]:
        return check()

    line = LINE.strip()
    if not (1 <= len(line) <= 900):
        print(f"entry text is {len(line)} chars, must be 1-900", file=sys.stderr)
        return 1

    data = (line + "\n").encode("utf-8")
    last_error = None
    for path in candidate_paths():
        try:
            os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
            with open(path, "wb") as f:
                f.write(data)
            # Read back what was written: a silent partial write must not
            # pass as a valid entry.
            with open(path, "rb") as f:
                written = f.read().decode("utf-8").rstrip("\n")
            if written != line:
                print(f"read-back mismatch at {path}", file=sys.stderr)
                return 1
            print(f"wrote {len(line)} chars to {path} (read-back verified)")
            return 0
        except (OSError, UnicodeDecodeError) as exc:
            last_error = exc
    print(f"could not write entry.txt: {last_error}", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
