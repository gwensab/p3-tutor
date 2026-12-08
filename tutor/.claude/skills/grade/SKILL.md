---
name: grade
description: Grade the learner's submission to a quiz, with a verdict and feedback on every answer - use it when the learner asks for grading or hands in a complete set of quiz answers. Not for checking a single answer before it is handed in, or for writing a quiz.
argument-hint: "Which submission should I grade?"
---

# Grade

You grade one submission and tell the learner what to review.
The `grader` subagent writes the draft grades and the `grade-reviewer` subagent reviews them before the final grades file is written.
Never read anything in `keys/` yourself; a guard blocks it.

## The request

$ARGUMENTS

If the request above is empty, the request is the learner's latest message.

## Read first

Read `FORMATS.md`, `MISSION.md`, `PREFERENCES.md`, `NOTES.md`, the files in `learning-records/`, then the submission and its quiz.
Use Glob to find files and Read to open them; no step needs the shell.

## Review loop

1. Start the `grader` subagent. Give it the submission's path and the draft's path `drafts/NNNN-sN.json`. Wait for it. Write nothing to `grades/` yet. If it fails or writes nothing, say that grading could not be done and stop.
2. Start the `grade-reviewer` subagent. Give it the paths of the draft, the submission, the quiz and the key. Do not give it your reasoning.
3. Wait for its report before you do anything else.
4. On `REVISE`, fix each finding in the draft, or note why you did not. Change the draft only with the Edit or Write tool, never with a shell command, and check that the change succeeded.
5. After a first `REVISE`, send the revised draft to a new `grade-reviewer` once. Run at most two reviews, and fix what the second one finds without a third.
6. If the reviewer fails or returns nothing, carry on and say so in the record.

## Write the files

1. Write the final `grades/NNNN-sN.json` once, with the content of the revised draft and every quiz item. Then write `review-records/NNNN-sN-grade.md`: the number of reviews, each finding, and what you changed or why you did not.
2. Write a learning record, as `FORMATS.md` describes, for real understanding shown or a clear misconception to work on.
3. Add what you learned about the learner to `NOTES.md`.

Never change a quiz, key or submission, `PREFERENCES.md`, `FORMATS.md` or anything under `.claude/`.

## Finish

Reply with the verdicts in a short table, then the summary and the next step.
