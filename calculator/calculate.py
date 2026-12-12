from .engine import tokenize
from .converter import convert
from .evaluator import evaluate


def calculate(text):
    return evaluate(convert(tokenize(text)))

