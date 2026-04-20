import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import pickle

# Load dataset
df = pd.read_excel("employee_attrition_500.xlsx")

# Convert Yes/No → 1/0
df["Attrition"] = df["Attrition"].map({"Yes":1, "No":0})
df["OverTime"] = df["OverTime"].map({"Yes":1, "No":0})

# Convert categorical columns
df = pd.get_dummies(df, columns=["Department", "JobRole"], drop_first=True)

# Features & target
X = df.drop(["Attrition", "EmployeeID"], axis=1)
y = df["Attrition"]

# Train test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# Model
model = RandomForestClassifier()
model.fit(X_train, y_train)

# Save model
pickle.dump(model, open("attrition_model.pkl", "wb"))
pickle.dump(X.columns, open("attrition_columns.pkl", "wb"))

print("Model trained successfully!")