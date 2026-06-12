import numpy as np
import pandas as pd
import yfinance as yf
import streamlit as st
import matplotlib.pyplot as plt

from keras.models import Sequential
from keras.layers import Dense, Dropout, LSTM
from sklearn.preprocessing import MinMaxScaler

# -----------------------------------
# PAGE SETTINGS
# -----------------------------------
st.set_page_config(
    page_title="Stock Market Predictor",
    layout="wide"
)

# -----------------------------------
# TITLE
# -----------------------------------
st.title("📈 Stock Market Prediction Using LSTM")

st.write(
    "This project predicts stock closing prices using "
    "Deep Learning (LSTM) and historical stock market data."
)

# -----------------------------------
# USER INPUT
# -----------------------------------
stock = st.text_input("Enter Stock Symbol", "GOOG")

start = '2012-01-01'
end = '2022-12-21'

# -----------------------------------
# DOWNLOAD DATA
# -----------------------------------
df = yf.download(stock, start=start, end=end)

# FIX YFINANCE COLUMN ISSUE
df.columns = df.columns.get_level_values(0)

# RESET INDEX
df.reset_index(inplace=True)

# -----------------------------------
# SHOW DATA
# -----------------------------------
st.subheader("📊 Stock Data")
st.dataframe(df.tail(10))

# -----------------------------------
# MOVING AVERAGES
# -----------------------------------
df['MA50'] = df['Close'].rolling(50).mean()
df['MA100'] = df['Close'].rolling(100).mean()
df['MA200'] = df['Close'].rolling(200).mean()

# -----------------------------------
# GRAPH 1
# -----------------------------------
st.subheader("📉 Price vs MA50")

fig1 = plt.figure(figsize=(12, 6))

plt.plot(df['Close'], label='Close Price')
plt.plot(df['MA50'], label='MA50')

plt.xlabel("Time")
plt.ylabel("Price")
plt.legend()

st.pyplot(fig1)

# -----------------------------------
# GRAPH 2
# -----------------------------------
st.subheader("📉 Price vs MA50 vs MA100")

fig2 = plt.figure(figsize=(12, 6))

plt.plot(df['Close'], label='Close Price')
plt.plot(df['MA50'], label='MA50')
plt.plot(df['MA100'], label='MA100')

plt.xlabel("Time")
plt.ylabel("Price")
plt.legend()

st.pyplot(fig2)

# -----------------------------------
# GRAPH 3
# -----------------------------------
st.subheader("📉 Price vs MA100 vs MA200")

fig3 = plt.figure(figsize=(12, 6))

plt.plot(df['Close'], label='Close Price')
plt.plot(df['MA100'], label='MA100')
plt.plot(df['MA200'], label='MA200')

plt.xlabel("Time")
plt.ylabel("Price")
plt.legend()

st.pyplot(fig3)

# -----------------------------------
# PREPARE DATA
# -----------------------------------
data = df[['Close']]

# TRAIN TEST SPLIT
train_size = int(len(data) * 0.80)

data_train = data[:train_size]
data_test = data[train_size:]

# SCALE DATA
scaler = MinMaxScaler(feature_range=(0, 1))

data_train_scaled = scaler.fit_transform(data_train)

# -----------------------------------
# CREATE TRAINING DATA
# -----------------------------------
x_train = []
y_train = []

for i in range(100, data_train_scaled.shape[0]):
    x_train.append(data_train_scaled[i-100:i])
    y_train.append(data_train_scaled[i, 0])

x_train = np.array(x_train)
y_train = np.array(y_train)

# -----------------------------------
# BUILD LSTM MODEL
# -----------------------------------
model = Sequential()

model.add(LSTM(units=50, activation='relu', return_sequences=True,
               input_shape=(x_train.shape[1], 1)))

model.add(Dropout(0.2))

model.add(LSTM(units=60, activation='relu', return_sequences=True))

model.add(Dropout(0.3))

model.add(LSTM(units=80, activation='relu', return_sequences=True))

model.add(Dropout(0.4))

model.add(LSTM(units=120, activation=False))

model.add(Dropout(0.5))

model.add(Dense(units=1))

# COMPILE MODEL
model.compile(
    optimizer='adam',
    loss='mean_squared_error'
)

# -----------------------------------
# TRAIN MODEL
# -----------------------------------
with st.spinner("Training LSTM Model..."):

    model.fit(
        x_train,
        y_train,
        epochs=10,
        batch_size=32,
        verbose=1
    )

st.success("Model Trained Successfully!")

# -----------------------------------
# PREPARE TEST DATA
# -----------------------------------
past_100_days = data_train.tail(100)

final_df = pd.concat([past_100_days, data_test],
                     ignore_index=True)

final_df_scaled = scaler.transform(final_df)

# -----------------------------------
# CREATE TEST DATA
# -----------------------------------
x_test = []
y_test = []

for i in range(100, final_df_scaled.shape[0]):
    x_test.append(final_df_scaled[i-100:i])
    y_test.append(final_df_scaled[i, 0])

x_test = np.array(x_test)
y_test = np.array(y_test)

# -----------------------------------
# PREDICTIONS
# -----------------------------------
predictions = model.predict(x_test)

# INVERSE SCALE
scale_factor = 1 / scaler.scale_[0]

predictions = predictions * scale_factor
y_test = y_test * scale_factor

# -----------------------------------
# ACTUAL VS PREDICTED
# -----------------------------------
st.subheader("📈 Original Price vs Predicted Price")

fig4 = plt.figure(figsize=(12, 6))

plt.plot(y_test, label='Original Price')
plt.plot(predictions, label='Predicted Price')

plt.xlabel("Time")
plt.ylabel("Price")
plt.legend()

st.pyplot(fig4)

# -----------------------------------
# NEXT DAY PREDICTION
# -----------------------------------
st.subheader("🔮 Next Day Predicted Closing Price")

last_100_days = final_df_scaled[-100:]

last_100_days = np.array(last_100_days)

last_100_days = np.reshape(
    last_100_days,
    (1, last_100_days.shape[0], 1)
)

next_day_prediction = model.predict(last_100_days)

next_day_prediction = next_day_prediction * scale_factor

st.success(
    f"Predicted Next Closing Price: ${next_day_prediction[0][0]:.2f}"
)