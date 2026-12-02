import numpy as np
def compute_cross_correlation(signal, data):
    cross_correlation = []
    for i in range(len(data) - len(signal)):
        curr_cross_corr = np.sum(signal * data[i:i+len(signal)])
        cross_correlation.append(curr_cross_corr)
    return cross_correlation

