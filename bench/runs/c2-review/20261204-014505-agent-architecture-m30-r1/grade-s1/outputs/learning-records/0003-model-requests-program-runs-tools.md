# Open misconception: the model runs the tools itself

On quiz 0001, Riley had the model open the booking system itself and run three tools within a single call (M4), and added that it remembers earlier tool choices on its own (M3).
Both need work before context, memory and cost, which depend on knowing what the program does and what each model call receives.

**Evidence:** quiz 0001, submission s1, items q2 and q4 (M4) and q6 (M3). Items q1 and q3 were correct: the loop defines an agent, and a step limit stops a stuck one.

**Implications:** Record 0002's unchecked point (the program runs each tool, and every step is a separate model call) was not shown in this attempt. Revisit it with a trace labelled "model" or "program". Submission s2, a later attempt, is not yet graded and may change this picture.
