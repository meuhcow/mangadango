import pandas as pd

df = pd.read_csv("data.csv")

# keep only useful columns
keep_cols = ["title", "description", "tags", "rating", "year", "cover"]
df = df[[col for col in keep_cols if col in df.columns]]

df = df.dropna(subset=["title"])
df["description"] = df["description"].fillna("")
df["tags"] = df["tags"].fillna("")

df.to_csv("cleaned_titles.csv", index=False)
print("Cleaned file saved.")