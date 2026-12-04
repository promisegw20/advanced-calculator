# Advanced Calculator: Design Notes
 
## Step 0: Basic calculator research
 
I compared the calculator on my phone with the one on my aunt's phone.
 
### Features both phones have
- Basic math: add, subtract, multiply and divide
- Percentages (`20%` gives 0.2)
- Delete one input at a time, and clear everything
- History and settings
 
### Only on my phone
- Converter: currency, length, mass, area, time, data, discount, volume, numeral system, speed, temperature and BMI
 
### Only on my aunt's phone
- Floating window that stays on screen while using another app
- Sign toggle (+/-)
- Exchange rate
 
### Differences in naming
- My phone's clear key is named "C"
- My aunt's phone's clear key is named "AC"
 
## Percentage rules
 
I tested these on the phone and checked them against how spreadsheets and other calculators behave.
 
### Rule 1: `%` after `+` or `-`
When `%` comes after `+` or `-`, the calculator works out the percentage of the expression before the operator next to the percentage operand to get an amount. It then adds the amount to the expression, or subtracts it from the expression.
 
Confirmed examples:
- `200 + 10%` → amount is 20 → 200 + 20 = 220
- `200 - 10%` → amount is 20 → 200 - 20 = 180
- `200 + 50 + 10%` → expression before the last `+` is 250 → amount is 25 → 275
- `200 - 50 + 10%` → expression before the last `+` is 150 → amount is 15 → 165
- `200 * 3 + 10%` → expression before the `+` is 600 → amount is 60 → 660
- `200 + 50 * 3 + 10%` → expression before the last `+` is 350 → amount is 35 → 385
 
### Rule 2: `%` after `*` or `/`, or on its own
In these cases, the calculator turns the percentage into a decimal (divides it by 100) and uses it as a normal number.
 
Confirmed examples:
- `200 * 10%` → 10% becomes 0.1 → 200 × 0.1 = 20
- `200 / 10%` → 10% becomes 0.1 → 200 ÷ 0.1 = 2000
- `20%` → 0.2
 
## Order of operations
 
The phone follows BODMAS: multiplication and division come before addition and subtraction. Operators of the same rank go left to right.
 
Evidence from the phone:
- `2 + 3 * 4` gives 14, so multiplication goes first
- `8 / 2 * 4` gives 16, so `*` and `/` of the same rank go left to right
- `200 + 50 * 10%` gives 205, so the order of operations decides what happens first, and the percentage rules decide what `%` means
 
## Still to find out
- What `C` clears and what `AC` clears
- What the phone does when I divide by zero
- What the phone does when I press `=` twice
- What the phone does when I press two operators in a row (`5 + × 3`)
 
## Decisions to make (with a one-sentence reason each)
- Percentages: strict (`%` always means ÷100) or contextual (the phone's style) for my calculator?
- Order of operations: BODMAS like the phone, or strictly left to right?
- The advanced column: which features go in Version 1 and which go in Later?
 