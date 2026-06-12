import numpy as np
import pandas as pd
from IPython.core.pylabtools import retina_figure
from sklearn.datasets import load_iris
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB

iris=load_iris()
X=iris.data
Y=iris.target
#X=pd.DataFrame(X)
X_train,X_Test,Y_train,Y_Test=train_test_split(X,Y,test_size=0.2,random_state=42)
model=GaussianNB()
model.fit(X_train,Y_train)
p_val=np.array([[5.1 ,3.5, 1.4, 0.2]])
pred=model.predict(p_val)
print(pred[0])

#Y_Test=pd.DataFrame(Y_Test)
#accuracy = accuracy_score(Y_Test, pred)
#print("Model Accuracy:", round(accuracy, 2))

#=============== SIMPLE LINEAR REGRESSION =================
#y=c+mx
class LinearRegression:
    m=None
    c=None
    def fit(self,x1,y1):
        x1_mean=x1.mean()
        y1_mean=y1.mean()

        m1=(y1-y1_mean)
        m2=(x1-x1_mean)
        value_sum=(m1*m2).sum()
        sq_sum=(m2*m2).sum()
        m=value_sum/sq_sum
        self.m=m
        #c=y'-mx'
        c=(y1_mean)-(m*x1_mean)
        self.c=c

    def predict(self,value):
        y = self.c + (self.m * value)
        return y

obj=LinearRegression()
x1 = pd.DataFrame([70, 75, 80, 89, 83])
y1 = pd.DataFrame([7, 8, 9, 8, 7])

obj.fit(x1,y1)
pred=obj.predict(82)
print(pred)
