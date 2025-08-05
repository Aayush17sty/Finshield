# ml_model.py
from models import AssessInput, AssessOutput, Explanation
from datetime import datetime


def predict_default_risk(data: AssessInput) -> AssessOutput:
    # Placeholder logic; replace with real ML inference
    explanation = Explanation(
        top_factors=["credit_history", "applicant_income", "success_rate"],
        shap_values={"credit_history": 0.1, "applicant_income": -0.05, "success_rate": -0.02}
    )
    return AssessOutput(
        user_id=data.user_id,
        risk_score=0.72,
        default_probability=0.15,
        risk_category="Medium",
        explanation=explanation,
        confidence_interval=(0.12, 0.18),
        timestamp=datetime.utcnow()
    )
