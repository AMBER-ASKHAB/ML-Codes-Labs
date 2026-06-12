import pandas as pd
import matplotlib.pyplot as plt
from sklearn.tree import DecisionTreeClassifier, export_text, plot_tree
dFrame = pd.read_csv('willPurchaseDataset')
# print(dFrame)
dFrame["Age"] = dFrame["Age"].map(
    {'Adult':0,'Old':1,'Teen':2})
dFrame["Salary"] = dFrame["Salary"].map(
    {'Low':0,'High':1})
X = dFrame[["Age","Salary"]]
y = dFrame["WillPurchase"]
# print("Input Features\n",X)
# print("Target\n",y)
# print('X after encoding\n', X)
tModel = DecisionTreeClassifier(criterion='entropy')
tModel.fit(X,y)
rules = export_text(tModel,feature_names=['Age','Salary'])
print('Rules\n',rules)

plt.figure(figsize=(12, 8))
plot_tree(tModel, feature_names=X.columns, class_names=tModel.classes_, filled=True)
plt.show()

# ask user to input age (Adult, Old, Teen)
age = input("Input age (Adult, Old, Teen)")
if age == "Adult":
    age = 0
elif age == 'Old':
    age = 1
else:
    age = 2
# ask user to input salary (Low, High)
salary = input("Input salary (Low, High)")
if salary == "Low":
    salary = 0
else:
    salary = 1
new_sample = pd.DataFrame({
    'Age':[age],
    'Salary':[salary]
})
result = tModel.predict(new_sample)
print('Result : ',result[0])