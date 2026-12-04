# Reviews: c2-review

Your quick rounds while you build the review loops on teach, quiz and grade, and then the major review of `c2-review`.
Add one reviewer subagent per round, so the run before it shows the output without it and the run after it shows the output with it.
The major review covers the lesson, the quiz and the feedback, and its previous step is `c1-skills`.
Say in it whether the problems your `c1-skills` review found are gone.
`reviews/README.md` says how to write each part.
A rating on every criterion and What the next step should fix make the major review complete; the lines under each rating, Live tries and Compared with the previous step are optional, and you may leave their markers as they are.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1

**Run:**   bench/runs/c1-skills/20261128-035839-agent-architecture-m30-r1

**My thoughts:**

We should focus on fixing the quiz topic distribution first. Instead of focusing only on the main topics, we should base one on each section of the lesson. The builder should add a quiz reviewer and have the quiz skill send its draft before writing the final quiz. 

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/quiz-reviewer.md, tutor/.claude/skills/quiz/SKILL.md
- Why: These thoughts ask for one question on each section of the lesson and a review of the draft; a quiz-reviewer checks coverage by section, along with difficulty, wording, writing and alignment, and the quiz skill now drafts in drafts/, revises over at most two reviews, writes the final quiz once and records the loop in review-records/.

### Round 2

**Run:** bench/runs/_live/20261128-052611-agent-architecture-m30-r1, an --only run of the quiz and grade-s1

**My thoughts:**

Correctly identifies and corrects questions that give away the answers to other questions. Each question covers a different section of the lesson. Would be nice to include one multiple choice question that has multiple correct answers.

**What changed:**

- Kind: modified skill
- Files: tutor/.claude/skills/quiz/SKILL.md, tutor/.claude/agents/quiz-reviewer.md
- Why: These thoughts ask for one multiple-choice question with several correct answers; the quiz skill now writes one item with numbered statements and combinations of them as options, because FORMATS.md allows only one correct option id, and the quiz-reviewer checks that item.

### Round 3

**Run:**   bench/runs/_live/20261204-004805-agent-architecture-m30-r1, an --only run of the quiz

**My thoughts:**

The questions have good coverage of the topic. They are clearly written and easy to understand. 

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/lesson-reviewer.md, tutor/.claude/skills/teach/SKILL.md
- Why: Asked for in chat after these thoughts, because the step needs a review loop on teach; a lesson-reviewer checks facts, pedagogy, alignment and overall quality separately, and the teach skill drafts in drafts/, revises over at most two reviews and records the loop in review-records/.

### Round 4

  **Run:**
  bench/runs/_live/20261204-011348-agent-architecture-m30-r1, an --only run of teach and grade-s1

  **My thoughts:**

  The feedback from grading is good, correct answers and wrong answers explanations are a good length. We could use more specific examples when explaining why answers are wrong. The lesson looks great. 

  **What changed:**

  - Kind: new subagent
  - Files: tutor/.claude/agents/grade-reviewer.md, tutor/.claude/skills/grade/SKILL.md
  - Why: These thoughts ask for more specific examples when explaining why answers are wrong, at about the same length; the grade skill now requires such an example in partial and wrong feedback, and a grade-reviewer checks the draft grades for it before the final file is written.

## Major review

**Run:** bench/runs/c2-review/20261204-014505-agent-architecture-m30-r1

**Live tries:**

TODO

### Lesson

#### Technical correctness and facts

Rating: 5

#### Pedagogy

Rating: 4

Important term definitions should be more highlighted on the lesson page.

#### Alignment with the learning goal

Rating: 5

#### Overall quality

Rating: 5

### Quiz

#### Difficulty

Rating: 4

Some questions are worded a bit confusingly which makes it harder to determine the right answer. especially the math one.

#### Coverage of the lesson's core

Rating: 5

#### Wording and possible misreadings

Rating: 4

questions 4 and 5 were worded in a way that was hard to understand.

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

### Compared with the previous step

The feedback improved the most, and the quiz is also better. the lesson is about the same but could use some more separation to make it easier to read.

### What the next step should fix

the next step should focus mostly on fixing the lesson to be more digestable, shorter with a few strong examples. the quiz and feedback are at a good place now.
