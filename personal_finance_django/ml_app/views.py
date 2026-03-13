import os
import joblib
from pathlib import Path
import pandas as pd
from django.conf import settings
from django.shortcuts import render

# =========================
# Load ML model ONCE
# =========================
# Go one level UP from Django project, then into ML_notebook
MODEL_PATH = (
    Path(settings.BASE_DIR).parent
    / 'ML_notebook'
    / 'models'
    / 'final_credit_score_model.pkl'
)

credit_model = joblib.load(MODEL_PATH)

credit_model = joblib.load(MODEL_PATH)


# =========================
# Page Views
# =========================
def home(request):
    return render(request, 'home.html')


def index(request):
    return render(request, 'index.html')


def about(request):
    return render(request, 'about.html')


# =========================
# ML Prediction View
# =========================
def predict_credit_score(request):
    prediction = None

    if request.method == "POST":
        data = {
            'age': int(request.POST.get('age', 0)),
            'gender': request.POST.get('gender', 'None'),
            'education_level': request.POST.get('education_level', 'None'),
            'employment_status': request.POST.get('employment_status', 'None'),
            'job_title': request.POST.get('job_title', 'None'),
            'region': request.POST.get('region', 'None'),
            'monthly_income_usd': float(request.POST.get('monthly_income_usd', 0)),
            'monthly_expenses_usd': float(request.POST.get('monthly_expenses_usd', 0)),
            'savings_usd': float(request.POST.get('savings_usd', 0)),
            'has_loan': request.POST.get('has_loan', 'No'),
            'loan_type': request.POST.get('loan_type', 'None'),
            'loan_amount_usd': float(request.POST.get('loan_amount_usd', 0)),
            'loan_term_months': int(request.POST.get('loan_term_months', 0)),
            'monthly_emi_usd': float(request.POST.get('monthly_emi_usd', 0)),
            'loan_interest_rate_pct': float(request.POST.get('loan_interest_rate_pct', 0)),
            'debt_to_income_ratio': float(request.POST.get('debt_to_income_ratio', 0)),
            'savings_to_income_ratio': float(request.POST.get('savings_to_income_ratio', 0)),
        }

        df = pd.DataFrame([data])
        prediction = int(credit_model.predict(df)[0])

    return render(request, 'predict.html', {'prediction': prediction})
