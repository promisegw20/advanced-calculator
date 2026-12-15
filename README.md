# Advanced Calculator
 
A calculator for everyday sums, from budgeting and splitting bills to percentages, built in Python and used in the browser.
 
## What it does
 
- Adds, subtracts, multiplies and divides, with decimals and negative numbers
- Follows the usual order of operations: multiplication and division first, then addition and subtraction
- Handles percentages the way a phone calculator does: `200 + 10%` gives 220, and `200 * 10%` gives 20
- Uses exact decimal arithmetic, so `0.1 + 0.2` gives `0.3`
- Shows clear messages for mistakes: "Cannot divide by zero", "Result is undefined", "Incomplete expression" and "Invalid expression"
- Shows what you typed above the answer
 
## Run it on your computer
 
You need Python 3.11 or newer.
 
```
git clone https://github.com/promisegw20/advanced-calculator.git
cd advanced-calculator
python -m venv .venv
```
 
Activate the virtual environment:
 
- Windows PowerShell: `.venv\Scripts\Activate.ps1`. If PowerShell blocks scripts, run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned` first.
- macOS and Linux: `source .venv/bin/activate`
 
Then install what it needs and start it:
 
```
pip install -r requirements.txt
python app.py
```
 
Open `http://localhost:8080` in your browser.
 
## Run the tests
 
```
pytest
```
 
## How it works
 
The text you type goes through a short chain, and each step does one job:
 
```
text  ->  tokenize  ->  convert  ->  evaluate  ->  format_result  ->  screen
```
 
| Step | File | Job |
| --- | --- | --- |
| `tokenize` | `calculator/engine.py` | Cuts the text into pieces such as `10`, `+` and `4` |
| `convert` | `calculator/converter.py` | Turns the number pieces into exact `Decimal` numbers |
| `evaluate` | `calculator/evaluator.py` | Checks the shape, applies the percentage rules, and works out the answer |
| `format_result` | `calculator/display.py` | Rounds to 8 decimal places and tidies the answer for the screen |
 
`calculator/calculate.py` runs the first three steps in order. `app.py` is the web page, built with [NiceGUI](https://nicegui.io), and its styles are in `calculator/static/style.css`.
 
The engine knows nothing about the page, so it can be tested on its own, and the page can change without touching it.
 
## Project layout
 
```
advanced-calculator/
  calculator/    the engine, one file per job
  tests/         one test file per piece
  app.py         the web page
  DESIGN.md      the decisions behind it, and why
```
 
## Design notes
 
[DESIGN.md](DESIGN.md) explains the rules the calculator follows and why: how percentages behave, how a minus sign is told apart from a negative number, how errors are reported, and what was left for later.
 
## Not in this version
 
Brackets, a `CE` key, repeated `=`, scientific functions, and a floating window.
 
## Built with
 
Python, the `decimal` module, NiceGUI and pytest.


## Developer's Note

This calculator was built with Python for its calculation logic and NiceGUI for its user interface.

I chose NiceGUI because I wanted to build a functional, interactive frontend while keeping the project within Python, a language I was already comfortable with. At the time, I hadn't learned JavaScript, and NiceGUI allowed me to focus on building and completing the application without making that a prerequisite.

The application is hosted on Render's free tier. **Please note:** the service automatically sleeps after a period of inactivity. If you visit after it has been idle, the first request may take a little longer while the application starts up again. Subsequent requests should be faster.
