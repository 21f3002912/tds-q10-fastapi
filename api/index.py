from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from typing import List, Optional
import pandas as pd
import os

app = FastAPI()

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["GET"],
    allow_headers=["*"],
)

# Locate CSV file in project root
BASE_DIR = os.path.dirname(os.path.dirname(__file__))
CSV_FILE = os.path.join(BASE_DIR, "q-fastapi.csv")

# Load data
df = pd.read_csv(CSV_FILE)

# Keep only required columns
df = df[["studentId", "class"]]


@app.get("/")
async def home():
    return {"message": "FastAPI Student API is running"}


@app.get("/api")
async def get_students(
    class_: Optional[List[str]] = Query(None, alias="class")
):
    filtered_df = df

    if class_:
        filtered_df = df[df["class"].isin(class_)]

    return {
        "students": filtered_df.to_dict(orient="records")
    }