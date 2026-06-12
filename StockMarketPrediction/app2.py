import numpy as np
import pandas as pd
import yfinance as yf
import streamlit as st
import matplotlib.pyplot as plt

from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score

st.title("Stock Market Prediction Using Linear Regression")

stock = st.text_input("Enter Stock Symbol", "GOOG")

start = '2015-01-01'
end = '2026-05-07'

df = yf.download(stock, start=start, end=end)

st.subheader("Stock Data")
st.write(df)

df['Prev_Close_1'] = df['Close'].shift(1)
df['Prev_Close_2'] = df['Close'].shift(2)
df['Prev_Close_3'] = df['Close'].shift(3)

# REMOVE NULL VALUES
df.dropna(inplace=True)


X = df[['Prev_Close_1', 'Prev_Close_2', 'Prev_Close_3']]
y = df['Close']

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

model = LinearRegression()

model.fit(X_train, y_train)

predictions = model.predict(X_test)

mae = mean_absolute_error(y_test, predictions)
r2 = r2_score(y_test, predictions)

st.subheader("Model Performance")

st.write("Mean Absolute Error:", mae)
st.write("R2 Score:", r2)

ma_50 = df['Close'].rolling(50).mean()
ma_100 = df['Close'].rolling(100).mean()


st.subheader("Price vs MA50")

fig1 = plt.figure(figsize=(10, 6))

plt.plot(df['Close'], label='Close Price')
plt.plot(ma_50, label='MA50')

plt.xlabel("Date")
plt.ylabel("Price")
plt.legend()

st.pyplot(fig1)

st.subheader("Price vs MA50 vs MA100")

fig2 = plt.figure(figsize=(10, 6))

plt.plot(df['Close'], label='Close Price')
plt.plot(ma_50, label='MA50')
plt.plot(ma_100, label='MA100')

plt.xlabel("Date")
plt.ylabel("Price")
plt.legend()

st.pyplot(fig2)

st.subheader("Actual Price vs Predicted Price")

fig3 = plt.figure(figsize=(10, 6))

plt.plot(y_test.values, label='Actual Price')
plt.plot(predictions, label='Predicted Price')

plt.xlabel("Days")
plt.ylabel("Price")
plt.legend()

st.pyplot(fig3)

st.subheader("Next Day Predicted Closing Price")

last_3_days = np.array([
    df['Close'].values[-1],
    df['Close'].values[-2],
    df['Close'].values[-3]
]).reshape(1, -1)

next_day_prediction = model.predict(last_3_days)

st.write("Predicted Next Closing Price:", next_day_prediction[0])