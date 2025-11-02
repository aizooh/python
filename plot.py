import numpy as np
import pandas as pd 
import matplotlib.pyplot as plt

day=(["mon","tue","Wed","Thur","Fri","Sat","Sun"])
Rainfall=([25,30,45,39,67,79,60])
plt.bar(day,Rainfall, label="Rainfall in mm")
# plt.figure(2, 3, 5)
plt.xlabel("days")
plt.ylabel("done")
plt.legend()
plt.show()




