import joblib
import pandas as pd

df=pd.read_csv("mobile_sales_dataset.csv")
print(df.head())
x=df.drop(columns=["SalesCategory"])
y=df["SalesCategory"]
x_encoded=pd.get_dummies(x,columns=["Brand"],drop_first=True)
model=joblib.load("LogisticReg.pkl")
mobile_input={
"Brand":["Samsung"],
"RAM":[4],
"Storage":[64],
"Battery":[4000],
"Price":[25000],
}
sample=pd.DataFrame(mobile_input)
new_sample_enc=pd.get_dummies(sample)
new_sample_enc=new_sample_enc.reindex(columns=x_encoded.columns,fill_value=0)
print("new sample: ",new_sample_enc)
result=model.predict(new_sample_enc)
print("result=",result)
