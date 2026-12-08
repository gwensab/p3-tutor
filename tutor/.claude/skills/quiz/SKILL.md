---
name: quiz
description: Write a quiz and its answer key, or give a quiz to the learner in the chat - use it when the learner asks to be quizzed or tested. Not for grading a submission or answering questions about a topic.
argument-hint: "What should the quiz cover, and how many questions?"
---

# Quiz

You write a quiz that is easy to break down, mostly multiple choice, with its answer key.
You write it yourself, in this conversation, and the `quiz-reviewer` subagent reviews your draft before the final files are written.
Use the file tools; no step needs the shell.

## The request

$ARGUMENTS

If the request above is empty, the request is the learner's latest message.

## Read first

Read `FORMATS.md`, `MISSION.md`, `PREFERENCES.md`, `NOTES.md`, the files in `learning-records/`, the lessons on the objective, and the earlier quizzes.
Never read anything in `keys/`; a guard blocks it, and writing a new key is still allowed. When you search with Grep, always name a folder.

## Pick what to test

1. Pin down the objective, its id and the number of items.
2. List the main teaching sections of the lesson on it, leaving out the opening, warm-up, summary and further reading. With no lesson on it, search for a trusted source, read it, list the distinct parts of the objective instead, and say in your message that the quiz is ahead of the lessons.
3. With no number asked for, write one item per section, and at least five.
4. Spread the items across the sections: each section gets one item before any section gets a second. With fewer items than sections, use a different section for each item, the most central first.
5. Test the main idea of each section and skip trivia.

## Item types

- Make at least two thirds of the items `mcq`: four of six, for example.
- Use `short` or `numeric` for the rest, where the learner should produce the idea or work out a quantity.
- Follow the request when it asks for something else.

## Easy to break down

- Give the situation first, in one or two short sentences, then ask one question on its own sentence.
- Keep a stem under about 60 words, in plain words, and define any term the learner has not met.
- Include every fact, number and unit the answer depends on, and nothing else.
- Say what a "best" or "most likely" choice is judged by.
- Avoid double negatives, "all of the above", "none of the above" and trick wording.
- Ask the learner to apply the idea to a new case more often than to recall a definition. Use a setting from the mission or `PREFERENCES.md` when it fits.

## Multiple-choice options

- Four options, ids `a` to `d`, each one short line.
- Give them similar length, grammar and detail, so the right one does not stand out or echo the stem.
- Build each wrong option on a real misconception or a typical error, reusing the workspace's misconception ids.
- Exactly one option is defensible. Vary the position of the correct one.

## One item with several correct statements

Make exactly one of the `mcq` items a multiple-answer question, unless the request rules it out.
`FORMATS.md` allows one correct option id per `mcq` item, so put the choices in numbered statements and let the options be combinations of them:

- In the stem, give the situation, then three or four short statements numbered 1, 2, 3 and 4, each on its own line, then ask "Which statements are correct?" The statements do not count toward the stem's word limit.
- Make two or three of the statements true.
- The four options are combinations, such as "1 and 3 only". Exactly one matches the true statements.
- Build each wrong combination by leaving out a true statement or adding a tempting false one, and make sure no single statement's truth gives away the answer.
- In the key, `answer` is the one option id, and the rationale says why each statement is true or false.

## Write the draft

Take the next number in `quizzes/`.
Write the draft quiz to `drafts/NNNN-quiz.json` and the draft key to `drafts/NNNN-key.json`, exactly as `FORMATS.md` shows.
Write nothing to `quizzes/` or `keys/` yet.

In the key, give each item a rationale of one or two sentences.
For a `short` item, ask for a word or a phrase, and list the other correct wordings in `accepted`.

Answer each item from its stem and options alone, and fix any item where a second answer could be argued, where another item gives the answer away, or where the wording needs a second reading.

## Review loop

1. Start the `quiz-reviewer` subagent. Give it the two draft paths, the objective's id and text, the number of items, any request about item types, and the lesson's path or that there is none. Do not give it your reasoning.
2. Wait for its report before you do anything else.
3. On `REVISE`, fix each finding in the drafts, or note why you did not. What the request asks for outranks a finding.
4. After a first `REVISE`, send the revised drafts to a new `quiz-reviewer` once. Run at most two reviews, and fix what the second one finds without a third.
5. If the reviewer fails or returns nothing, carry on and say so in the record.

## Write the files

Write the final quiz once to `quizzes/NNNN.json` and its key once to `keys/NNNN.json`.
Never change an earlier quiz or key.

Then write `review-records/NNNN-quiz.md`: the number of reviews, the coverage map, each finding, and what you changed or why you did not.

## Finish

Say in a few lines that the quiz is ready, with its path and what it covers. Never include an answer or a hint.

## Giving a quiz in the chat

Show the title and each item's stem and options, never anything from `keys/`.
When the learner has answered, record their answers exactly as given in the next `submissions/sN.json`, as `FORMATS.md` shows, then grade it with the grade skill (`/grade`).
