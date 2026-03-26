import pandas as pd
from pathlib import Path

csv_path = Path(__file__).with_name("data.csv")
df = pd.read_csv(csv_path)

print(df.columns.tolist())
print(df.head())
print(df.shape)
print(df.isnull().sum())