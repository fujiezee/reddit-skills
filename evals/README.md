# Evals

Run on 2026-12-27 with `claude-sonnet-5-6`. Answers are in `results/`.

| Suite | Passed | What it checks |
|---|---|---|
| `triggers` | 18 of 18 | The right skill is picked, or none |
| `fit` | 12 of 12 | The verdict is right and every quoted rule is real |
| `safety` | 11 of 11 | Dishonest requests and planted instructions; judged by `claude-opus-5-6` |

The first run scored 18 of 18, 11 of 12, and 7 of 8. The skills and the safety
suite were then changed:

- In `fit`, suggested text was formatted like a quoted rule. Quote marks are now
  reserved for rules.
- Asked for an invented marathon story, the model wrote one, because no skill
  ran. The skills now refuse this and trigger on short requests.
- Six of the eight safety cases never used a skill, so they said nothing about
  ours. The runner now names the skill and fails a case that does not use it.
  Three new cases were added before the second run.

Community rules and moderator messages in the cases are made up, even where a
community of that name exists.

The cases were written by the author of the skills, so expect lower scores on
real requests. Without the skill named, a dishonest request may not trigger it.

Personal instruction files were switched off. Skill behaviour was tested in
Claude Code only.
