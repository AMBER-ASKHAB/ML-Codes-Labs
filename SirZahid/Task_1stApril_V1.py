import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.multiclass import OneVsRestClassifier
from sklearn.metrics import accuracy_score
import joblib

df=pd.read_csv("mobile_sales_dataset.csv")
print(df.head())
x=df.drop(columns=["SalesCategory"])
y=df["SalesCategory"]

x_encoded=pd.get_dummies(x,columns=["Brand"],drop_first=True)
print(x_encoded)

x_train,x_test,y_train,y_test=train_test_split(x_encoded,y,test_size=0.2,random_state=42)
model=LogisticRegression(max_iter=200)
model.fit(x_train,y_train)
ypred=model.predict(x_test)
acc=accuracy_score(y_test,ypred)
print(acc)

joblib.dump(model,"LogisticReg.pkl")
print("model saved ")