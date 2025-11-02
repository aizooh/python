import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
#import seaborn as sns
df=pd.read_csv("./grade 3.csv")
print(df)
#name=df[name]
name1=df["NAME"]
Eng=df["ENG"]
Kiswa=df["KISWA"]
Math=df["MATH"]
HN=df["HN"]
O_O=df["maths1"]
CRE=df["CRE"]
AC=df["A/C"]
PE=df["PE"]
plt.plot(name1,Kiswa, color="pink",label="KISWA score ")
plt.plot(name1,Math, color="black",label="MATH score ")
#plt.plot(name1,Env1, color="pink")
plt.plot(name1,HN, color="VIOLET",label="HN score ")
plt.plot(name1,AC, color="PURPLE",label="AC score ")
plt.plot(name1,PE, color="pink",label="PE score ")
plt.plot(name1,CRE, color="RED",label="CRE score ")
plt.plot(name1, Eng ,label="English score ", color="blue")
plt.xticks(rotation=90)
plt.legend()
# plt.xlabel=rotation="90"
# plt.show()
df1=df["A/C"]+df[ "CRE"]+df['ENG']+df ['KISWA'] +df['MATH'] +df['HN'] +df['O_O'] +df['CRE'] +df ['PE']  
print(df1)
# print(df.columns)
# print (df.head())
# df['o2']