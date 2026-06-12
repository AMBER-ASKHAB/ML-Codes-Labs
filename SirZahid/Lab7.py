import numpy as np
import pandas as pd
df=pd.read_csv("../data.csv")
print("loaded data\n",df)
print("Duplicate  ",df.duplicated())
print("Duplicate count ",df.duplicated().sum())
#-- remove duplicate values
print("duplicated values\n ",df[df.duplicated()])
df=df.drop_duplicates()
print("REMOVING DUPLICATES ",df)

print("mids marks >18 \n",df.loc[(df["MidsMarks"]>18),"MidsMarks"])
df.loc[(df["MidsMarks"]>18),"MidsMarks"]=10
print("data after assignment of 10\n ",df["MidsMarks"])

print("mean is ",df["MidsMarks"].mean())

print(type(df["MidsMarks"].mean()))
n=df["MidsMarks"].mean()
#df.loc[(df["MidsMarks"]>18),"MidsMarks"]=n
#df.loc[(df["MidsMarks"]>18),"MidsMarks"]=df["MidsMarks"].mean()
print(df.isnull())
print(df.isna().sum())
df["MidsMarks"]=df.loc[(df["MidsMarks"]>18),"MidsMarks"]=np.nan
#df=df["MidMarks"].fillna(df["MidMarks"].mean())
#df=df["MidMarks"].fillna(df["MidMarks"].mode()[0])
print(df)