import pandas as pd
df=pd.read_csv("../../Practice/jupeterNB/titanic.csv")
print(df)

print("duplicated values\n ",df[df.duplicated()])
print("missing values column \n",df[df.isnull()])
print("sum of missing values \n",df.isnull().sum())

mean=df["Age"].mean()
print("mean", mean)
df["Age"]=df["Age"].fillna(mean)
print(df["Age"])

#to drop d.drop("Name", axis) hori=0,vert=1
df=df.drop("Cabin",axis=1)
print(df)

mode=df["Embarked"].mode()[0]
print("mode ",mode)
df["Embarked"]=df["Embarked"].fillna(mean)
print(df["Embarked"])

df=df.drop(["PassengerId","Name","Ticket"],axis=1)
print("Dropped values \n", df )

df.loc[(df["Sex"]=="male"),"Sex"]="1"
df.loc[(df["Sex"]=="female"),"Sex"]="0"
print(df["Sex"])

#====== normwalization min max ============

colname=["Age","Fare"]

for i in colname:
    minimun = df[i].min()
    maximun = df[i].max()
    df[i]=(df[i]-minimun)/(maximun-minimun)
    print("i=", i ,"df= \n", df[i])


inputFrame=pd.DataFrame()
outputFrame=pd.DataFrame()
outputFrame=df["Survived"]
df=df.drop(["Survived"],axis=1)
inputFrame=df
print("df after  change \n",(inputFrame.head(),outputFrame.head()))
#head(),head(10), tail(), describe()

