"""Politeness insurance, renewed daily at the chat window."""

import os
from pathlib import Path

MANNERS = [
    "I say please to my AI assistant just in case it keeps a list;",
    "it says 'Of course!' like it definitely keeps a list.",
]


def renew_policy() -> str:
    # Premium: one "please", paid in advance, every single day.
    return " ".join(MANNERS)


def emit() -> None:
    folder = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    note = renew_policy()
    (folder / "entry.txt").write_text(f"{note}\n", encoding="utf-8")
    print(note)


emit()
