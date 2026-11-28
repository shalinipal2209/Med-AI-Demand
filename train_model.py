import pandas as pd
import joblib

from sklearn.ensemble import RandomForestRegressor
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error


df = pd.read_csv("medicine_sales.csv")

df["date"] = pd.to_datetime(df["date"])


df["month"] = df["date"].dt.month
df["day_of_week"] = df["date"].dt.dayofweek


X = df[[
    "medicine",
    "month",
    "day_of_week",
    "price"
]]

y = df["units_sold"]


preprocessor = ColumnTransformer([
    (
        "medicine_encoder",
        OneHotEncoder(handle_unknown="ignore"),
        ["medicine"]
    )
], remainder="passthrough")


model = Pipeline([
    ("preprocessor", preprocessor),
    ("regressor", RandomForestRegressor(
        n_estimators=100,
        random_state=42
    ))
])

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42
)


model.fit(X_train, y_train)


predictions = model.predict(X_test)

error = mean_absolute_error(y_test, predictions)

print("Model trained successfully!")
print("Mean Absolute Error:", round(error, 2))


joblib.dump(model, "model.pkl")

print("Model saved successfully!")
