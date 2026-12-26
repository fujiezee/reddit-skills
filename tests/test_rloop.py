import datetime as dt
import io
import json
import os
import re
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "shared" / "scripts"), str(ROOT / "tools")]
import rloop  # noqa: E402
import sync  # noqa: E402

T0 = dt.datetime(2026, 6, 1, 12, tzinfo=dt.timezone.utc)
HOUR = dt.timedelta(hours=1)
RULES = "1. No links to your own product.\n2. Promotion goes in the **Saturday** thread.\n3. Don't ask for votes."


class Loop(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.folder, self.clock, self.n = Path(self.tmp.name), T0, 0
        for p in (mock.patch.dict(os.environ, {"REDDIT_SKILLS_HOME": self.tmp.name}),
                  mock.patch.object(rloop, "now", lambda: self.clock)):
            p.start()
            self.addCleanup(p.stop)

    def run_(self, *args, ok=True, stdin="text"):
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err), mock.patch("sys.stdin", io.StringIO(stdin)):
            code = rloop.main([str(a) for a in args])
        self.assertEqual(code, 0 if ok else 2, err.getvalue() or out.getvalue())
        return json.loads(out.getvalue()) if ok else err.getvalue()

    def rules(self, name="r/SaaS", text=RULES):
        return self.run_("rules-save", name, "-", stdin=text)

    def predict(self, *extra, name="saas", up=0.7, ok=True):
        return self.run_("predict", name, "--text-file", "-", "--hypothesis", "h", "--up", up, *extra, ok=ok)

    def post(self, *extra, name="saas"):
        p = self.predict(*extra, name=name)["id"]
        self.n += 1
        self.clock += HOUR
        self.run_("posted", p, f"https://www.reddit.com/r/{name}/comments/a{self.n}/title/")
        return p

    def reason(self, text):
        f = self.folder / "reason.txt"
        f.write_text(text, encoding="utf-8")
        return f

    def test_no_rules_is_unknown(self):
        out = self.run_("rules", "r/saas")
        self.assertIsNone(out["rules"])
        self.assertIn("unknown", out["note"])
        self.assertIn("no rules", self.predict()["warning"])

    def test_old_rules_need_a_new_check(self):
        self.rules()
        self.assertFalse(self.run_("rules", "SaaS")["check_again"])
        self.clock += dt.timedelta(days=31)
        self.assertTrue(self.run_("rules", "saas")["check_again"])
        self.assertIn("31 days old", self.predict()["warning"])
        self.assertTrue(self.rules(text="1. New rule")["changed"])

    def test_quotes_must_be_in_the_rules(self):
        self.rules()
        out = self.run_("quote-check", "saas", "-", stdin="promotion goes in the Saturday thread\nDon\u2019t ask for votes\nNo AI posts")
        self.assertEqual([q["in_rules"] for q in out], [True, True, False])

    def test_changed_or_removed_entry_is_detected(self):
        self.rules(); self.predict()
        f = self.folder / "ledger.jsonl"
        good = f.read_text(encoding="utf-8")
        f.write_text(good.replace("0.7", "0.9"), encoding="utf-8")
        self.assertIn("was changed", self.run_("review", ok=False))
        f.write_text(good.splitlines(True)[1], encoding="utf-8")
        self.assertIn("was changed", self.run_("review", ok=False))

    def test_supersede_only_before_posting(self):
        self.predict(); p = self.post("--supersedes", "P1")
        self.assertEqual([r["prediction"] for r in self.run_("review")["posts"]], ["P2"])
        self.predict("--supersedes", p, ok=False)

    def test_posted_checks(self):
        self.predict()
        link = "https://www.reddit.com/r/saas/comments/abc/title/"
        self.assertIn("before the prediction", self.run_("posted", "P1", link, "--at", "2026-05-01T00:00:00Z", ok=False))
        self.assertIn("future", self.run_("posted", "P1", link, "--at", "2027-01-01T00:00:00Z", ok=False))
        self.assertIn("link is in r/other", self.run_("posted", "P1", link.replace("saas", "other"), ok=False))
        for bad in ("https://www.reddit.com/r/saas/s/AbC", "https://evil.example/reddit.com/r/saas/comments/abc/"):
            self.assertIn("full Reddit link", self.run_("posted", "P1", bad, ok=False))
        self.run_("posted", "P1", link)
        self.predict()
        self.assertIn("another prediction", self.run_("posted", "P2", "https://old.reddit.com/r/SaaS/comments/abc", ok=False))

    def test_comment_links(self):
        self.assertEqual(rloop.parse_link("https://reddit.com/r/a_b/comments/x1/some_title/y2/?context=3"), ("a_b", "x1/y2"))

    def test_waiting_due_up(self):
        self.post()
        state = lambda: self.run_("review")["posts"][0]["result"]
        self.assertEqual(state(), "waiting")
        self.assertEqual(self.run_("check", "P1", "up")["result"], "waiting")
        self.clock += 48 * HOUR
        self.assertEqual(state(), "due")
        self.assertEqual(self.run_("check", "P1", "up", "--score", 12, "--replies", 3)["score"], 12)
        self.assertEqual(state(), "up")

    def test_removal_counts_at_any_time(self):
        self.post(); self.clock += HOUR
        out = self.run_("check", "P1", "removed", "--by", "moderator", "--reason-file", self.reason("Rule 1: no product links."))
        self.assertEqual((out["result"], out["reasons"][0]["by"]), ("removed", "moderator"))

    def test_later_removal_keeps_the_result(self):
        self.post(); self.clock += 49 * HOUR
        self.run_("check", "P1", "up"); self.clock += HOUR
        out = self.run_("check", "P1", "removed")
        self.assertEqual((out["result"], out["removed_later"]), ("up", True))

    def test_deleted_is_not_scored(self):
        self.post(); self.run_("check", "P1", "deleted")
        self.assertEqual(self.run_("review")["accuracy"], {"scored": 0})

    def test_stated_lesson_needs_a_real_quote_from_a_moderator(self):
        self.rules(); self.post()
        self.run_("check", "P1", "removed", "--by", "moderator", "--reason-file", self.reason("Please keep **pricing** questions to Mondays."))
        add = lambda q, s, **k: self.run_("lesson-add", "saas", "x", "--quote", q, "--source", s, "--approved", **k)
        self.assertEqual(add("pricing questions to Mondays", "P1")["status"], "stated")
        self.assertEqual(add("Don't ask for votes", "rules")["status"], "stated")
        self.assertIn("not in the saved rules", add("no pricing questions ever", "P1", ok=False))
        self.assertIn("not in the saved rules", add("**", "P1", ok=False))
        self.post()
        self.run_("check", "P2", "removed", "--by", "automod", "--reason-file", self.reason("Removed by filter"))
        add("Removed by filter", "P2", ok=False)

    def test_lessons_need_approval_and_stay_in_one_community(self):
        self.assertIn("--approved", self.run_("lesson-add", "saas", "x", ok=False))
        self.run_("lesson-add", "saas", "x", "--approved")
        self.assertEqual(self.run_("lessons", "startups"), [])
        self.assertIn("not a lesson for r/startups", self.predict("--lesson", "L1", name="startups", ok=False))

    def fill(self, lesson, outcomes):
        for up in outcomes:
            p = self.post(*(["--lesson", lesson] if lesson else []))
            self.clock += 49 * HOUR
            self.run_("check", p, "up" if up else "removed")

    def test_lesson_is_supported_only_against_other_posts(self):
        self.run_("lesson-add", "saas", "x", "--approved")
        self.fill("L1", [True] * 8)
        self.assertIsNone(self.run_("review")["lessons"][0]["proposal"])
        self.run_("lesson-set", "L1", "supported", "--approved", ok=False)
        self.fill(None, [False] * 8)
        self.fill("L1", [True] * 8)
        self.assertEqual(self.run_("review", "saas")["lessons"][0]["proposal"], "supported")
        self.run_("lesson-set", "L1", "supported", ok=False)
        self.run_("lesson-set", "L1", "supported", "--approved")
        self.assertEqual(self.run_("lessons", "saas")[0]["status"], "supported")

    def test_judge(self):
        rows = lambda ups, start=0: [{"posted_at": f"{start + i:03}", "result": "up" if u else "removed"} for i, u in enumerate(ups)]
        self.assertEqual(rloop.judge(rows([1] * 7, 50), rows([0] * 9))["next_check_at"], 8)
        self.assertEqual(rloop.judge(rows([0] * 8, 50), rows([1] * 9))["proposal"], "retired")
        self.assertEqual(rloop.judge(rows([1] * 24, 50), rows([1] * 9))["reason"], "no clear effect")
        # Comparison posts made after a checkpoint cannot change it.
        self.assertIsNone(rloop.judge(rows([1] * 8), rows([0] * 9, 50))["proposal"])

    def test_fisher(self):
        self.assertAlmostEqual(rloop.fisher(3, 3, 0, 3), 0.05)
        self.assertAlmostEqual(rloop.fisher(0, 3, 3, 3), 1)

    def test_accuracy(self):
        self.fill(None, [True, False])
        self.assertEqual(self.run_("review")["accuracy"],
                         {"scored": 2, "stayed_up": 1, "brier": 0.29, "same_guess_every_time": 0.25})


class Repository(unittest.TestCase):
    def test_no_network(self):
        text = (ROOT / "shared/scripts/rloop.py").read_text(encoding="utf-8")
        self.assertNotRegex(text, r"import (urllib|http|socket|requests|subprocess)")

    def test_shared_files_are_synced(self):
        with mock.patch.object(sys, "argv", ["sync", "--check"]), redirect_stdout(io.StringIO()):
            self.assertEqual(sync.main(), 0)

    def test_skill_files(self):
        for f in ROOT.glob("skills/*/SKILL.md"):
            text = f.read_text(encoding="utf-8")
            self.assertTrue(text.startswith(f"---\nname: {f.parent.name}\n"))
            self.assertLessEqual(len(re.search(r'description: "(.*)"\n', text)[1]), 1024)
            for ref in re.findall(r"references/[\w-]+\.md", text):
                self.assertTrue((f.parent / ref).exists(), f"{f}: {ref}")
            self.assertTrue((f.parent / "scripts/rloop.py").exists())

    def test_versions_match(self):
        read = lambda p: json.loads((ROOT / p).read_text(encoding="utf-8"))
        versions = {read(".claude-plugin/plugin.json")["version"], read(".codex-plugin/plugin.json")["version"],
                    read(".claude-plugin/marketplace.json")["plugins"][0]["version"]}
        self.assertEqual(len(versions), 1)


if __name__ == "__main__":
    unittest.main()
