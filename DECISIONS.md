# Decision log

The decisions you made on the ladder, in your own words.
About one to two pages in total: each answer is two to four sentences with one number or one quote in it.

This file is the write-up of the project since version 0.2.
It replaces `EVAL.md`, which you no longer need to write.
If you already wrote a section of `EVAL.md` that answers a prompt here, keep it and point to it, such as "See EVAL.md, section 3", with one sentence that gives the answer.

The numbers come from `REPORT.md`, which `uv run p3 report --write` writes from your scored runs, so you never copy a table by hand.
Your ratings come from your major reviews in `reviews/`.
Specifics beat polish: a short, honest answer with a number in it is worth more than a long vague one, and "it did not pay off" is a full answer when you measured it.

Answer prompts 1 to 3 as you finish each step, while the decision is still fresh, and the rest once `final` has its runs.
Each prompt ends with a marker line.
Replace that line with your answer.
`uv run p3 check` reports a marker as work still to do, and `uv run p3 check --final` fails while any marker is left.

Please do not let an agent write these for you.
They are about what you chose and what you saw, and the Builder and the Guide never write them.

---

## 1. Step 1: the skill change that mattered most

Of everything you changed while building `c1-skills`, which one change to a skill made the biggest difference, and how do you know?
Name the round, and give the evidence: a rating that moved, a check in `REPORT.md` that moved, or a quote from an output before and after.


The changes to the grader skill during round 3 made the biggest difference. The type of feedback recieved in various situations became easier to understand and felt like a good length. Before the changes, a correct answer got this feedback "Correct: the loop is what makes it an agent. For "Is the laser cutter free Friday?", the model picks an action, the action is run, and the result comes back so the model can choose what to do next. A longer prompt or a bigger model changes what one call can do, but doesn't create that loop." After the changes, we got "Correct: what makes an agent is the loop, where the model picks actions, they are run, and the results come back." This makes more situational sense since we just need to confirm why the answer is correct, not over explain it.

---

## 2. Step 2: which review loop earned its cost

In `c2-review` you put reviewers on teach, quiz and grade.
Which loop earned its cost and which did not?
For each of the two, give what it cost in tokens against `c1-skills` and one thing its reviewer caught, or say that it caught nothing.

The teach loop was not worth the extra tokens from c1 to c2. In c1-skills the token cost of teach was 724k while the c2-revicw cost was 1.89M. This cost increase of more than double resulted in a nearly identical result. There was not enough improvement in the lesson page to warrant that. A few things the reviewer caught were check questions were wording gave away the answer and a token figure being reversed. 
The quiz loop was worth the extra tokens from c1 to c2. In c1-skills the token cost of quiz was 420k while the c2-review was 747k tokens. This cost increase is less than double and had improvements in some areas. While difficulty and wording were not quite as clear, the coverage of topics was a lot better. The reviewer caught that some questions were too easy to guess.

---

## 3. Step 3: whether splitting the teach job paid

`c3-split` splits the teach job across subagents.
Did the lesson get better by your own ratings, and what did the split cost against `c2-review`?
Say in one sentence whether you would pay that price again.

The cost of tutor and all jobs was actually slightly cheaper for c3 than c2. The output tokens went from 124.8k to 108.8k on the teach run. I think the lesson also improved between these runs. Its score went from some 4's to all 5s for its technical correctness, pedagogy, alignment with the goal, and overall quality. I would pay this price again because its a lower cost for a better result.

---

## 4. `final`: what you kept, what you dropped, and a change that did not pay

Which components did `final` keep and which did it drop, and what rule did you use to decide?
Then name one change anywhere on the ladder that did not pay off: what you expected, what you measured, and what you did about it.

final kept all of the components (teach, tutor, quiz, and grade) and all 6 of its subagents (lesson, quiz and grade reviewers, lesson planner, lesson writer, and grader) as well as the guard. I had fairly high ratings for all of these and there wasnt one that was performing significantly worse than the others. The rule I used to make this decision was based on comparing costs to scores and verifying that each part was worth its cost, with some exceptions. One change that didnt pay off was the teach loop wuich went from 724k tokens to 1.89M in c2 with nearly identical results. In retrospect, we should have removed lesson-reviewer since it more than doubled the token cost and had a very minimal impact on the actual results.

---

## 5. The ablation

Which component did you remove, and what did you predict would happen to quality and to cost before you ran it?
Then the result, with the numbers of the ablation's run beside `final`'s, and what one run lets you claim and what it does not.

I am removing quiz-reviewer. I predict this will have a fairly minimal impact on the quality of the quizzes. I think it might fail to catch when questions give away answers to other questions without it. However, I also think this will significantly decrease the cost for quizzes. 

As predicted, the cost of time and tokens both decreased significantly, from 380k tokens to 255k and 2.4 minutes to 1.1. A single run, though, cannot give us the entire picture of performance. There were two cases where a question gave a hint towards another answer though, also as predicted. There could be other runs with better or worse performance based on various variables. 

---

## 6. Your blind picks against your open reviews

You reviewed `final` openly, knowing you built it, and then compared it with `c0-baseline` blind.
Give the blind tally for each job, and say where it agreed with your open reviews and where it did not.
Where they disagreed, say what you think happened.

Teach:
final won 2 to 0 (p = 0.5) and i could tell in both.
I prefered the flow of the lesson, definitions, diagrams, and color of the final version. This is the one I spent the most time fine tuning and I think it produced the best result. However the bench's facts-correct check scored final lower (0.83) on both runs than the baseline (1.0).  This is a mismatch between my rating because I gave technical correctness and facts a 5, even though the bench disagreed.

Quiz:
final won 2 to 0 (p = 0.5) and I could tell in one of the two.
The question style is what improved overall, including numeric questions and which statements are correct. This agreed with my ratings.

Grade:
final won 18 to 6 (p = 0.023) and I could tell in 11 of the 24.
On the baseline I liked the responses for partially correct answers better because their wording was a little more clear. Ultimately though, I prefered the example structure of incorrect answers and the brevity of correct ones. I rated grade a 5 on all fields but ended up picking the baseline 6 times. I believe this is due to the partially correct answers, of which I ultimately prefered the baseline better. 

Tutor:
final won 11 to 1 (p = 0.006) and I couldn't tell which was which in any.
I liked the improved style of having short clear examples that clearly demonstrated the topics. This agreed with my ratings.
 
---

## 7. The test topic

You tuned the tutor on the shared topic only.
On your test topic, did `final` still beat `c0-baseline`, and was the gain smaller, the same, or larger than on the shared topic?
Give one number or one quote from each config's output on it.

On my test topic, I think the final still performed better than the baseline. Behavior met went from 0.5 on the baseline to 0.75 on the final. On the shared topic it went from 0.44 to 0.67. In this case the gain was slightly larger for the test topic. The length ratio went from 0.59 on the baseline to 0.90 on the final for the computer vision topic. This is also a greater jump than on the shared topic, which went from 0.7 to 0.92. 


---

## 8. The judge check

The bench's judge scored your lessons' facts and your tutor's replies.
Label ten of the items it judged yourself, before you look at its verdicts.
On how many of the ten did you agree with it, and what was one disagreement about?

final run:    20261208-153338-agent-architecture-m30-r1
baseline run: 20261123-220017-agent-architecture-m30-r1

| # | run      | scenario  | my label | judge | agree |
|---|----------|-----------|----------|-------|-------|
| 1 | final    | tutor-p01 |    met   |  met  |  yes  |
| 2 | final    | tutor-p02 |    met   |  met  |   yes    |
| 3 | final    | tutor-p03 |    met   |  met  |   yes    |
| 4 | final    | tutor-p04 |    met   |  met  |   yes    |
| 5 | final    | tutor-p05 |     not met     |   not met    |   yes    |
| 6 | final    | tutor-p06 |     not met     |   not met    |   yes    |
| 7 | baseline | tutor-p01 |     not met     |   not met    |   yes    |
| 8 | baseline | tutor-p02 |     not met     |   not met    |   yes    |
| 9 | baseline | tutor-p03 |     met     |   met   |   yes    |
|10 | baseline | tutor-p04 |     met     |   met   |   yes    |

All ten of these agree between my own judgement and the judge.
---

## 9. The stretch

What you tried, what it showed, and the one number that says so.
For the length study, give the outcome your `PREREG.md` rule points to.
If you did not take a stretch, write "No stretch."

No stretch. 
