import pandas as pd
from sklearn.tree import DecisionTreeClassifier, export_text, plot_tree
from sklearn.preprocessing import OrdinalEncoder
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("Playing Tennis Dataset (1).csv")

# Clean spaces
df = df.apply(lambda col: col.str.strip() if col.dtype == "object" else col)

# Split features and target
y = df["PlayTennis"]
x = df.drop("PlayTennis", axis=1)

# Select categorical columns
cat_cols = x.columns[x.dtypes == 'object'].tolist()

# Encoder (safe for unseen values too)
encoder = OrdinalEncoder(handle_unknown='use_encoded_value', unknown_value=-1)

# Fit + transform training data
x.loc[:, cat_cols] = encoder.fit_transform(x[cat_cols])

# Train model
model = DecisionTreeClassifier(criterion='entropy', random_state=42)
model.fit(x, y)

# Rules
rules = export_text(model, feature_names=x.columns)
print("\nRules:\n", rules)

# Tree plot
plt.figure(figsize=(12, 8))
plot_tree(model, feature_names=x.columns, class_names=model.classes_, filled=True)
plt.show()

# ---------------- PREDICTION ----------------

# Input
outlook = input("Input outlook: ").strip()
temp = input("Enter temperature: ").strip()
humidity = input("Enter humidity: ").strip()
wind = input("Enter wind: ").strip()

# Create dataframe
new_sample = pd.DataFrame({
    "Outlook": [outlook],
    "Temp": [temp],
    "Humidity": [humidity],
    "Wind": [wind]
})

# Clean input
new_sample = new_sample.apply(lambda col: col.str.strip() if col.dtype == "object" else col)

# Ensure same column order
new_sample = new_sample[x.columns]

# Encode input
new_sample.loc[:, cat_cols] = encoder.transform(new_sample[cat_cols])

# Predict
result = model.predict(new_sample)

print("\nPrediction:", result[0])