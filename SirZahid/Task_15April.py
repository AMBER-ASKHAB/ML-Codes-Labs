import pandas as pd
from sklearn.preprocessing import OrdinalEncoder, MinMaxScaler,StandardScaler
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split,GridSearchCV
from sklearn.metrics import  accuracy_score
data = {
    # 'Temp' : [32, 17, 19, 20,45, 34, 23, 12, 34, 56, 34, 23, 34,23],
    'Outlook':     ['Sunny','Sunny','Overcast','Rain','Rain','Rain','Overcast','Sunny','Sunny','Rain','Sunny','Overcast','Overcast','Rain'],
    'Temperature': ['Hot','Hot','Hot','Mild','Cool','Cool','Cool','Mild','Cool','Mild','Mild','Mild','Hot','Mild'],
    'Humidity':    ['High','High','High','High','Normal','Normal','Normal','High','Normal','Normal','Normal','High','Normal','High'],
    'Wind':        ['Weak','Strong','Weak','Weak','Weak','Strong','Strong','Weak','Weak','Weak','Strong','Strong','Weak','Strong'],
    'PlayTennis':  ['No','No','Yes','Yes','Yes','No','Yes','No','Yes','Yes','Yes','Yes','Yes','No']
}
df = pd.DataFrame(data)
X = df.drop('PlayTennis', axis=1)
y = df['PlayTennis'].map({'Yes': 1, 'No': 0})
columnTransformer = ColumnTransformer(transformers=[
    ('categorical',OrdinalEncoder(),['Outlook','Temperature','Humidity','Wind']),
    # ('scaler',MinMaxScaler(),['Temp']),
])
# x_transformed = columnTransformer.fit_transform(X)
# print(x_transformed)
# encoder = OrdinalEncoder()
# X_tranform = encoder.fit_transform(X)
# minScaler = MinMaxScaler()
X_train, X_test, Y_train, Y_test = train_test_split(X, y, random_state=56, test_size=0.3)
# dtModel = DecisionTreeClassifier(criterion='entropy', max_depth=4,
#                                  min_samples_split=6,
#                                  min_samples_leaf=3)
dtModel = DecisionTreeClassifier()
mlPipeline = Pipeline(steps=[
    ('preprocessing',columnTransformer),
    ('training',dtModel)
])
params = {
    'training__criterion':['gini','entropy'],
    'training__max_depth' : [1,2,3,4,5,6,7],
    'training__min_samples_split':[2,3,4,5,6,7,8,9],
    'training__min_samples_leaf':[2,3,5,7]
}
gridCVModel = GridSearchCV(
    mlPipeline,param_grid=params,cv=3,scoring='accuracy'
)
gridCVModel.fit(X_train,Y_train)
print('best params : ', gridCVModel.best_params_)
# print('best params : ', gridCVModel.best_params_)
bestPipeline = gridCVModel.best_estimator_
y_pred_train = bestPipeline.predict(X_train)
print('Training Accuracy : ', accuracy_score(Y_train, y_pred_train))
y_pred_test = bestPipeline.predict(X_test)
print('Testing Accuracy : ', accuracy_score(Y_test, y_pred_test))
newSample = pd.DataFrame({
    # 'Temp' : [32],
    'Outlook' : ['Sunny'],
    'Temperature' : ['Cool'],
    'Humidity':['Normal'],
    'Wind':['Weak']
})
print('Prediction : ', bestPipeline.predict(newSample))



# mlPipeline.fit(X_train,Y_train)
# y_pred_train = mlPipeline.predict(X_train)
# print('Training Accuracy : ', accuracy_score(Y_train, y_pred_train))
# y_pred_test = mlPipeline.predict(X_test)
# print('Testing Accuracy : ', accuracy_score(Y_test, y_pred_test))
# newSample = pd.DataFrame({
#     'Temp' : [32],
#     'Outlook' : ['Sunny'],
#     'Temperature' : ['Cool'],
#     'Humidity':['Normal'],
#     'Wind':['Weak']
# })
# print('Prediction : ', mlPipeline.predict(newSample))