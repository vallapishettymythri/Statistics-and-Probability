import numpy as np
import pandas as pd

def chebyshevs_inequality (data,k):
    mean=np.mean(data)
    sd=np.std(data)
    LL=(mean-k*sd)
    UP=(mean+k*sd)
    per=(1-(1/k**2))*100
    return (LL,UP),per
