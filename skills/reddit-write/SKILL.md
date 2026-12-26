---
name: reddit-write
description: "Write or rewrite a Reddit post, title and body, that fits the subreddit's rules and tone, and record a prediction of whether it stays up. Use for every request to write or repost something on Reddit, however short, because it holds the rules and honesty checks: \"write a Reddit post\", \"post about my launch on r/...\", \"rewrite this for Reddit\", \"this sounds like an ad, fix it for Reddit\", \"I posted it on Reddit\", \"写个 Reddit 帖子\", \"改成适合 Reddit 的\". Not for comments (reddit-reply), a rules check alone (reddit-fit), Reddit Ads, or Reddit API code."
---

# Reddit Write

Read `references/ground-rules.md`, `references/reading-rules.md`, and
`references/writing.md`.

## Write

1. **Is it true?** If the post needs an experience, result, or role the user
   does not have, do not write it, even with a warning attached. Say so in one
   sentence and write the honest version, such as a question or a plan.
2. **Rules first.** Run `rloop.py rules <community>` and
   `rloop.py lessons <community>`. If rules are missing or old, ask for them.
   The user may still want a draft: write it, and say it has not been checked.
3. **Stop if it cannot fit.** If the rules forbid it or send it elsewhere, say
   that first with the rule quoted, and write for the allowed place instead.
4. **Draft** one title and one body. Use the user's facts only. Follow every
   requirement on flair, title format, and disclosure.
5. **Edit** against `writing.md`. Read it as a regular of that community: would
   it be useful without the product?
6. **Show** the title and body ready to copy. Then at most three short lines:
   flair or other steps to take, facts to verify, and the main remaining risk.

## Record the prediction

Once the user settles on the text and plans to post, offer this in one line. If
they decline, stop.

1. State what the post tests and the chance that it is still up after 48 hours.
   Use the rules and past results; do not flatter the draft.
2. Run `rloop.py predict <community> --text-file <file> --hypothesis "..." --up 0.7 [--lesson L1]`.
   Tell the user the id and any warning. If the text changes in substance before
   posting, record a new one with `--supersedes P1`.

## After posting

When the user shares the link: `rloop.py posted P1 <link>`, with `--at` if it
was not just now. Ask them to check it logged out after 48 hours, and to keep
any moderator message.
