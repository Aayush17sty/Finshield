# models.py
from pydantic import BaseModel
from typing import List, Dict, Tuple
from datetime import datetime


class Explanation(BaseModel):
    top_factors: List[str]
    shap_values: Dict[str, float]


class AssessInput(BaseModel):
    user_id: str
    gender: str
    age_group: str
    state: str
    loan_id: str
    married: bool
    dependents: int
    education: str
    self_employed: bool
    applicant_income: float
    coapplicant_income: float
    loan_amount: float
    loan_term: int
    credit_history: int
    property_area: str
    os: str
    daily_usage_minutes: float
    monthly_data_gb: float
    network_provider: str
    is_postpaid: bool
    num_transactions: int
    total_spent: float
    avg_transaction_amount: float
    success_rate: float
    residential_consumption_mu: float
    commercial_consumption_mu: float
    industrial_consumption_mu: float


class AssessOutput(BaseModel):
    user_id: str
    risk_score: float
    default_probability: float
    risk_category: str
    explanation: Explanation
    confidence_interval: Tuple[float, float]
    timestamp: datetime
