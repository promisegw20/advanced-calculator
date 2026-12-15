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
- `⌫` removes the last character I typed
- `C` clears everything, including the line that shows what I typed
- `CE` is not in Version 1, so it goes in the Later list

### Sign toggle and negative numbers

Included in Version 1. There are no brackets in Version 1, so negative numbers come from the sign toggle.

How the engine tells a minus from a negative sign. When I read a dash, I look at my pocket (the number I'm still building) and at the last thing on my pile (the pieces I've finished):
- A dash is **negative** when the pocket is empty, and the pile is empty or its last item is an operator (`+`, `-`, `*`, `/`). Examples: `-3 + 8`, `5 * -3`, `5 - -3`, `9 / -3`
- Otherwise it means **take away**. Examples: `8 - 3`, `7-2` (the pocket holds a number), `20% - 5` (the pocket is empty, but the last item on the pile is `%`)
- `%` counts as a complete value, like a number, because it isn't waiting for anything after it
- Spaces don't matter

On the page, the sign toggle asks the tokenizer to cut the typed text into pieces, flips the sign of the last piece if it's a number, and joins the pieces back together. It does nothing when the last piece is an operator, when nothing is typed, or after an error.

### The basics for Version 1

Addition, subtraction, multiplication, division and percentage handling. Decimal numbers and negative numbers (through the sign toggle) work too, as described above.

### Interface: a web page

Reason: it fits buttons for the clear keys and the sign toggle, and anyone with a link can use it. Pressing a key must not reload the whole page.

### Framework: NiceGUI, with my own CSS

No JavaScript in Version 1, so the page is built in Python with NiceGUI, and the look comes from my own stylesheet.

Reason: I wanted to write HTML and CSS forms, but every key press would reload the whole page. NiceGUI keeps a live connection to the server and only updates the parts that change, so the keys feel like a phone's.

Cost: the page can only run on a host that keeps a Python server alive, so free static hosts won't work. The engine doesn't depend on this choice, so I built the engine first.

### Later (advanced version)
- Brackets
- `CE` (clear the number I'm typing)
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
- Out when it works: a number (a `Decimal`). The display step turns it into text for the screen.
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

## Project layout

```text
advanced-calculator/
  calculator/
    __init__.py
    engine.py        the tokenizer
    converter.py     the converter
    evaluator.py     validate, evaluate and perform_calculation
    calculate.py     the glue
    display.py       format_result
    static/
      style.css      the page's styles (for now)
  tests/
    test_engine.py
    test_converter.py
    test_evaluator.py
    test_calculate.py
    test_display.py
  app.py             the page
  pytest.ini
  requirements.txt
  README.md
  DESIGN.md
```

- Tests import from the package, for example `from calculator.engine import tokenize`.
- `calculator` has an `__init__.py` because it is a package other code imports from. `tests` doesn't need one, because nothing imports from it.
- `pytest.ini` is tracked, because pytest needs it to find the package.
- `.venv`, `__pycache__` and `.pytest_cache` are generated, so `.gitignore` leaves them out.

## The engine's pieces

Each piece does one job. Each lives in its own file and knows nothing about the others, except the glue, which calls them in order.

Text goes through: `tokenize`, then `convert`, then `evaluate` (which calls `validate` first). `calculate` does those three. The page then calls `format_result` on the answer.

1. **Tokenizer** (`engine.py`): takes a text string and gives back a list of tokens. For `10 + 4 * 2`, the tokens are `10`, `+`, `4`, `*`, `2`.
2. **Converter** (`converter.py`): takes the tokens and converts the numbers to `Decimal`. The operators stay as text.
3. **Validate** (`evaluator.py`): takes the converted list and checks that it has a sensible shape. It raises "Invalid expression" or "Incomplete expression", or returns nothing if the list is fine.
4. **Evaluator** (`evaluator.py`): takes the converted list and gives back one number, applying the percentage rules and working out `*` and `/` before `+` and `-`.
5. **Glue** (`calculate.py`): takes the text a person typed and gives back the answer.
6. **Display** (`display.py`): takes the finished number and gives back text for the screen.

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

Tests in `tests/test_engine.py` (all passing): with and without spaces, decimals, negative numbers (`-3 + 4`, `10 - -2 * 5`, `3 + -4`, `5*-3`), `%` (`20%-5` gives `20`, `%`, `-`, `5`), an empty string and only spaces both give an empty list, and bad characters raise `ValueError`.

### Converter rules

For each token: if it is one of the five operators (`+ - * / %`), keep it as text. Otherwise build a `Decimal` from the text. If Python can't (`InvalidOperation`), raise a `ValueError` saying "Invalid expression" and the token. The check uses a list of the five operators, so only a whole token matches, and a text like `+-` doesn't.

Tests in `tests/test_converter.py` (all passing): `10 + 4`, `12.5 * -3`, `20 %`, and `1.2.3`, `abc` and `.` all raise `ValueError`.

Known gap: Python also accepts `NaN`, `Infinity` and `1e5` as numbers. The tokenizer stops letters before they get here, so it doesn't matter today. Decision: I'm ignoring it for Version 1, and the tokenizer stays the guard.

### Validate rules

I walk through the list once, from left to right, and remember whether the next item must be a value. The first problem I find decides the message.

1. An expression must not be empty.
2. An expression must begin with a value.
3. After a value, expect an operator or a percentage.
4. After an operator, expect a value.
5. `%` can only follow a value.
6. `%` cannot follow another `%`.
7. After `%`, expect an operator or the end of the expression.
8. An expression that ends while a value is still expected is incomplete.
9. Negative numbers are values, not operators. A bare `-` is not a value.
10. The first problem wins. "Incomplete expression" is only reported when everything before the end was fine.

Valid: `5`, `-5`, `5 + 3`, `5 * -3`, `5 - -3`, `20%`, `200 + 10%`, `20% - 5`, `5 + 3 * 2`, `5.5 + 2.5`

Incomplete ("Incomplete expression"): `5 +`, `5 *`, `20 + 5 +`, `5 + 3 *`, `5 % +`

Invalid ("Invalid expression"): an empty list, `* 3`, `/ 5`, `5 + * 3`, `5 * / 3`, `5 + - * 3`, `20%%`, `% 20`, `5 + %`, `5 3`, `5 * 3 2`

Note: `5 3` and `5 * 3 2` can only reach `validate` as lists, because from text the tokenizer ignores the space and makes `5 3` into `53`.

Tests in `tests/test_evaluator.py` (all passing) cover the valid, invalid and incomplete groups.

### Evaluator rules

1. `evaluate` calls `validate` first, so a bad shape never reaches the maths. The empty-list check lives in `validate` only.
2. Work on a copy of the list, so the caller's list isn't changed.
3. While a `%` is in the list, find the first one and look at the item two places before it (the operator) and the one before it (the number):
   - If the `%` is at position 1 (nothing in front of the number), or the operator is `*` or `/` (Rule 2): replace the number and the `%` with the number divided by 100.
   - Otherwise the operator is `+` or `-` (Rule 1): the base is the answer for everything before that operator (worked out by `perform_calculation`), the amount is the base times the number divided by 100, and the new value is the base plus or minus the amount. It replaces everything up to and including the `%`.
   - After each change the list is shorter, so I search again from the start. That way a `%` can't be skipped, and `200 + 10% + 5%` takes the second `%` of the 220.
4. `perform_calculation` does the rest in two passes: first `*` and `/`, then `+` and `-`. In each pass, find the first operator of that group, work it out with the number on its left and the number on its right, and replace those three items with the result. Repeat until none of that group is left. Operators of the same rank go left to right.
5. Return the one item left in the list (position 0).
6. Division: only the division line is wrapped. `DivisionByZero` becomes "Cannot divide by zero", and `InvalidOperation` becomes "Result is undefined".

`perform_calculation` doesn't validate. It only receives lists that `evaluate` has already checked, or the start of one.

Tests in `tests/test_evaluator.py` (all passing): the four operators, order of operations (`10 + 4 * 2`, `8 / 2 * 4`, `10 - 4 - 3`), a single number, the original list not changed, divide by zero, `0 / 5`, the percentage rules (`200 + 10%`, `200 - 10%`, `200 * 10%`, `200 / 10%`, `200 + 50 + 10%`, `200 + 50 * 3 + 10%`, `20%`), and `perform_calculation` on its own.

### Glue rules

`calculate(text)` in `calculate.py` takes the text a person typed and returns the answer as a `Decimal`: `evaluate(convert(tokenize(text)))`.

- It takes the text as an argument and never calls `input()`. A page can't type into `input()`, and a test can't either.
- It has no error handling of its own. Each piece already raises my messages, so they pass straight through.
- It doesn't call `validate`, because `evaluate` does.

Tests in `tests/test_calculate.py` (all passing): text in and a `Decimal` out, and the error messages coming out unchanged.

### Display rules

`format_result(value)` in `display.py` takes a finished `Decimal` and returns text for the screen. It's its own piece, so `calculate` keeps returning exact numbers and its tests don't change. It does three jobs, in this order:

1. Round to 8 decimal places, with school rounding (`ROUND_HALF_UP`, so an exact 5 rounds up and 2.5 becomes 3).
2. Add `0` to the rounded number. That turns `-0` into `0`, so the screen never shows a minus sign in front of nothing.
3. Normalize, then format as plain digits. That removes trailing zeros and the `E` notation: `20.0` becomes `20`, `0.50` becomes `0.5` and `2.00E+3` becomes `2000`.

Rounding happens here and only here, at the end, because rounding in the middle of a calculation can change the final answer.

Tests in `tests/test_display.py` (all passing): plain numbers stay plain, trailing zeros and `E` notation are tidied, `1 / 3` gives `0.33333333`, an exact 5 rounds up, and zero never shows a minus sign.

Known gaps:
- `quantize` fails on answers with more than 28 digits (for example `1E+30`), which would give a Python error instead of text on the screen.
- An answer smaller than 8 decimal places, like `0.000000004`, shows as `0`.

## The page

`app.py` builds the page with NiceGUI. It imports `calculate`, `format_result` and `tokenize` from the engine, and the engine never imports anything from the page.

- **One page per visitor:** the page is built by a function marked `@ui.page('/')`, which NiceGUI runs again for each visitor. The typed expression and the error flag are ordinary variables inside that function, so two people using the page never share one.
- **Layout:** a card holds the title, the screen and a grid of keys, four to a row: `C ⌫ % ÷`, `7 8 9 ×`, `4 5 6 -`, `1 2 3 +`, `+/- 0 . =`.
- **Screen:** two lines. The top one is the expression I typed, faded. The bottom one is the answer, or the error message.
- **Engine language and screen language:** the typed text is kept as the engine reads it (`*`, `/`, and no brackets). Only the drawing step changes it: `*` shows as `×`, `/` shows as `÷`, and a negative number that follows something else is shown in brackets, like `5×(-3)`.
- **`=`:** runs `calculate`, then `format_result`. The answer replaces the typed text, and the typed text moves to the top line. If the engine raises a `ValueError`, its message shows on the bottom line in the error style.
- **After an error:** only `C` works. `C` clears the screen and the error.
- **Keys and classes:** each key has a class for its type (`number`, `operator`, `utility`, `equals`) so the stylesheet can colour them. Operators are orangered text on white, and `=` is white on orangered.
- **Styles:** `calculator/static/style.css`, loaded with `ui.add_css`.

Known gap: after `=`, typing a digit adds to the answer (`220` then `5` gives `2205`). The phone starts a new calculation on a digit and continues on an operator. Not fixed yet.

## Deployment

Plan: Render's free web service, deployed from this repository.

- Build command: `pip install -r requirements.txt`
- Start command: `python app.py`
- Environment variable: `PYTHON_VERSION`, set to the version I use locally
- `ui.run` needs `host='0.0.0.0'`, the port read from Render's `PORT` variable, and `reload=False`

Free web services go to sleep after 15 minutes without a visitor, and the next visitor waits about a minute for it to wake up.

## Numbers: Decimal

Numbers are `Decimal`, because plain numbers are inexact and this calculator is for things like budgeting and splitting bills. A `Decimal` is always built from text, never from a plain number.

What I tried in the Python terminal:
- `0.1 + 0.2` gives `0.30000000000000004`
- `Decimal("0.1") + Decimal("0.2")` gives `Decimal('0.3')`
- `Decimal(0.1)` gives a long inexact value (`0.1000000000000000055511151231257827021181583404541015625`), so a Decimal made from text is exact and a Decimal made from a plain number isn't
- `Decimal(5) / Decimal(0)` raises `DivisionByZero`
- `Decimal(0) / Decimal(0)` raises `InvalidOperation` (`DivisionUndefined`)
- `Decimal('2.00E+3') == Decimal('2000')` is `True`, so the `E` only changes how it's written
- `format(Decimal('2.00E+3'), 'f')` gives `'2000'`, but `Decimal('2.00E+3').normalize()` gives `Decimal('2E+3')` and `Decimal('100').normalize()` gives `Decimal('1E+2')`, so normalize on its own isn't enough for display

Decisions:
- The display shows 8 decimal places, with school rounding (`ROUND_HALF_UP`), because that's what users expect.
- The default rounding (`ROUND_HALF_EVEN`) makes 2.5 become 2.

## Errors

My engine raises its own errors with my own messages and doesn't let Python's errors through. The page catches them and shows the message.

- The tokenizer raises "Invalid expression" for characters it doesn't know
- The converter raises "Invalid expression" for text that isn't a number
- `validate` raises "Invalid expression" or "Incomplete expression" for a bad shape
- The evaluator raises "Cannot divide by zero" and "Result is undefined"
- Messages for bad characters and bad numbers include the piece that was wrong, for example `Invalid expression '$'`

## Still to find out

- What the phone does when I press two operators in a row (`5 + × 3`)
- What the phone does with `200 / 0%` (`0%` is zero, so this should count as dividing by zero)

## Reflection and Future Improvements

### What I'd Like to Improve

- Fix the known gaps documented above, including the behaviour after pressing `=`, handling very large results, and displaying very small decimal values.
- Improve the interface's responsiveness, accessibility and overall user experience.
- Continue improving the application's structure, maintainability and test coverage.
- Explore better approaches to deployment and application performance.

### What I'd Like to Try and Do Next

- Learn JavaScript fundamentals so I can build interactive frontend features without depending entirely on a Python-based UI framework.
- Build a small project using HTML, CSS and JavaScript, starting from scratch rather than following a tutorial line by line.
- Learn how to connect a frontend to a backend using APIs.
- Experiment with another frontend approach and compare it with my experience using NiceGUI.
- Revisit this calculator later and see how much of its interface I can rebuild independently using what I've learned.

### Personal Learning Goal

My next learning goal is to understand JavaScript well enough to build something simple independently.

I don't need to master the entire language before building with it. I want to understand the fundamentals, apply them in a small project, and become confident enough to create a functional frontend without relying on a tutorial for every step.