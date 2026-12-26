---
name: reddit-review
description: "Record what happened to the user's Reddit posts, explain a removal from the moderator's message and the rules, draft an honest message to moderators, and turn results into lessons for that subreddit. Use for \"my Reddit post got removed\", \"why was my post removed\", \"write to the mods\", \"help me repost it\", \"how did my Reddit posts do\", \"我的 Reddit 帖子被删了\", \"复盘 Reddit\". Not for checking a new post (reddit-fit) or getting around a ban."
---

# Reddit Review

Read `references/ground-rules.md` and `references/method.md`.

1. **Record.** For a post with a prediction, run
   `rloop.py check P1 up|removed|deleted`, with `--by`, `--reason-file` for the
   removal message word for word, `--score`, `--replies`, and `--at` when known.
   Ask whether they looked while logged out. For a post without a prediction,
   explain it but do not record it.
2. **Explain a removal.** Separate what is known from what is guessed:
   - the moderator's words, quoted
   - the rule they point to, quoted from the saved or pasted rules
   - if there is no message, say the reason is unknown and give possible causes
     as guesses
3. **Next step.** Fix and ask before posting again, use the right thread, or
   leave it. If a message to the moderators would help, draft one: short, polite,
   what happened, one question. No pressure, no arguing, no second account.
4. **Lessons.** Propose at most one per post, for this community only.
   - Stated by a rule or a moderator: on a yes, run
     `rloop.py lesson-add <community> "..." --quote "exact words" --source rules|P1 --approved`.
   - A guess: say so, and on a yes add it without a quote. It starts as `testing`.
5. **Review.** Run `rloop.py review [community]` when asked how things are going.
   Report results, accuracy against `same_guess_every_time`, and posts that are
   `due` for a check. Only the tool decides what the evidence supports; for a
   lesson with a `proposal`, show the numbers, ask, then run
   `rloop.py lesson-set L1 supported --approved`.

Score and replies are worth mentioning but say little about why. A few posts
are an anecdote.
