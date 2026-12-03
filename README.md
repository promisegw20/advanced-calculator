# Advanced Calculator: Builder's Roadmap

This is not a tutorial. It is a map. Every step tells you **what** to do, **why** it exists, and **questions you must answer yourself**. The code, the decisions and the mistakes are all yours.

**Rules of this project**
1. Build the smallest working thing first, then make it better. Never build everything at once.
2. Commit to Git after every small win. Your commit history is your diary.
3. When stuck, follow the **Stuck Ladder** (bottom of this file) before asking anyone.
4. Keep a `LOG.md`: one or two lines per day on what you tried, what broke, what you learned.

---

## Step 0: Decide what "advanced" means

**Why:** A builder doesn't start typing. A builder first knows what they're building. Your boss said "advanced", but that word is empty until you fill it.

**Your job:**
- Write down what a *basic* calculator does (it's a short list).
- Write down 5+ things an *advanced* one might do. Look at the calculators on your phone, on Google, and scientific ones. What do they have that a basic one doesn't?
- Pick which ones go in **Version 1** and which wait for later. Be honest about what you can finish.
- Ask your boss one question to confirm: "Who will use this, and how?" The answer changes your design.

**Done when:** you have a written feature list split into "V1" and "Later".

---

## Step 1: Set up your workshop

**Why:** A messy workshop makes messy work. Setting up properly now saves hours of confusion later.

**Your job:**
- Create a new GitHub repository for this project and open it in Codespaces.
- Decide on file names. Hint: CS50P's final project has a naming pattern you've probably seen. Is it a good fit here?
- Learn what a **virtual environment** is. Figure out: what problem does it solve? Why do professionals use one for every project?
- Learn what a `requirements.txt` is for, even if you have nothing to put in it yet.

**Done when:** your repo exists, you've made your first commit, and you can explain to a 10-year-old why a virtual environment exists.

---

## Step 2: Design on paper before code

**Why:** Mistakes are cheap on paper and expensive in code.

**Your job: answer these in a `DESIGN.md` file (plain sentences, no code):**
- What does the user type or click? What do they see back?
- Draw (on paper is fine) the journey: user starts the program → ... → user sees the answer → what next?
- What can go wrong? List at least 8 bad things a user could do (hint: think about dividing, typing letters, empty input, huge numbers...).
- What are the *pieces* of your calculator? (Example of the idea, not your answer: "a piece that reads input", "a piece that does math"). Name yours.

**Done when:** you could hand `DESIGN.md` to a friend and they'd understand what you're going to build.

---

## Step 3: The tiniest working version

**Why:** Getting *something* working builds momentum and proves your setup works. Ugly is fine.

**Your job:**
- Make the program take two numbers and one operation, then show the result. That's all.
- Run it. Break it on purpose. Notice what happens.

**Done when:** it works for the happy path, and you've committed it.

---

## Step 4: Break it into functions

**Why:** One giant block of code is like one giant LEGO lump. You can't fix or reuse any part. Functions are separate bricks.

**Your job:**
- Look at your Step 2 "pieces". Which should become functions?
- For each function decide: what goes in? What comes out? What is its *one job*?
- Think about the difference between a function that **prints** a result and one that **returns** it. Which is better for testing later, and why?
- Rule of thumb to test yourself: can you describe each function in one sentence without using the word "and"?

**Done when:** your main logic lives in small functions with clear names.

---

## Step 5: Protect it from bad input

**Why:** Real users do unexpected things. A program that crashes is a program nobody trusts.

**Your job:**
- Go back to your Step 2 list of bad things. Try every one on your program.
- Learn how Python handles errors (CS50P week 3 covered this). Decide for each failure: should the program crash, retry, or show a friendly message?
- Decide: where should error handling live, inside each function or in one place around them? Try one, think about the downsides.

**Done when:** none of your 8+ bad inputs crashes the program.

---

## Step 6: The hard part: understanding whole expressions

**Why:** A real calculator should handle `2 + 3 * 4`, not just two numbers. This is where beginners become builders. It's supposed to be hard.

**Your job:**
- Without code, solve `2 + 3 * 4 - 6 / 2` by hand. Write down *exactly* the steps your brain takes, in order. That is your algorithm.
- Now add brackets and exponents. How do the steps change?
- **Research these ideas** (read, don't copy code): *tokenizing*, *operator precedence*, *stack*, *shunting-yard algorithm*, and *recursive descent*. Which approach makes sense to you? Why?
- Decide: will you build your own parser, or use a tool Python already has? Write down the pros and cons of each. (Warning: some shortcuts are dangerous. Find out why before you pick one.)

**Done when:** the program correctly evaluates expressions with mixed operators and brackets, and you can explain how it decides what to do first.

---

## Step 7: Choose your advanced features

**Why:** Now your Step 0 "Later" list becomes real. Pick features that teach you something new.

**Menu of ideas (pick some, invent your own):**
- Scientific functions (square root, powers, trig, logs). Which Python tools help?
- Memory (store and reuse the last answer or named variables)
- History (see and re-run past calculations, maybe saved to a file)
- Unit or currency conversion
- Percentage, factorial, or modulus helpers
- Fractions or very precise decimals. Find out why `0.1 + 0.2` surprises people, and what Python offers to fix it.

**Rule:** add **one feature at a time**. Design it, build it, test it, commit it, then move on.

**Done when:** at least 3 advanced features work reliably.

---

## Step 8: Test like you mean it

**Why:** Tests are a safety net. When you change one thing later, tests tell you if you broke something else.

**Your job:**
- You learned unit testing in CS50P week 5. Use it for real now.
- For each function, write tests for: normal cases, edge cases (zero, negatives, huge numbers), and cases that *should* fail.
- Ask yourself: what's the difference between testing one function and testing the whole program?
- After a bug is found, write the test that would have caught it *first*, then fix it.

**Done when:** you can run all tests with one command and they pass.

---

## Step 9: Organize the code

**Why:** Code that works but is a mess becomes impossible to change in a month.

**Your job:**
- Look at your files. Does everything sit in one place? Should the math, the input/output, and the history live separately? Decide and justify.
- Re-read your function names and variable names. Would a stranger understand them?
- Add short comments only where the *why* isn't obvious.
- Learn what a **docstring** is and why it exists.

**Done when:** a stranger could open your project and find things quickly.

---

## Step 10: Choose and build your interface

**Why:** The same engine can have different faces. Choosing is a design decision.

**Your job:**
- Command-line is where to start. Make it feel good to use (clear prompts, helpful errors, a way to quit).
- Then decide whether the project needs a second face (a web page, for example). Your HTML/CSS learning goals connect here. If yes, research what tools let Python power a web page, and compare at least two.
- Keep the calculator's engine separate from the interface. Why would that make adding a second interface easy?

**Done when:** a non-programmer can use it without instructions.

---

## Step 11: Deploy it

**Why:** A project only you can run isn't finished. Deploying means other people can use it.

**Your job:**
- Decide what "deployed" means for *your* version:
  - (a) others can install and run it from GitHub, or
  - (b) others can open it from a web link.
- Research how that's done. List what you'd need for each and pick one.
- Write setup instructions so clear that someone else could run your project from a clean start. Test your own instructions on a fresh Codespace.
- Understand: what's the difference between *running* on your machine and *hosting* for the world?

**Done when:** someone who isn't you has used it.

---

## Step 12: Document and reflect

**Why:** Documentation is a gift to future-you and to your boss. Reflection is how experience turns into skill.

**Your job:**
- Replace this README with one for your finished project: what it is, how to install it, how to use it, what it can do.
- Reread your `LOG.md`. Write 5 sentences: What was hardest? What would you do differently? What do you want to build next?
- Show your boss. Ask for feedback, then ask *why* behind each piece of it.

---

## The Stuck Ladder (use in order)

1. **Re-read the error message**, slowly. Which line? Which word?
2. **Explain the problem out loud** (rubber-duck it) in plain words.
3. **Shrink it:** make the smallest possible example that still breaks.
4. **Print and inspect:** what are the values at each step, really?
5. **Search** the exact error message. Read at least two answers, then close them and write your own solution.
6. **Take a 20-minute break.**
7. **Ask your boss or a person**, bringing what you tried and what you think is happening.

---

## Weekly check-in questions

- What did I build this week that did not exist before?
- What broke, and what did it teach me?
- Could I rebuild this week's work from scratch, without looking?
- What is next week's smallest win?
