import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.multiclass import OneVsRestClassifier
from MachineLearning.SirZahid.Lab17 import x_encoded

df=pd.DataFrame({
    "Size":["l","xl","xxl","s"],
    "Color":["Green","RED","BLUE","GREY"],
    "InStock":[1,0,1,1]
})
x=df.drop(columns=["InStock"])
y=df["InStock"]
print(x)
print(y)

#=========== One Hot Encoding =============
cat_col=df.select_dtypes(["string","object"]).columns
print(cat_col)
xen=pd.get_dummies(x,columns=cat_col,drop_first=True)
#drop_first=True (removed origional ones)
print(xen)
"""
print("ORIGIONAL SHAPE ",x.shape)
print("EnORIGIONAL SHAPE ",xen.shape)"""
#==========================================
train_x,test_x,train_y,test_y=train_test_split(x,y,random_state=42,test_size=0.2)
model=LogisticRegression(max_iter=200)
model.fit(train_x,train_y)

#DUMP THIS MODEL
#Do prediction for other file
new_sample=pd.DataFrame({
    "Size":["l"],
    "Color":["Green"]
})
new_sample_enc=pd.get_dummies(new_sample)
new_sample_enc=new_sample_enc.reindex(columns=xen.columns,fill_value=0)

print(new_sample_enc)
pred=model.predict(new_sample)
print(pred)