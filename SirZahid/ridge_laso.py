import pandas as pd
from sklearn.datasets import load_diabetes
from sklearn.linear_model import LinearRegression,Lasso,Ridge
from sklearn.linear_model import LassoCV,RidgeCV
df=load_diabetes()
X=df.data
Y=df.target
print("features ",df.feature_names)
lr=LinearRegression()
lr.fit(X,Y)
lasso=Lasso(alpha=0.1)
lasso.fit(X,Y)

ridge=Ridge(alpha=0.1)
ridge.fit(X,Y)
result=pd.DataFrame({
    "features":df.feature_names,
    "LR ":lr.coef_,
    "Ridge":ridge.coef_,
    "Lasso":lasso.coef_
})

print(result)
lassoCV=LassoCV(cv=5 , max_iter=1000)
lassoCV.fit(X,Y)
print("lasso cv",lassoCV.alpha_)

ridgeCV=RidgeCV(cv=5,alphas=[0.1,0.2,0.3,0.4])
ridgeCV.fit(X,Y)
print("Ridge cv",ridgeCV.alpha_)

