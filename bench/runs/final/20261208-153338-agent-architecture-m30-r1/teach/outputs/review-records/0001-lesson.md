# Lesson 0001 review record

Reviews run: 2. Both returned REVISE. The fixes after review 2 were not reviewed again.

## Review 1

| Finding | Action |
|---|---|
| Whole-manual cost counted one call too many | Recomputed with two calls ($0.62 per question) |
| Prompt caching left out | Added notes in the cost and whole-manual passages |
| `save_note` fails without a `notes/` folder | Added `os.makedirs` |
| Misquote of "smallest possible set" | Restored the word |
| Limit behaviour stated as universal | Scoped the bullet, check stem and feedback to one provider |
| Safety rule in instructions reads as enforcement | Added that booking code must check the training record |
| Checks repeated the lesson's examples (s2, s4, s5, practice) | Replaced with new cases |
| s3 and s5 taught several ideas; no check on rot or compaction | Split both sections and added checks |
| "Prompt" undefined | Changed to "context" |
| Three-call setup not explained | Added that the program runs each lookup and calls the model again |

## Review 2

| Finding | Action |
|---|---|
| "Not real prices" is false | Now says prices vary by model |
| Wrong reason in the unattended-machine feedback | Fixed |
| Reply counted as part of context | Fixed |
| Figure 3 question never reaches the context | Added an arrow |
| Compaction check repeated the text and had uneven options | New case with even options |
| Context rot had no applied check | Added one |
| Just-in-time and hybrid: no example first, no definition boxes | Added both |
| Input totals unexplained | Showed the sums |
| Missing space | Fixed |
