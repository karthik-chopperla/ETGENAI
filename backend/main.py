from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import os
from pydantic import ValidationError

from backend.models import (
    HealthScoreRequest, TaxWizardRequest, FirePlannerRequest, 
    MFPortfolioRequest, LifeEventRequest
)
# Re-define MasterAdvisorInput here to avoid circular dep if needed, or import from advisor if defined there.
from backend.services.advisor import MasterAdvisorInput

from backend.services.health import calculate_health_score
from backend.services.tax import calculate_tax
from backend.services.fire import calculate_fire
from backend.services.mf import fetch_mf_portfolio
from backend.services.advisor import generate_unified_summary, process_life_event

app = FastAPI(title="AI Money Mentor V2")

frontend_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "frontend")
app.mount("/static", StaticFiles(directory=frontend_path), name="static")

@app.get("/")
def read_root():
    return FileResponse(os.path.join(frontend_path, "index.html"))

@app.post("/api/health")
def api_health(data: HealthScoreRequest):
    return calculate_health_score(data)

@app.post("/api/tax")
def api_tax(data: TaxWizardRequest):
    return calculate_tax(data)

@app.post("/api/fire")
def api_fire(data: FirePlannerRequest):
    return calculate_fire(data)

@app.post("/api/mf")
def api_mf(data: MFPortfolioRequest):
    return fetch_mf_portfolio(data)

@app.post("/api/advisor/summary")
def api_advisor_summary(data: MasterAdvisorInput):
    return generate_unified_summary(data)

@app.post("/api/advisor/life-event")
def api_advisor_life_event(data: LifeEventRequest):
    return process_life_event(data)
