from sklearn.preprocessing import OrdinalEncoder
import pandas as pd
from sklearn.datasets import load_iris
from sklearn.tree import DecisionTreeClassifier, export_text, plot_tree
import matplotlib.pyplot as plt

iris=load_iris()
x=iris.data
y=iris.target
feature_names = iris.feature_names
x=pd.DataFrame(x,columns=feature_names)
print(x)
x.to_csv("iris")
print(y)

print(x.isnull().sum())

model=DecisionTreeClassifier()
model.fit(x,y)
rules = export_text(model,feature_names=x.columns)
print('Rules\n',rules)

plt.figure(figsize=(12,8))
plot_tree(model,feature_names=x.columns,class_names=["0","1","2"])
plt.show()
new_sample=pd.DataFrame({
    "sepal length (cm)":[1.2],
    "sepal width (cm)":[3.5],
    "petal length (cm)":[1.4],
    "petal width (cm)":[0.2]
})
result = model.predict(new_sample)
print('Result : ',result)