"""Wellbeing Score API: serves the saved model and the 3D frontend."""
from pathlib import Path

import joblib
import pandas as pd
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

BASE = Path(__file__).parent
MODEL_PATH = BASE / "model" / "Mental_Health_Model.pkl"
if not MODEL_PATH.exists():
    raise FileNotFoundError("Copy Mental_Health_Model.pkl into the model/ folder first.")
MODEL = joblib.load(MODEL_PATH)

# The 11 country groups the notebook used: the top countries plus "Other".
COUNTRIES = ["India", "USA", "Canada", "Australia", "UK", "Germany",
             "Mexico", "Turkey", "France", "Spain", "Other"]

OPTIONS = {
    "Stress_Level": ["Low", "Medium", "High", "Very High"],
    "Gender": ["Female", "Male"],
    "Academic_Level": ["High School", "Undergraduate", "Graduate"],
    "Most_Used_Platform": ["Facebook", "Instagram", "KakaoTalk", "LINE", "LinkedIn", "Snapchat",
                           "TikTok", "Twitter", "VKontakte", "WeChat", "WhatsApp", "YouTube"],
    "Purpose_Of_Use": ["Education", "Entertainment", "Networking", "News"],
    "Country": COUNTRIES,
}

app = FastAPI(title="Wellbeing Score")
app.mount("/static", StaticFiles(directory=BASE / "static"), name="static")


class StudentInput(BaseModel):
    Age: int = Field(ge=15, le=30)
    Avg_Daily_Usage_Hours: float = Field(ge=0, le=24)
    Daily_Unlocks: int = Field(ge=0, le=1000)
    Study_Hours: float = Field(ge=0, le=24)
    Physical_Activity_Hours: float = Field(ge=0, le=24)
    Sleep_Hours_Per_Night: float = Field(ge=0, le=24)
    Stress_Level: str
    Gender: str
    Academic_Level: str
    Most_Used_Platform: str
    Purpose_Of_Use: str
    Country: str


@app.get("/")
def home():
    return FileResponse(BASE / "static" / "index.html")


@app.get("/api/options")
def options():
    return OPTIONS


@app.post("/api/predict")
def predict(data: StudentInput):
    row = data.model_dump()
    for field, allowed in OPTIONS.items():
        if field != "Country" and row[field] not in allowed:
            raise HTTPException(422, f"{field} must be one of {allowed}")
    country = row.pop("Country")
    row["grp_Country"] = country if country in COUNTRIES else "Other"
    X = pd.DataFrame([row])[list(MODEL.feature_names_in_)]
    score = float(MODEL.predict(X)[0])
    return {"score": round(score, 2)}