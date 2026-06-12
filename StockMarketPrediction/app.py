import numpy as np
import pandas as pd
import yfinance as yf
from keras.models import load_model
import streamlit as st
import matplotlib.pyplot as plt

model = load_model(r"C:\Users\AmberAskhab\PycharmProjects\MachineLearning\MachineLearning\STOCK PREDICTION MODEL .keras")
st.header("STOCK MARKET PREDICTOR ")
stock=st.text_input("Enter Stock Symbol","GOOG")
start='2012-01-01'
end='2022-12-21'
df=yf.download(stock,start,end)

st.subheader("Stock Data")
st.write(df)

data_train=pd.DataFrame(df.Close[0:int(len(df)*0.80)])
data_test=pd.DataFrame(df.Close[int(len(df)*0.80):len(df)])
from sklearn.preprocessing import MinMaxScaler
scalar=MinMaxScaler(feature_range=(0,1))

pas_100_days=data_train.tail(100)
data_test=pd.concat([pas_100_days,data_test],ignore_index=True)
data_test_scale=scalar.fit_transform(data_test)

st.subheader("PRICE VS MA50 ")
ma_50_days=df.Close.rolling(50).mean()
fig1=plt.figure(figsize=(10,8))
plt.plot(ma_50_days,'r')
plt.plot(df.Close,'g')
st.pyplot(fig1)

st.subheader("PRICE VS MA50 VS MA100")
ma_100_days=df.Close.rolling(100).mean()
fig2=plt.figure(figsize=(10,8))
plt.plot(ma_50_days,'r')
plt.plot(ma_100_days,'b')
plt.plot(df.Close,'g')
st.pyplot(fig2)

st.subheader("PRICE VS MA50 VS MA100")
ma_200_days=df.Close.rolling(200).mean()
fig3=plt.figure(figsize=(10,8))
plt.plot(ma_100_days,'b')
plt.plot(ma_200_days,'r')
plt.plot(df.Close,'g')
st.pyplot(fig3)

x=[]
y=[]
for i in range(100,data_test_scale.shape[0]):
    x.append(data_test_scale[i-100:i])
    y.append(data_test_scale[i,0])
x,y=np.array(x),np.array(y)


predict=model.predict(x)
scale=1/scalar.scale_
predict=predict*scale
y=y*scale

st.subheader("ORIGINAL PRICE VS PREDICTED PRICE")
fig4=plt.figure(figsize=(10,8))
plt.plot(predict,'r',label="Original Price")
plt.plot(y,'g',label="Predicted Price")
plt.xlabel("Time")
plt.ylabel("Price")
plt.show()
st.pyplot(fig4)