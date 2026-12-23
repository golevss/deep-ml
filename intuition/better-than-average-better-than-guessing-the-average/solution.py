def fit_score(actual, predicted):
    mean_value = sum(actual)/len(actual) if sum(actual)/len(actual) != 0 else 1
    
    R = sum((a - p)**2 for a,p in zip(actual, predicted))
    R/= sum((a - mean_value)**2 for a in actual)

    return 1 - R