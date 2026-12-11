# Advanced Calculator: Design Notes
 
## Step 0: Basic calculator research
 
I compared the calculator on my phone, my aunt's phone and my laptop.
 
### Features both phones have
- Basic math: add, subtract, multiply and divide
- Percentages (`20%` gives 0.2)
- Delete one input at a time, and clear everything
- History and settings
 
### Only on my phone
- Converter: currency, length, mass, area, time, data, discount, volume, numeral system, speed, temperature and BMI
- Clear key named "C"
- No support for repeating `=`
 
### Only on my aunt's phone
- Floating window that stays on screen while using another app
- Sign toggle (+/-)
- Exchange rate
- Clear key named "AC"
 
### Laptop calculator (Windows)
**Standard mode**
- Works out each step as I press the keys: `2 + 3 * 4 =` gives 20
- `%` turns into the amount at once: `200 + 10%` shows 20, then `=` gives 220
- Pressing `=` again repeats the last operator and right operand: `10 - 3 =` gives 7, then 4, then 1. `2 + 3 * 4 =` gives 20, then 80, then 320
- Has `CE`
 
**Scientific mode**
- Follows BODMAS: `2 + 3 * 4 =` gives 14
- No `%` key and no `CE` key
- Extra keys: brackets, `x²`, square root, `x^y`, `10^x`, `n!`, `mod`, `1/x`, `|x|`, `log`, `ln`, `exp`, `π`, `e`, trigonometry, functions and memory keys (`MC`, `MR`, `M+`, `M-`, `MS`)
 
### Clear keys
- `x` (backspace) removes one digit at a time: `123` becomes `12`, then `1`
- `CE` removes the whole number I'm typing and leaves the rest: `5 + 3` becomes `5 +`
- `C` and `AC` clear the whole expression
- After `=`, both `C` and `CE` clear everything
 
## Percentage rules
 
Tested on the phone and the laptop, and checked against how spreadsheets and other calculators behave.
 
### Rule 1: `%` after `+` or `-`
When `%` comes after `+` or `-`, the calculator works out the percentage of the expression before the operator next to the percentage operand to get an amount. It then adds the amount to the expression, or subtracts it from the expression.
 
Confirmed examples:
- `200 + 10%` → amount is 20 → 200 + 20 = 220
- `200 - 10%` → amount is 20 → 200 - 20 = 180
- `200 + 50 + 10%` → expression before the last `+` is 250 → amount is 25 → 275
- `200 - 50 + 10%` → expression before the last `+` is 150 → amount is 15 → 165
- `200 * 3 + 10%` → expression before the `+` is 600 → amount is 60 → 660
- `200 + 50 * 3 + 10%` → expression before the last `+` is 350 → amount is 35 → 385 (worked out by hand first, then matched the phone)
 
### Rule 2: `%` after `*` or `/`, or on its own
In these cases, the calculator turns the percentage into a decimal (divides it by 100) and uses it as a normal number.
 
Confirmed examples:
- `200 * 10%` → 10% becomes 0.1 → 200 × 0.1 = 20
- `200 / 10%` → 10% becomes 0.1 → 200 ÷ 0.1 = 2000
- `20%` → 0.2
 
## Order of operations
 
The phone and the laptop's Scientific mode follow BODMAS: multiplication and division come before addition and subtraction. Operators of the same rank go left to right. The laptop's Standard mode does not.
 
Evidence:
- `2 + 3 * 4` gives 14 on the phone and in Scientific mode, and 20 in Standard mode
- `8 / 2 * 4` gives 16 on the phone, so `*` and `/` of the same rank go left to right
- `200 + 50 * 10%` gives 205 on the phone, so the order of operations decides what happens first, and the percentage rules decide what `%` means
 
Version 1 has no brackets, so my order is: multiplication and division first, then addition and subtraction.
 
## My decisions for Version 1
 
### Percentages: contextual
My calculator uses Rules 1 and 2 above (the phone's style) and not strict "always divide by 100".
Reason: it matches what users expect.
Cost: `%` needs special handling, because after `+` or `-` the program must first work out everything before that operator.
 
### Order of operations: BODMAS, without brackets in Version 1
Reason: it's the standard maths procedure.
Cost: the program can't calculate as each key is pressed, so it has to read the whole expression before deciding what to work out first.
 
### Repeated `=`: not in Version 1
It goes in the Later list.
 
### Error messages
- `5 / 0` shows "Cannot divide by zero"
- `0 / 0` shows "Result is undefined"
- The division is checked on its value, so `200 / 0%` gives the same message as `5 / 0`, because `0%` is zero (brackets are Later, so `5 / (3 - 3)` isn't in Version 1)
- `5 +` with nothing after it shows "Incomplete expression"
- Other broken input (`5 * * 3`, an empty string, `*3`) shows "Invalid expression"
- The error stops the whole expression
- After an error, only clearing works
 
### Clear keys
- `x` removes one digit at a time
- `CE` removes the number I'm typing
- `C` clears everything
 
### Sign toggle and negative numbers
Included in Version 1. There are no brackets in Version 1, so negative numbers come from the sign toggle.
 
How the engine tells a minus from a negative sign. When I read a dash, I look at my pocket (the number I'm still building) and at the last thing on my pile (the pieces I've finished):
- A dash is **negative** when the pocket is empty, and the pile is empty or its last item is an operator (`+`, `-`, `*`, `/`). Examples: `-3 + 8`, `5 * -3`, `5 - -3`, `9 / -3`
- Otherwise it means **take away**. Examples: `8 - 3`, `7-2` (the pocket holds a number), `20% - 5` (the pocket is empty, but the last item on the pile is `%`)
- `%` counts as a complete value, like a number, because it isn't waiting for anything after it
- Spaces don't matter
 
### Interface: a web page
Reason: it fits buttons for the clear keys and the sign toggle, and anyone with a link can use it.
 
### Framework: to be decided when I build the page
No JavaScript in Version 1. The two options are NiceGUI (pure Python, tested with a one-button page) and HTML and CSS with a small Python web framework. The engine doesn't depend on this choice, so I'm building the engine first.
 
### Later (advanced version)
- Brackets
- Floating window that stays on top of other apps
- Repeated `=`
- Everything else not listed above
 
## Divide by zero
 
What the phone does:
- Dividing by a plain 0 shows the text "can't divide by zero" and no number
- It checks the value of the divisor, not just what was typed: `5 / (3 - 3)` gives the same message
- The whole expression fails together: `5 / 0 * 2` stops at `5 / 0` and shows the message
- It only checks when I press `=`, not as I type
- After the message, the only thing that works is clearing
- Pressing `=` again after the message lets me start another calculation and clears the message (not in Version 1, since repeated `=` is in Later)
- `0 / 5` gives 0 on the phone and the laptop
- `0 / 0` shows an error on both: "Result is undefined" on the laptop, "can't divide by zero" on the phone
 
## The engine's contract
- In: one text string, exactly what was typed, like `200 + 10%`. Spaces don't matter.
- Out when it works: a number.
- Out when it fails: it raises an error with a message. The page catches the error and shows the message.
- Reason: a number and a message are different kinds of thing, so the page can't mix them up.
 
| In | Out |
| --- | --- |
| `2 + 3 * 4` | 14 |
| `5 / 0` | error: "Cannot divide by zero" |
| `0 / 0` | error: "Result is undefined" |
| `5 +` | error: "Incomplete expression" |
| `5 * * 3` | error: "Invalid expression" |
 
What the devices do with `5 +` followed by `=`: the laptop gives 10 (it uses 5 on both sides) and the phone gives 5 (it ignores the plus). My engine raises an error instead, so the user knows the expression wasn't finished.
 
## The engine's pieces
 
Each piece does one job. The text goes through them in order.
 
1. **Tokenizer** (`engine.py`): takes a text string and gives back a list of tokens. For `10 + 4 * 2`, the tokens are `10`, `+`, `4`, `*`, `2`. *(Built and tested.)*
2. **Converter** (`converter.py`): takes the tokens and converts the numbers to `Decimal`. The operators stay as text. *(Built and tested.)*
3. **Evaluator** (`evaluator.py`): takes the converted list and gives back one number, working out `*` and `/` before `+` and `-`. *(Four operators and divide by zero are built and tested. The percentage rules are next.)*
 
Each piece lives in its own file and knows nothing about the others. Something else will call them in order.
 
### Tokenizer rules
 
I read the text one character at a time. I have a pocket (a string, for the number I'm building) and a pile (a list, for finished pieces).
1. **Digit:** add it to the pocket.
2. **Dot:** add it to the pocket too, so `12.5` stays one number.
3. **Negative dash:** a dash goes into the pocket when the pocket is empty, and the pile is empty or its last item is `+`, `-`, `*` or `/`. So `-3` stays one token.
4. **Operator** (`+ - * / %`, and a dash that isn't negative): push what's in the pocket to the pile (if the pocket isn't empty), then add the operator to the pile. `%` is a piece of its own, so `20%` becomes `20` and `%`.
5. **Space:** ignore it.
6. **Anything else** (letters, `$`, `#`): raise a `ValueError` saying "Invalid expression" and the character.
7. **End of text:** push what's in the pocket to the pile (if it isn't empty).
 
Known behaviour: because spaces are ignored, `1 2` becomes the single token `12`. My keypad never sends that, so it's fine for Version 1.
 
Tests in `test_engine.py` (all passing): with and without spaces, decimals, negative numbers (`-3 + 4`, `10 - -2 * 5`, `3 + -4`), `%` (`20%-5` gives `20`, `%`, `-`, `5`), an empty string and only spaces both give an empty list, and bad characters raise `ValueError`.
 
### Converter rules
 
For each token: if it is one of the five operators (`+ - * / %`), keep it as text. Otherwise build a `Decimal` from the text. If Python can't (`InvalidOperation`), raise a `ValueError` saying "Invalid expression" and the token. The check uses a list of the five operators, so only a whole token matches, and a text like `+-` doesn't.
 
Tests in `test_converter.py`: `10 + 4`, `12.5 * -3`, `20 %`, and `1.2.3`, `abc` and `.` all raise `ValueError`.
 
Known gap: Python also accepts `NaN` and `1e5` as numbers. The tokenizer stops letters before they get here, so it doesn't matter today.
 
### Evaluator rules
 
1. Work on a copy of the list, so the caller's list isn't changed.
2. Two passes: first `*` and `/`, then `+` and `-`. In each pass, find the first operator of that group, work it out with the number on its left and the number on its right, and replace those three items with the result. Repeat until none of that group is left. Operators of the same rank go left to right.
3. Return the one item left in the list (position 0).
4. Division: only the division line is wrapped. `DivisionByZero` becomes "Cannot divide by zero", and `InvalidOperation` becomes "Result is undefined".
 
Tests in `test_evaluator.py` (all passing): the four operators, order of operations (`10 + 4 * 2`, `8 / 2 * 4`, `10 - 4 - 3`), a single number, the original list not changed, divide by zero, and `0 / 5`.
 
Known gaps, not built yet:
- The percentage rules
- `5 +`, `* 3` and an empty list. `* 3` is the dangerous one: position -1 wraps around to the end of the list, so it would give a wrong answer without any error.
 
## Numbers: Decimal
 
Numbers are `Decimal`, because plain numbers are inexact and this calculator is for things like budgeting and splitting bills.
 
What I tried in the Python terminal:
- `0.1 + 0.2` gives `0.30000000000000004`
- `Decimal("0.1") + Decimal("0.2")` gives `Decimal('0.3')`
- `Decimal(0.1)` gives a long inexact value (`0.1000000000000000055511151231257827021181583404541015625`), so a Decimal made from text is exact and a Decimal made from a plain number isn't
- `Decimal(5) / Decimal(0)` raises `DivisionByZero`
- `Decimal(0) / Decimal(0)` raises `InvalidOperation` (`DivisionUndefined`)
 
## Errors
 
My engine raises its own errors with my own messages and doesn't let Python's errors through. The page catches them and shows the message.
 
- The tokenizer raises "Invalid expression" for characters it doesn't know
- The converter raises "Invalid expression" for text that isn't a number
- The evaluator raises "Cannot divide by zero" and "Result is undefined"
- Messages for bad characters and bad numbers include the piece that was wrong, for example `Invalid expression '$'`
 
## Still to find out
- What the phone does when I press two operators in a row (`5 + × 3`)
- What the phone does with `200 / 0%` (`0%` is zero, so this should count as dividing by zero)
 
## Decisions still to make
- The list of basics for Version 1 (add, subtract, multiply, divide, decimals)
- How the evaluator applies the percentage rules: which pass handles each rule, and how it knows the total so far for Rule 1
- Which piece catches `5 +`, `5 * * 3`, `* 3` and an empty list, and which message each one gets ("Incomplete expression" or "Invalid expression")
- Whether the converter should protect itself from `NaN` and `1e5`
- How many decimal places the display shows, and which rounding mode (`ROUND_HALF_UP` makes 2.5 become 3, but the default `ROUND_HALF_EVEN` makes it 2). Round only at the end, for display.
- The piece that runs the tokenizer, the converter and the evaluator in order
- Which framework builds the page (NiceGUI, or HTML and CSS with a small Python framework)
- Where the expression is stored for each user, so two people using the page don't share one
- Which free host to deploy on