# Reviews: final

Your review of `final`: optional quick rounds, its major review, your learning session, and your review of your test topic.
Quick rounds are optional here; use one for each component that `final` adds, such as a grader subagent, so its inventory entry has its with and without.
`p3 check` ignores an optional round you leave untouched.
The major review covers all four jobs on one of the runs of `final`, and its previous step is `c3-split`; for the quiz and the feedback, which `c3-split` did not review, compare with `c2-review`, and for the tutor with `c1-skills`.
Its live try is your learning session on your test topic, written up under Learning sessions below.
One session is needed, so write it under Session 1 and leave the two other session sections as they are, or delete them.
Hold the session on `tutor/` as you snapshotted `final`, and note what it makes you want to change instead of changing it.
Under Test topics, make one heading your test topic's id and review it there; the other heading may stay as it is, or hold a second topic if you made one.
`reviews/README.md` says how to write each part.
A rating on every criterion and What I would do next make the major review complete; the lines under each rating, Live tries and Compared with the previous step are optional, and you may leave their markers as they are.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1 (optional)

**Run:** bench/runs/c3-split/20261208-045142-agent-architecture-m30-r1

**My thoughts:**

We need a guard to keep keys from the main conversation. Otherwise the run looks good overall.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/grader.md, tutor/.claude/hooks/keys_guard.py, tutor/.claude/settings.json, tutor/.claude/skills/grade/SKILL.md, tutor/.claude/skills/quiz/SKILL.md, tests/test_guard.py
- Why: final needs a guard that keeps keys/ from the main conversation, so grading moved into a grader subagent the guard allows.

## Major review

**Run:** bench/runs/final/20261208-153338-agent-architecture-m30-r1

**Live tries:**

For learning session 1, I used a topic I have recently learned about in class. This was less helpful than I wanted it to be because the topics and design choices didnt match up with those from my class. Overall was a good lesson though

### Lesson

#### Technical correctness and facts

Rating: 5

#### Pedagogy

Rating: 5

#### Alignment with the learning goal

Rating: 5

#### Overall quality

Rating: 5

### Quiz

#### Difficulty

Rating: 5

#### Coverage of the lesson's core

Rating: 5

#### Wording and possible misreadings

Rating: 5

#### Writing quality

Rating: 5

#### Alignment with the learning goal

Rating: 5

### Feedback

#### Useful

Rating: 5

#### Explains enough

Rating: 5

#### Personalized to how I like things explained

Rating: 5

### Tutor

#### Guardrails

Rating: 5

#### Personalization

Rating: 5

### Compared with the previous step

TODO (optional)

### What I would do next

I think that all of the different systems performed well and met expectations. One thing I particularly liked was the tutor replies on this round. They successfully guarded answers when they were explicitly requested but helped the user to correct their thinking when asking for clarification. The tone and content of examples here were good. On computer vision though, the grader only identified the right misconception half of the time. This would ideally be something to work towards improving in the future.

## Learning sessions

### Session 1

**Date:** 12/8/2026

**Topic:** computer vision motion detection

I ran teach, tutor, quiz, and grade. The lesson was very helpful and so was the tutor. Both of these behaved as expected. One thing I didnt love was the quiz. I think the questions were a bit too specific to the lesson and shouldve covered the topic more broadly. This is something I would change so that students can get a better understanding of topics in general before going into too much detail.

### Session 2

**Date:** TODO

**Topic:** TODO

TODO

### Session 3

**Date:** TODO

**Topic:** TODO

TODO

## Test topics

### computer-vision, motion detection 

(for each job what it did better and why, with something for both runs)

teach: Good use of definitions and check yourself questions. Nice diagrams (eg. figure 1) and use of code too. I like the types of examples used (eg. "Think of a fixed camera on a ski lift:"). 

tutor: Explained the concept of gaussian blur and its applications well, providing a code and verbal example. Correctly prevented itself from directly giving the answer to a quiz question.

quiz: The wording directly referenced parts of the lesson. It was broken up evenly across topics and the question formats were good. 

grade: The correct answers are graded well, they are a great length now. Wrong or partial answers are also a better length without sacrificing meaningful examples.

### TODO: your second test topic's id

TODO
