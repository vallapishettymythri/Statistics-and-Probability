import numpy as np
import pandas as pd

def Empirical_Rule(data):
    mean = np.mean(data)
    sd = np.std(data)

    lower1 = mean - sd
    upper1 = mean + sd

    lower2 = mean - 2*sd
    upper2 = mean + 2*sd

    lower3 = mean - 3*sd
    upper3 = mean + 3*sd

    p1 = np.mean((data >= lower1) & (data <= upper1)) * 100
    p2 = np.mean((data >= lower2) & (data <= upper2)) * 100
    p3 = np.mean((data >= lower3) & (data <= upper3)) * 100

    result = [p1, p2, p3]
    return result