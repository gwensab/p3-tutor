# Reviews: c3-split

Your quick rounds while you split up the teach job, and then the major review of `c3-split`.
Add one subagent of the teach pipeline per round, so the run before it shows the lesson without it and the run after it shows the lesson with it.
The major review covers the lesson only, and its previous step is `c2-review`.
`reviews/README.md` says how to write each part.
A rating on every criterion and What the next step should fix make the major review complete; the lines under each rating, Live tries and Compared with the previous step are optional, and you may leave their markers as they are.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1

**Run:** bench/runs/c2-review/20261204-014505-agent-architecture-m30-r1

**My thoughts:**

It would be nice to have boxes containing important definitions so that they stand out and are easy to read. I like the amount of check your understanding questions. The lesson is a bit long and wordy though, we can shorten it a bit without loosing too much meaning. Also lets change the color scheme. I dont like the orange, can we change to blues and purples instead?

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/lesson-planner.md, tutor/.claude/skills/teach/SKILL.md, tutor/.claude/skills/teach/references/LESSONS.md, tutor/.claude/skills/teach/references/lesson-template.html, tutor/.claude/agents/lesson-reviewer.md
- Why: These thoughts ask for a shorter lesson with definitions that stand out; a lesson-planner budgets about 120 words per minute, picks a few strong examples and lists the key definitions, which the lesson now shows in definition boxes; the lesson colors also changed from orange to blues and purples, as asked.

### Round 2

**Run:**   bench/runs/_live/20261208-035106-agent-architecture-m30-r1, teach only

**My thoughts:**

We should make sure that every defenition either follows or preceeds a sentence that uses it, thats what makes a defenition useful. This doesnt happen for the first few defenititions in this runs' lesson but it does for some of the later ones. Leave alone the ones that make sense as they are but add relevant sentences to defenitions that are missing the use of the actual word. They should also be bolded in the texts. I like the terms that were defined though. The lesson is a good length and easier to read. The colors are also good. 

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/lesson-writer.md, tutor/.claude/skills/teach/SKILL.md, tutor/.claude/agents/lesson-reviewer.md
- Why: These thoughts ask for each definition to sit beside a sentence that uses its term in bold; a lesson-writer now writes the draft with that rule, keeping sentences that already work and adding the missing ones.

## Major review

**Run:**     bench/runs/c3-split/20261208-045142-agent-architecture-m30-r1

**Live tries:**

### Lesson

#### Technical correctness and facts

Rating: 5

#### Pedagogy

Rating: 5

#### Alignment with the learning goal

Rating: 5

#### Overall quality

Rating: 5

### Compared with the previous step

The flow of the lesson, defenitions, and check your understanding questions are all helpful. I like the way that this lesson teaches through examples too. 

### What the next step should fix

We need a guard to keep the tutor from reading the answer keys. Otherwise nothing else needs to be changed. I particularly like the way that definitions appear in the lesson: "Because it is stateless, Sam's earlier messages reach the model only if your program sends them again.
Definition
Stateless: the model's API keeps nothing from one request to the next by default."
