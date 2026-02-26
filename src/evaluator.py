import pandas as pd

def evaluate_clarity(answer):
    if len(answer.split()) < 3:
        return 0.3
    return 1.0

def evaluate_coherence(answer):
    if "." in answer:
        return 1.0
    return 0.5

def evaluate_factuality(question, answer):
    if "capital do brasil" in question.lower() and "brasília" not in answer.lower():
        return 0
    return 1.0

def final_score(question, answer):
    clarity = evaluate_clarity(answer)
    coherence = evaluate_coherence(answer)
    factuality = evaluate_factuality(question, answer)

    score = (clarity + coherence + factuality) / 3

    return {
        "clarity": clarity,
        "coherence": coherence,
        "factuality": factuality,
        "final_score": score
    }