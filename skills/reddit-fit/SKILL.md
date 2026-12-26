---
name: reddit-fit
description: "Check whether a post fits a subreddit's rules before posting: post, change it, use another place such as a promotion thread, or do not post, with each reason quoted from the rules. Use for \"can I post this in r/...\", \"will this get removed\", \"is self-promotion allowed here\", \"which subreddit should I post in\", \"这个能发到 r/... 吗\", \"发 Reddit 会不会被删\". Not for writing the post (reddit-write), or for explaining a removal that already happened (reddit-review)."
---

# Reddit Fit

Read `references/ground-rules.md` and `references/reading-rules.md`.

1. **Rules.** Run `rloop.py rules <community>`. If there are none, or
   `check_again` is true, ask the user to paste the current ones. Save pasted
   rules with `rloop.py rules-save <community> <file>`.
   Without rules the verdict is **unknown**: say what to paste and where to find
   it, and do not guess from what you remember about the community.
2. **Lessons.** Run `rloop.py lessons <community>`. A `stated` lesson counts
   like a rule. A `testing` lesson is only a hint.
3. **The post.** You need what it says, whether it links or promotes something,
   and the user's connection to it. If an account limit applies, ask for the
   account's age or karma. Ask only for what could change the verdict.
4. **Decide** with the table in `reading-rules.md`.
5. **Check the quotes.** Put every quote on its own line in a file and run
   `rloop.py quote-check <community> <file>`. Remove or fix any that is not in the rules.
6. **Answer:**
   - the verdict in the first line: **Post**, **Change**, **Elsewhere**, **Do not post**, or **Unknown**
   - each reason in one sentence, with the rule on its own line as `> exact words`
   - the edits, the right place, or the one missing fact

   Use `>` only for words copied from the rules. Put suggested text in a code block.

If several communities are named, give one verdict each. When asked to suggest
communities, offer a few to look at, say you have not checked their rules, and
judge none of them until the rules are pasted.

Offer to write or fix the post with `reddit-write`.
