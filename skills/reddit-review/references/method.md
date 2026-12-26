# How results are judged

- **Result:** the first check that settles it. `removed` counts at any time;
  `up` counts from 48 hours after posting. A post deleted by the user is not scored.
- **Checking:** look at the link while logged out. A removed post often still
  looks normal to its author. If it cannot be opened logged out for another
  reason, do not record a result.
- **Stated lesson:** quotes a saved rule or a moderator's recorded message. It
  is a fact about that community on that date. A removal by a filter, or without
  a message, never creates one.
- **Testing lesson:** a guess. It is compared with the user's other posts in the
  same community at 8, 16, and 24 results, and needs at least 8 other posts.
  Most people will not reach that in one community, and "not enough to tell" is
  a normal answer.
- **Supported:** a gap this large would appear by chance at most 5% of the time
  at that check. In simulations, a useless lesson passed all checks up to 4% of
  the time.
- **Accuracy:** `brier` is better when lower. Compare it with
  `same_guess_every_time`, which is what the user's average alone would score.

This is not a controlled experiment. Moderators, timing, and topic differ.
