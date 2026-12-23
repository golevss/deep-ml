import numpy as np

def honest_score(predictions, answers, trained_on):
    mask = trained_on == 0
    count = np.sum(predictions[mask] == answers[mask])

    return (count) / len(predictions[mask])
