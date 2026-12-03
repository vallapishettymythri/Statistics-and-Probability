import numpy as np
import pandas as pd

def outliers_range(data):
    Q1=np.percentile(data,25)
    Q3=np.percentile(data,75)
    IQR=Q3-Q1
    LL=Q1-(1.5*IQR)
    UP=Q3+(1.5*IQR)
    return LL,UP