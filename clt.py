import numpy as np
import pandas as pd

def clt(data,no_of_samples,sample_size):
    result=[]
    for i in range (no_of_samples):
        sample=np.random.choice(data,size=sample_size,replace=True) #replace=true- repeatation is allowed
        result.append(np.mean(sample))
    data=np.array(result)
    return data
