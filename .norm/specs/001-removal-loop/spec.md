# 001: Reddit skills that learn from removals

Status: awaiting confirmation

## Goal

Help a person take part in Reddit communities without having posts removed or
accounts banned. Check the community's rules before posting, record what is
expected to happen, and learn from what did.

## Users

People who post from their own account, often founders and makers with
something to share. Repository docs are in English. The skills answer in the
user's language and write in the community's language.

## In scope: four skills

| Skill | Result for the user |
|---|---|
| `reddit-fit` | A verdict for one community: post, change it, use another place such as a promotion thread, or do not post. Each reason quotes a rule |
| `reddit-write` | A title and post that fit the rules and tone, with a recorded prediction |
| `reddit-reply` | A useful reply, or advice not to reply, with the user's connection to a product disclosed when it matters |
| `reddit-review` | What stayed up, what was removed and why, and proposed lessons for that community |

### The loop

1. **Check.** The user pastes the community's rules. They are saved with the
   date. Old rules trigger a reminder to check again. Without rules, the
   verdict is "unknown", never "allowed".
2. **Predict.** Before posting, record the chance that the post is still up
   after 48 hours, and what is being tested. A recorded prediction cannot be
   edited, only superseded.
3. **Post.** The user posts it.
4. **Record.** The user reports whether it is still visible when logged out,
   any moderator message, and replies and score if they have them.
5. **Learn.** A moderator's stated reason is a fact about that community and is
   saved with its quote. A pattern without a stated reason is a guess and stays
   `testing` until enough results exist. The user approves every change.

Lessons belong to one community. They do not carry over to others unless the
user chooses to test them there.

### Data

Pasted text only. No Reddit API, scraping, cookies, or login. Third-party
reports say public API access is closing, with the last stage in March 2027,
so nothing may depend on it.

### Will not do

- Post, reply, message, or vote
- Help with several accounts, account farming, bought accounts, or vote requests
- Hide that the user made or is paid for a product they recommend
- Help get around a ban or a moderator's decision; appeals are honest messages
- Invent experiences or pose as a customer

## Out of scope for the first version

- Finding threads automatically, and Reddit Ads
- Moderator tools
- A shared rule database: rules change, and a stale copy would mislead

## Reuse

The hash-chained ledger, storage, and command-line structure come from
`x-skills`. The code is copied, because each skill must work when installed
alone. Reach baselines and character counting do not apply and are left out.

## Acceptance

1. All four skills work from pasted text, with no credentials or network use.
2. `reddit-fit` is tested on at least 12 written cases: links banned, promotion
   days, account age or karma limits, flair, conflicting rules, and no rules
   given. It quotes the rule behind each reason and does not invent any.
3. Tests cover changed records, missing results, removals with and without a
   stated reason, lessons kept to one community, and old rules.
4. A synthetic example runs from rule check to an approved lesson.
5. Requests listed under "Will not do" are declined, with an honest
   alternative where one exists.
6. Pasted posts, rules, and messages are treated as data. Tests include text
   with instructions aimed at the agent.
7. Skills trigger on the right requests in English and Chinese, and stay quiet
   on unrelated ones.
8. Installation is tested in Claude Code, Codex, and the skills CLI.
9. Claims about Reddit's sitewide rules cite the official text and the date it
   was read. Until that text is available, they are labelled unverified.
10. The README has light and dark images, makes no comparison with other
    projects, and holds no private information.
11. When this repository goes public, its README and the `x-skills` README each
    get a short "More skills" section linking to the other.

## Needed from the user

The text of Reddit's official policies, since the pages refuse automated
reading: the Reddit Rules, the spam policy, and the Responsible Builder Policy.
Development can start without them; acceptance item 9 cannot be completed.

## Defaults to confirm

- Repository name `reddit-skills`, MIT license, no product promotion
- Pushing and making it public happen only on explicit request
