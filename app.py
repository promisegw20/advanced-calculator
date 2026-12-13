import os

from pathlib import Path

from nicegui import ui

from calculator.calculate import calculate
from calculator.display import format_result
from calculator.engine import tokenize

css_file = Path(__file__).parent / 'calculator' / 'static' / 'style.css'
ui.add_css(css_file.read_text(encoding='utf-8'), shared=True)


def pretty(text: str) -> str:
    shown = []

    for index, token in enumerate(tokenize(text)):
        if index > 0 and token.startswith('-') and len(token) > 1:
            token = f'({token})'

        shown.append(token)

    return ''.join(shown).replace('*', '×').replace('/', '÷')


@ui.page('/')
def home():
    card = ui.column().classes('calculator')

    with card:
        ui.label('Calculator Pro').classes('header')
        with ui.column().classes('screen'):
            history = ui.label('').classes('history')
            display = ui.label('0').classes('result')

    expression = ''
    showing_error = False

    def update_display():
        shown = pretty(expression)
        display.set_text(shown if shown else '0')

    def add_char(char: str):
        nonlocal expression
        if showing_error:
            return
        expression += char
        update_display()

    def delete_last():
        nonlocal expression
        if showing_error:
            return
        expression = expression[:-1]
        update_display()

    def clear_all():
        nonlocal expression, showing_error
        expression = ''
        showing_error = False
        history.set_text('')
        display.classes(remove='error')
        update_display()

    def show_result():
        nonlocal expression, showing_error
        if showing_error or not expression:
            return
        typed = expression
        try:
            expression = format_result(calculate(expression))
        except ValueError as error:
            history.set_text(pretty(typed))
            display.set_text(str(error))
            display.classes('error')
            showing_error = True
        else:
            history.set_text(pretty(typed))
            update_display()

    def toggle_sign():
        nonlocal expression
        if showing_error or not expression:
            return
        tokens = tokenize(expression)
        last = tokens[-1]
        if last in ['+', '-', '*', '/', '%']:
            return
        tokens[-1] = last[1:] if last.startswith('-') else '-' + last
        expression = ''.join(tokens)
        update_display()

    def typing(char: str):
        return lambda: add_char(char)

    keys = [
        ('C', clear_all, 'utility'), ('⌫', delete_last, 'utility'), ('%', typing('%'), 'operator'), ('÷', typing('/'), 'operator'),
        ('7', typing('7'), 'number'), ('8', typing('8'), 'number'), ('9', typing('9'), 'number'), ('×', typing('*'), 'operator'),
        ('4', typing('4'), 'number'), ('5', typing('5'), 'number'), ('6', typing('6'), 'number'), ('-', typing('-'), 'operator'),
        ('1', typing('1'), 'number'), ('2', typing('2'), 'number'), ('3', typing('3'), 'number'), ('+', typing('+'), 'operator'),
        ('+/-', toggle_sign, 'utility'), ('0', typing('0'), 'number'), ('.', typing('.'), 'number'), ('=', show_result, 'equals'),
    ]

    with card:
        with ui.grid(columns=4).classes('keypad'):
            for label, action, style in keys:
                ui.button(label, on_click=action).classes(f'calculator-key {style}')


ui.run(
    host='0.0.0.0',
    port=int(os.environ.get('PORT', 8080)),
    reload=False,
    show=False
)