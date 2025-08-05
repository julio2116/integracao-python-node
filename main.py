from fastapi import FastAPI
from datetime import datetime, timezone
import pandas as pd

app = FastAPI()

@app.get("/")
def root():
    return {"msg": "Servidor FastAPI rodando com sucesso!"}

@app.get("/info")
def info():
    return{"server_time": f"{datetime.now(timezone.utc)}", "other": f"{datetime.now()}"}

@app.get("/dataframe")
def dataframe():
    df = pd.read_csv('data.csv')
    return{"result" : f"{df.to_string()}"}