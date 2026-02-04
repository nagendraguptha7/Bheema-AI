import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib

data = pd.read_csv("exercise_data.csv", header=None)
X = data.iloc[:, :-1]
y = data.iloc[:, -1]

model = RandomForestClassifier(n_estimators=300)
model.fit(X, y)

joblib.dump(model, "exercise_model.pkl")
print("Model trained successfully")
