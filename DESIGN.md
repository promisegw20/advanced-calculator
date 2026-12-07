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
 
How the engine tells a minus from a negative sign: look at what comes right before the dash.
- A number before it means take away: `8 - 3`, `7-2`
- Nothing before it (the start), or an operator before it (`+`, `-`, `*`, `/`), means negative: `-3 + 8`, `5 * -3`, `5 - -3`, `9 / -3`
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
 
1. **Tokenizer:** takes a text string and gives back a list of tokens. For `10 + 4 * 2`, the tokens are `10`, `+`, `4`, `*`, `2`.
2. **Converter:** takes the tokens and converts the operands to numbers. The operators stay as they are.
3. *(Still to name: the job that decides what gets worked out first, so that `4 * 2` goes before `10 +`.)*
 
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
 
## Still to find out
- What the phone does when I press two operators in a row (`5 + × 3`)
- What the phone does with `200 / 0%` (`0%` is zero, so this should count as dividing by zero)
 
## Decisions still to make
- The list of basics for Version 1 (add, subtract, multiply, divide, decimals)
- Where the expression is stored for each user, so two people using the page don't share one
- Which free host to deploy on
- The remaining pieces after the tokenizer and the converter, each with a one-sentence job
- How to tell `0 / 0` apart from bad input, since Python raises the same kind of error (`InvalidOperation`) for both
 