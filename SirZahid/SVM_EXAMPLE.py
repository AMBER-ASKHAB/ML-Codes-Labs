import pandas as pd
from sklearn.datasets import  load_iris
from sklearn.model_selection import train_test_split,GridSearchCV
from sklearn.svm import SVC,SVR
from sklearn.metrics import accuracy_score
x,y=load_iris(return_X_y=True)
print("X_features",x)
print("Target",y)
print(x)
print(y)
train_x,test_x,train_y,test_y=train_test_split(x,y ,
                                              test_size=0.2,random_state=10)
#data seperation is done by kernel
#linear , poly(when data is curved) , rbf=when data is too much complex, sigmoid=when you need s shape kenel  )
# by default rbf kernel is used instead of others
#degree used in case of polynomial
##Sigmoid is very rarely used

# C is hyperparameter or the penalty value the twisting knob whose value is higher then panelty is higher
svc_model=SVC(kernel='linear',C=7 )
svc_model.fit(train_x,train_y)

t_pred=svc_model.predict(train_x)
t_acc=accuracy_score(train_y,t_pred)
print("train accouracy is: ",t_acc)

pred=svc_model.predict(test_x)
acc=accuracy_score(test_y,pred)
print("accouracy is: ",acc)

#Marginal Planes , soft and hard margins
#Data can t be correctly classified so we have to make a soft svm or classification

#estimator=which algorithm is being used
model=SVC()
t_params={"C":[0.1,0.2,0.3,0.4,0.5,1,2,3,4,5],"kernel":["rbf","sigmoid","linear"]}
gs=GridSearchCV(model,t_params,cv=5)
gs.fit(train_x,train_y)
print("Best params = ",gs.best_params_)
print("Best Scores = ",gs.best_score_)
print("best model = ",gs.best_estimator_)
best_model=gs.best_estimator_

#svc_model=SVC(kernel='linear',C=7 )
best_model.fit(train_x,train_y)

t_pred=best_model.predict(train_x)
t_acc=accuracy_score(train_y,t_pred)
print("train accouracy is: ",t_acc)

pred=best_model.predict(test_x)
acc=accuracy_score(test_y,pred)
print("accouracy is: ",acc)