import pandas as pd
from sklearn.model_selection import  train_test_split
from  sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score
from sklearn.ensemble import (RandomForestClassifier,
                              BaggingClassifier,
                              AdaBoostClassifier,
                              GradientBoostingClassifier)
dataset = pd.read_csv('heart.csv')
X = dataset.drop('target', axis=1)
y = dataset["target"]
train_X, test_X, train_Y, test_Y = train_test_split(
    X, y,random_state=42, test_size=0.3)

dtModel = DecisionTreeClassifier(criterion='gini')
dtModel.fit(train_X, train_Y)
dtModelPred = dtModel.predict(test_X)
print("Decision Tree Accuracy : ", accuracy_score(test_Y, dtModelPred))

rfModel = RandomForestClassifier(
    n_estimators=100,bootstrap=True,
    max_depth=4,max_features=5,
    min_samples_split=5, min_samples_leaf=3, random_state=10)
rfModel.fit(train_X, train_Y)
rfModelPred = rfModel.predict(test_X)
print("Randomforest Accuracy : ", accuracy_score(test_Y, rfModelPred))

baggingModel = BaggingClassifier(estimator=DecisionTreeClassifier(criterion='gini'),
                                 n_estimators=50, max_samples=0.9)
baggingModel.fit(train_X, train_Y)
baggingModelPred = baggingModel.predict(test_X)
print("BaggingClassifier Accuracy : ", accuracy_score(test_Y, baggingModelPred))

adaboostModel = AdaBoostClassifier(learning_rate=0.01)
adaboostModel.fit(train_X, train_Y)
adaboostModelPred = adaboostModel.predict(test_X)
print("Adaboost Accuracy : ", accuracy_score(test_Y, adaboostModelPred))

gradientboostModel = GradientBoostingClassifier()
gradientboostModel.fit(train_X, train_Y)
gradientboostModelPred = gradientboostModel.predict(test_X)
print("GradientBoosting Accuracy : ", accuracy_score(test_Y, gradientboostModelPred))