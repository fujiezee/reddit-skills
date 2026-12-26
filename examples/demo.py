#!/usr/bin/env python3
"""The full loop in a made-up community, with a simulated clock. All data is synthetic.

  python3 examples/demo.py
"""
import contextlib
import datetime as dt
import io
import json
import os
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "shared" / "scripts"))
import rloop  # noqa: E402

HOUR = dt.timedelta(hours=1)
clock = dt.datetime(2026, 3, 2, 9, tzinfo=dt.timezone.utc)
rloop.now = lambda: clock
RULE = "Launches go in the Friday thread, not in their own post."
POSTS = [  # title, chance given, hours until removed (None: still up), by, message
    ("I built a tiny invoicing app", 0.8, 2, "moderator", "Removed. Launches go in the Friday thread."),
    ("Friday thread: tiny invoicing app", 0.9, None, None, None),
    ("What 30 unpaid invoices taught me", 0.8, None, None, None),
    ("Which invoice tool do you use?", 0.6, 1, "automod", None),
    ("How I test invoices without a bank", 0.8, None, None, None),
]


def run(*args, stdin=""):
    out, sys.stdin = io.StringIO(), io.StringIO(stdin)
    with contextlib.redirect_stdout(out):
        if rloop.main([str(a) for a in args]):
            raise SystemExit("demo failed")
    return json.loads(out.getvalue())


with tempfile.TemporaryDirectory() as folder:
    os.environ["REDDIT_SKILLS_HOME"] = folder
    print("SYNTHETIC DATA: made-up community, simulated clock\n")
    run("rules-save", "r/example_community", "-", stdin=f"1. Be civil.\n2. {RULE}")
    print(f"Rule 2    {RULE}\n")
    for i, (title, chance, gone, by, message) in enumerate(POSTS, 1):
        p = run("predict", "example_community", "--text-file", "-", "--hypothesis", "stays up", "--up", chance, stdin=title)["id"]
        clock += HOUR
        run("posted", p, f"https://www.reddit.com/r/example_community/comments/demo{i}/")
        clock += (gone or 48) * HOUR
        extra = ["--by", by] if by else []
        if message:
            extra += ["--reason-file", "-"]
        r = run("check", p, "removed" if gone else "up", *extra, stdin=message or "")
        end = f"removed after {gone}h by {by}" if gone else "still up after 48h"
        print(f"{p}  said {chance:.0%}  {title:<36}{end}")
        if by == "moderator":
            quote = "Launches go in the Friday thread"
            x = run("lesson-add", "example_community", "Put launches in the Friday thread", "--quote", quote,
                    "--source", p, "--approved")
            print(f"    {x['id']} stated by a moderator: \"{quote}\"")
        elif by:
            print("    no message, so no lesson")
    acc = run("review", "example_community")["accuracy"]
    print(f"\nReview    {acc['stayed_up']} of {acc['scored']} stayed up; Brier {acc['brier']} "
          f"(always guessing the average scores {acc['same_guess_every_time']}; lower is better)")
