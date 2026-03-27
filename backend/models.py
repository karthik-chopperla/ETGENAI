from pydantic import BaseModel, Field
from typing import List, Optional

class HealthScoreRequest(BaseModel):
    age: int = Field(..., gt=0)
    monthly_income: float = Field(..., ge=0)
    monthly_expenses: float = Field(..., ge=0)
    savings_amount: float = Field(..., ge=0)
    emergency_fund_months: float = Field(..., ge=0)
    insurance_status: bool
    total_debt: float = Field(..., ge=0)
    emi: float = Field(..., ge=0)
    has_long_term_investments: bool = Field(default=False)

class TaxWizardRequest(BaseModel):
    annual_salary: float = Field(..., ge=0)
    investment_80c: float = Field(default=0.0, ge=0)
    insurance_80d: float = Field(default=0.0, ge=0)
    hra: float = Field(default=0.0, ge=0)
    home_loan_interest: float = Field(default=0.0, ge=0)
    nps_80ccd: float = Field(default=0.0, ge=0)

class FinancialGoal(BaseModel):
    name: str
    target_amount: float
    years: int

class FirePlannerRequest(BaseModel):
    current_age: int = Field(..., gt=0)
    retirement_age: int = Field(..., gt=0)
    current_equity_mf: float = Field(default=0.0, ge=0)
    current_ppf_debt: float = Field(default=0.0, ge=0)
    monthly_investment: float = Field(..., ge=0)
    post_retirement_expenses: float = Field(..., ge=0)
    inflation_rate: float = Field(default=0.06, ge=0, le=0.2)
    market_return: float = Field(default=0.10, ge=0.01, le=0.3)
    withdrawal_rate: float = Field(default=0.04, ge=0.01, le=0.2)
    risk_profile: str = Field(default="moderate") # conservative, moderate, aggressive
    goals: List[FinancialGoal] = []

class MFHolding(BaseModel):
    scheme_code: str
    units: float = Field(..., gt=0)

class MFPortfolioRequest(BaseModel):
    holdings: List[MFHolding]

class LifeEventRequest(BaseModel):
    event_type: str # "bonus", "expense", "raise"
    amount: float
    current_savings: float
    current_debt: float
    current_emergency_months: float
    emi: float = 0.0
    monthly_income: float = 100000.0
