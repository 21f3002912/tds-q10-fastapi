# /// script
# requires-python = ">=3.11"
# dependencies = [
#   "fastapi",
#   "uvicorn",
#   "pandas",
# ]
# ///

from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd
from typing import List, Optional

app = FastAPI()

# Enable CORS for all origins
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["GET"],
    allow_headers=["*"],
)

# Load CSV once at startup
CSV_FILE = "q-fastapi.csv"  # replace with your file name

df = pd.read_csv(CSV_FILE)

# Ensure correct column names
df = df[["studentId", "class"]]


@app.get("/api")
async def get_students(
    class_: Optional[List[str]] = Query(
        default=None,
        alias="class"
    )
):
    filtered_df = df

    if class_:
        filtered_df = df[df["class"].isin(class_)]

    return {
        "students": filtered_df.to_dict(orient="records")
    }


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8000
    )