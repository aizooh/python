import pandas as pd 
import matplotlib.pyplot as plt 
import numpy as np
from numpy._core.fromnumeric import mean
# from jedi.third_party.typeshed.stdlib.3.statistics import median
df=pd.read_csv("./patients.csv")
# print(df.describe())
# print(df.info())
# days=df["departure_date"]-df["arrival_date"]
print(mean(df['age']))
print(np.median(df['age']))
print(np.count.unique(df['service']))