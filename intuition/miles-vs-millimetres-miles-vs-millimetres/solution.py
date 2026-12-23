import numpy as np

def rescale(known, listings):
    mean_k = np.mean(known, axis=0)
    std_k = np.std(known, axis=0)

    known = (known - mean_k)/std_k
    listings = (listings - mean_k)/std_k
    
    return known, listings
