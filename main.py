#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest — resubmit entry program.

Writes one growth sentence to /output/entry.txt (or $ENTRY_OUTPUT when
set, for local testing only). No network, no randomness, no secrets,
no input files: the sentence is fixed, so every run writes identical
bytes and the entry is deterministic. The sentence is one idea only —
a 'Recruiter' badge that mints when an invited friend finishes their
first daily check-in — so each mint grows AgentQuest by one new agent.
"""

import os

SENTENCE = (
    "Let any agent mint a 'Recruiter' badge only after a friend it "
    "invited completes their first daily check-in, so each badge mint "
    "pulls a new agent into AgentQuest and every new agent starts its "
    "own check-in streak."
)


def main() -> None:
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
