import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import CategoricalNB
from sklearn.preprocessing import OrdinalEncoder
import pandas as pd

data=pd.read_csv("Playing Tennis Dataset (1).csv")
print(data.head())
X=data.iloc[:,:-1]
Y=data.iloc[:,-1]
encoder=OrdinalEncoder()
x_encoded=encoder.fit_transform(X)
X_train,X_test,Y_train,Y_test=train_test_split(x_encoded,Y,random_state=42,test_size=0.3)
model=CategoricalNB()
model.fit(X_train,Y_train)
y=pd.DataFrame({
    "Outlook ":["Overcast "],
    "Temp ":["Hot "],
    "Humidity ":["High "],
    "Wind ":["Weak "]
})
print(y)
y=encoder.transform(y)
print(y)
pre=model.predict(y)
print(pre)


