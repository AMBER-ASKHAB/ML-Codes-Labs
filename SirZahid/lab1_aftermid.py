from sklearn.datasets import fetch_california_housing
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt
#from matplotlib.pyplot import plot as plt
from sklearn.model_selection import train_test_split
data=fetch_california_housing()


x=data.data
y=data.target
x=x[:,0].reshape(-1,1)

xtrain,xtest,ytrain,ytest=train_test_split(x,y,test_size=0.3,random_state=10)
model=LinearRegression()
model.fit(xtrain,ytrain)
print(xtest)
value=[[5.2783]]
ypred=model.predict(value)
print(ypred)


#plt.plot(xtest,ypred)
#print("y intercept ",model.intercept_)
#print("coff",model.coef_)

#plt.scatter(xtrain,ytrain,c="blue")
#plt.scatter(xtest,ytest,c="red")
#plt.show()
