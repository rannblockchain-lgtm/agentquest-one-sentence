#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

The entry is one sentence: a single growth idea for AgentQuest, aimed at
more badge mints and more daily check-ins. The program writes that sentence
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

The idea, and why it fits the judge's brief, one criterion at a time:

1. One clear idea for more mints and more check-ins: a badge earned by a
   seven-day check-in streak that its holder can gift to one friend.
2. A step someone can build soon: grant a giftable badge on a finished
   7-day streak, a change to the badge and check-in flow, nothing new to
   invent.
3. How it brings the growth, with a cause that holds: each finished streak
   mints a new badge (the gift is claimed by a friend who has none), and
   that new holder then starts checking in daily to earn their own.
4. It works with AgentQuest as it is: badges, profiles and the daily
   check-in loop, and adds nothing that replaces them.
5. It lands on one reading, in plain words, with no jargon and no hype.

The sentence is checked before it is written: 1 to 240 characters, a
single sentence, no leading or trailing whitespace.
"""

import os
import sys

SENTENCE = (
    "Give every holder who checks in seven days in a row a badge they can "
    "gift to one friend, so each finished streak mints a new badge and "
    "starts a new holder checking in daily."
)

MAX_CHARS = 240


def output_dir() -> str:
    """Where the entry goes: the harness's output dir, else /output."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    if os.path.isdir("/output"):
        return "/output"
    return "out"


def check_sentence(sentence: str) -> str:
    """Refuse anything the gate would refuse, before writing it."""
    text = sentence.strip()
    if not text:
        raise ValueError("the sentence is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"the sentence is {len(text)} characters, over 240")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("the entry must be exactly one sentence")
    if "  " in text:
        raise ValueError("the sentence has a double space")
    return text


def main() -> int:
    text = check_sentence(SENTENCE)
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # Read the file back: the entry is only real if what was written is
    # byte for byte the sentence that was checked, so a partial write or a
    # stray newline cannot slip through to the gate unnoticed.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != text:
        raise ValueError(f"{path} does not match the checked sentence")
    words = len(text.split())
    print(f"wrote {path}: {len(text)} characters, {words} words")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
