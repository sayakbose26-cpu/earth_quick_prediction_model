import pandas as pd 
df = pd.read_csv("dataset/earthquake_alert_balanced_dataset.csv")
print(df.columns.to_list())
X = df.drop(columns=["alert"])
y = df["alert"]
print(X.columns.to_list())
print(y.name)
