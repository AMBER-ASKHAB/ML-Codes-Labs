import joblib
from sklearn.datasets import load_iris, load_breast_cancer
from sklearn.linear_model import  LogisticRegression

from sklearn.model_selection import train_test_split
x,y=load_breast_cancer(return_X_y=True)
'''train_x,test_x,train_y,test_y=train_test_split(
    x,y,random_state=20,test_size=0.2
)'''
#penalty concept
#type of panelty 1. L1(ridge) and L2(lasso) and elasticnet(balance)
'''logisticRegression=LogisticRegression(max_iter=100)
logisticRegression.fit(train_x,train_y)'''

'''import joblib
joblib.dump(logisticRegression,"LR.pkl")
print("model saved ")'''
import joblib
model=joblib.load("LR.pkl")
result=model.predict(x[0].reshape(1,-1))
print("result=",result)

result=model.predict_proba(x[0].reshape(1,-1))
print("PROB=",result)
