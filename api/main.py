# main.py
from fastapi import FastAPI
from models import AssessInput, AssessOutput
from ml_model import predict_default_risk

app = FastAPI()

@app.post("/api/v1/assess-risk", response_model=AssessOutput)
def assess_risk(data: AssessInput):
    return predict_default_risk(data)
