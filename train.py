
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import MinMaxScaler
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
import lightgbm as lgb
import joblib

df = pd.read_csv("dataset/earthquake_alert_balanced_dataset.csv")

print(df.columns.to_list())

X = df.drop(columns=["alert"])
y = df["alert"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

numerical_feature = X.select_dtypes(
    include=["int64", "float64"]
).columns.to_list()

numerical_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", MinMaxScaler())
])

preprocessor = ColumnTransformer([
    ("num", numerical_pipeline, numerical_feature)
])

model = Pipeline([
    ("preprocessor", preprocessor),
    ("lgb", lgb.LGBMClassifier(
        n_estimators=500,
        learning_rate=0.05,
        max_depth=4,
        random_state=42
    ))
])

print("Training started...")

model.fit(X_train, y_train)

y_pred = model.predict(X_test)

cs = classification_report(y_test, y_pred)

print("Classification Report:")
print(cs)

joblib.dump(model, "earthquick.pkl")

print("Model saved successfully")
