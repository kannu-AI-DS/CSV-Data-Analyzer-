import pandas as pd

df = pd.read_csv("data.csv")
print(df.describe())
print("\nMissing values:\n", df.isnull().sum())
