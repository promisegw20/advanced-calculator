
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
When `%` comes right after `+` or `-`, the calculator first works out the percentage of the left operand to get an amount. It then adds that amount to the left operand, or subtracts it from the left operand.
 
Example: `200 + 10%` → amount is 20 → 200 + 20 = 220
 
### Rule 2: `%` after `*` or `/`, or on its own
In these cases, the calculator turns the percentage into a decimal (divides it by 100) and uses it as a normal number.
 
Example: `200 * 10%` → 10% becomes 0.1 → 200 × 0.1 = 20
 
### To verify on the phone
These should follow from the rules. Check that they do.
- `200 - 10%` should give 180
- `200 / 10%` should give 2000
- `20%` should give 0.2
 
## Still to find out
- What `200 + 50 + 10%` gives, and which number the 10% is taken of
- What `C` clears and what `AC` clears
- What the phone does when I divide by zero
- What the phone does when I press `=` twice
- What the phone does when I press two operators in a row (`5 + × 3`)
- My boss's answer to "who will use this, and how?"
- Strict (`%` always means ÷100) or contextual (the phone's style) for my calculator, and why
- The advanced column: which features go in Version 1 and which go in Later~~``