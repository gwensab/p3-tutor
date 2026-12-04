# Review record: lesson 0001 (O3, context and memory)

Number of reviews: 2. Both returned REVISE. The fixes from the second review were not reviewed again.

## Review 1

| Finding | What was done |
|---|---|
| Token figure reversed (3.5 characters applies to earlier models) | Confirmed against the glossary and corrected. |
| Saved memory built into `system` but never passed to the model | Added the `call_model(system, ...)` line. |
| Example context had no student id for `check_training` | Added the signed-in id to the system prompt. |
| Figure 4 caption said only the last box costs context | Rewrote the caption. |
| Forum link pointed at page 3 of a list | Linked the category page, after checking that it loads. |
| Section 1 check: right option stood out | Made the options parallel. |
| Section 3 check: wording gave the answer away | Gave all options the same form. |
| "Apply it" questions in sections 2 and 5 were not new cases | Replaced both and added why tempting fixes fail. |
| Sections 2 and 3 gave the rule before the example | Moved the examples first. |
| "Index" not defined | Defined at first use. |

## Review 2

| Finding | What was done |
|---|---|
| Figure 3 "gone when it ends" conflicted with resumable threads | Changed to "gone unless saved" and related "session" to "thread". |
| "Compaction" defined two ways in section 3 | Compaction is now the umbrella term; the table row is "Summarizing". |
| Figure 1 showed tool results apart from messages | Merged into one box. |
| Section 1 check stem gave the answer away | New stem describing what the call holds, with new options. |
| "API" used before it was defined | Defined at first use. |
| "Chunk" used before it was defined | Defined before Figure 4. |
| Worked example's questions missed "later sessions" | Added the question and how answers map to a home. |
| Token paragraph hard to read | Split into bullets with a rough estimate of about 3 characters per token, labelled as rounded from one provider's figures. |

## Not verified

- The word count was not measured by script; the second reviewer estimated about 4,200 visible words.
- The page was not opened in a browser, so figure layout and the answer buttons were not tested.
