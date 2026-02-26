import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.evaluator import evaluate_clarity, evaluate_factuality


def test_clarity_short_answer():
    assert evaluate_clarity("Python") == 0.3

def test_clarity_good_answer():
    assert evaluate_clarity("Python é uma linguagem.") == 1.0

def test_factuality_wrong_capital():
    score = evaluate_factuality("Capital do Brasil", "São Paulo")
    assert score == 0

def test_factuality_correct_capital():
    score = evaluate_factuality("Capital do Brasil", "Brasília")
    assert score == 1.0