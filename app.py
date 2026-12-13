from nicegui import ui

from calculator.calculate import calculate
from calculator.display import format_result
from calculator.engine import tokenize

def pretty(text: str) -> str:
    shown = []

    for index, token in enumerate(tokenize(text)):
        if index > 0 and token.startswith('-') and len(token) > 1:
            token = f'({token})'

        shown.append(token)

    return ''.join(shown).replace('*', '×').replace('/', '÷')


@ui.page('/')
def home():
    ui.label('Calculator Pro')
    history = ui.label('')
    display = ui.label('0')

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
        ('C', clear_all), ('⌫', delete_last), ('%', typing('%')), ('÷', typing('/')),
        ('7', typing('7')), ('8', typing('8')), ('9', typing('9')), ('×', typing('*')),
        ('4', typing('4')), ('5', typing('5')), ('6', typing('6')), ('-', typing('-')),
        ('1', typing('1')), ('2', typing('2')), ('3', typing('3')), ('+', typing('+')),
        ('+/-', toggle_sign), ('0', typing('0')), ('.', typing('.')), ('=', show_result),
    ]

    with ui.grid(columns=4):
        for label, action in keys:
            ui.button(label, on_click=action)


ui.run()