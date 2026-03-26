from fastapi import FastAPI
import pandas as pd

app = FastAPI()

df = pd.read_csv("../data/cleaned_titles.csv")
df = df.fillna("")

@app.get("/")
def home():
    return {"message": "Backend is running"}

@app.get("/titles")
def get_titles():
    return df.head(20).to_dict(orient="records")

@app.get("/titles/{title_id}")
def get_title(title_id: int):
    if title_id < 0 or title_id >= len(df):
        return {"error": "Title not found"}
    return df.iloc[title_id].to_dict()