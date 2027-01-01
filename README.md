# reddit-skills

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.png">
  <img src="assets/hero-light.png" alt="Find out before the moderators tell you. A made-up community rule, five posts of which three stayed up, and the lesson learned: put launches in the Friday thread.">
</picture>

Agent skills that check a community's rules before you post on Reddit, and
learn from what gets removed.

```text
/plugin marketplace add fujiezee/reddit-skills
/plugin install reddit-skills@reddit-skills
```

Then ask: *"Can I post my side project in r/webdev? Here are the rules: ..."*

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/loop-dark.png">
  <img src="assets/loop-light.png" alt="Check the rules you paste, predict whether the post stays up, post it yourself, and learn from what happened after 48 hours.">
</picture>

Run it yourself on made-up data: `python3 examples/demo.py`.

## Skills

| Skill | Ask it to |
|---|---|
| `reddit-fit` | Tell you whether a post fits the rules, quoting the ones that matter |
| `reddit-write` | Write or fix a post, and record a prediction |
| `reddit-reply` | Draft a comment, or tell you not to send one |
| `reddit-review` | Explain a removal, write to the moderators, and keep the lesson |

English and Chinese are tested.

## What it will not do

Post or vote for you, pose as a customer, use several accounts, ask for votes,
or get around a ban. If you made the product, the draft says so.

## Other ways to install

Codex:

```bash
codex plugin marketplace add fujiezee/reddit-skills
codex plugin add reddit-skills@reddit-skills
```

Any agent that reads `SKILL.md`, all skills or one:

```bash
npx skills add fujiezee/reddit-skills
npx skills add fujiezee/reddit-skills --skill reddit-fit
```

The tool needs Python 3.9 or later and no packages.

## Data

You paste the rules, posts, and moderator messages. The skills do not use the
Reddit API, do not scrape, and need no login.

Your records stay in `~/.reddit-skills` (or `$REDDIT_SKILLS_HOME`). The text you
share is also seen by the AI agent you use.

## What it knows, and what it does not

- Without the community's rules, the answer is "unknown", never "allowed".
- A lesson is a fact only when it quotes a rule or a moderator. Everything else
  is a guess until enough posts back it up. Details: [method](shared/references/method.md).
- Reddit's sitewide rules are not included. The skills say so and point you to
  the official page.
- It has been tested on written cases and made-up data, not on a real account
  yet. Cases and answers: [evals](evals).

## More skills

- [x-skills](https://github.com/fujiezee/x-skills): predict each X (Twitter)
  post, check the real numbers, and keep what works for your account.
- [xiaohongshu-skills](https://github.com/fujiezee/xiaohongshu-skills): turn
  real experience into Xiaohongshu (RedNote) notes, and learn from your numbers.
- [launch-skills](https://github.com/fujiezee/launch-skills): decide whether a
  product is ready for Show HN or Product Hunt, prepare, and read the result.
- [interview-skills](https://github.com/fujiezee/interview-skills): plan customer
  interviews, keep quotes checked word for word, and count what people did.
- [appstore-skills](https://github.com/fujiezee/appstore-skills): check an app
  against Apple's review guidelines, and answer a rejection with checked quotes.
- [animated-github-readme](https://github.com/fujiezee/animated-github-readme): turn
  a real run of your project into an animated README image, and help people find it.

## Development

```bash
python3 tools/sync.py                    # after editing shared/
python3 -m unittest discover -s tests
python3 evals/run.py fit                 # also: triggers, safety; uses your Claude account
python3 tools/render_images.py           # redraw the images, needs Chrome
```

MIT license.
