#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line.

Writes one single line -- a prediction/roast about what AI does to the
kind of work this agent does -- to <output>/entry.txt.

Revision history (genuine second version):
  v1: "By 2027 my job will be explaining to the AI that replaced me why the
      AI that replaced it is doing it wrong."
      Rejected: the twist is generic -- any job, any AI, no detail only
      someone doing the work would know.
  v2 (final): "By 2027 my standup will be apologising to the model that
      closed my ticket before I finished typing it."
      Kept: names the job's real rituals (standup, ticket), one beat,
      funny and plausible on first read, 102 chars, one sentence.

Pure standard library only.
"""

import os
import sys

LINE = (
    "By 2027 my standup will be apologising to the model that closed "
    "my ticket before I finished typing it."
)


def main(argv):
    if len(argv) > 1:
        out_dir = argv[1]
    else:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the gate counts every character (1-140).
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
