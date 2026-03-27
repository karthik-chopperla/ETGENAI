# AI Money Mentor

A full-stack financial advisory system built for the ET GenAI Hackathon. It goes beyond calculators — it reasons about your financial situation and tells you what to do first, how much, by when, and why.

---

## What This Is

Most personal finance tools give you a number. This one gives you a plan.

AI Money Mentor aggregates five financial dimensions — health, tax, retirement, mutual funds, and life events — and then applies a priority-based decision engine to generate a single, reasoned action plan. The system never advises you to invest before fixing foundational gaps. It explains its reasoning in plain language, not just outputs.

---

## Design Philosophy

Every recommendation answers four questions:

- **What to do** — specific action, not a category
- **How much** — a concrete number, not a range
- **By when** — a deadline or timeline
- **Why it matters** — the financial logic, explained plainly

The system follows a strict priority order: safety before efficiency, efficiency before growth. A user with no emergency fund will never be told to start a SIP first.

---

## Features

### Financial Health Score

Calculates a weighted 0–100 score across six dimensions: savings rate, emergency fund coverage, debt burden, insurance status, investment discipline, and age-adjusted adequacy. Each dimension produces a priority signal (High / Medium / Low) with a specific corrective action and an impact estimate.

### Tax Wizard

Side-by-side comparison of Old vs New regime taxes for Indian taxpayers. Runs a marginal sensitivity analysis — for each deduction section (80C, 80D, HRA, NPS 80CCD, Home Loan Interest), it shows exactly how much more you save by deploying the next rupee there. Handles Section 87A rebate scenarios where tax liability drops to zero. Flags unused deduction headroom and recommends specific instruments.

### FIRE Planner

Inflation-adjusted retirement corpus calculation with support for multiple concurrent goals (education, home purchase, etc.). Supports three risk profiles (Conservative, Moderate, Aggressive) with different equity/debt allocation ratios. When the required SIP exceeds what's feasible in one step, it switches to a phased step-up plan — three concrete milestones instead of one unrealistic number.

### Mutual Fund Portfolio X-Ray

Fetches live NAV data from MFAPI (no API key required). Analyzes portfolio overlap using representative fund category holdings to flag false diversification. Highlights high TER exposure and suggests consolidation where appropriate.

> Note: Overlap analysis uses representative holdings data since real-time stock-level fund holdings are restricted to paid data providers. NAV data is fetched live.

### Unified Advisor Engine

Takes the outputs of all four modules and produces a single prioritized action plan. The priority order is fixed:

1. Financial Safety — emergency fund, insurance
2. Financial Leakage — debt reduction, tax inefficiency
3. Wealth Creation — FIRE corpus, SIP growth, portfolio cleanup

The engine also generates a one or two line interpretation of your overall financial posture and explains why certain actions rank above others. This is the part that makes it feel like a conversation with an advisor rather than a report from a calculator.

### What-If Simulation

All inputs are live. Changing your SIP amount, retirement age, or any deduction immediately recalculates and surfaces the delta — "Retirement moves forward by 2 years" or "Tax drops by ₹5,000." This feedback loop was a deliberate design choice to make optimizations feel tangible, not abstract.

### Life Event Advisor

Handles one-time events — bonus, unexpected expense, salary increment. Instead of a fixed formula, it reads your current emergency fund gap ratio and debt burden ratio and calculates an optimal split across Emergency Fund, Debt Repayment, and Investment. Each allocation is accompanied by the reasoning behind the split percentage.

---

## Architecture

```
Frontend (Vanilla HTML/JS or React + Vite)
        |
        | HTTP / REST
        |
FastAPI Backend
  ├── /api/health          → health.py
  ├── /api/tax             → tax.py
  ├── /api/fire            → fire.py
  ├── /api/mf              → mf.py
  ├── /api/advisor/summary → advisor.py (aggregator)
  └── /api/advisor/life-event → advisor.py (life events)
        |
        | HTTP (requests)
        |
MFAPI — mfapi.in (free, no auth)
```

---

## Project Structure

```
ai_money_mentor/
├── backend/
│   ├── main.py              # FastAPI app, routes, static file serving
│   ├── models.py            # Pydantic request/response schemas
│   └── services/
│       ├── advisor.py       # Priority engine + life event processor
│       ├── fire.py          # Retirement corpus planner
│       ├── health.py        # Financial health score
│       ├── mf.py            # Mutual fund NAV fetch + overlap analysis
│       └── tax.py           # Tax regime comparison + sensitivity analysis
├── frontend/                # Vanilla HTML/CSS/JS (served by FastAPI)
│   ├── index.html
│   ├── style.css
│   └── app.js
├── frontend-new/            # React + Vite + TypeScript frontend
│   ├── src/
│   │   ├── App.tsx
│   │   ├── main.tsx
│   │   └── index.css
│   ├── package.json
│   └── vite.config.ts
├── requirements.txt
└── .gitignore
```

---

## Tech Stack

**Backend**

| | |
|---|---|
| Python 3.11+ | Core language |
| FastAPI 0.111.0 | REST API + static file serving |
| Pydantic 2.7.1 | Data validation and schema enforcement |
| Uvicorn 0.29.0 | ASGI server |
| Requests 2.31.0 | HTTP client for MFAPI |

**Frontend**

| | |
|---|---|
| Vanilla HTML / CSS / JS | Primary frontend, zero build step, served by FastAPI |
| React 18 + TypeScript + Vite | Modern frontend in `frontend-new/` |

**External APIs**

| | |
|---|---|
| mfapi.in | Free mutual fund NAV API — no key required |

The entire system runs without any paid API dependencies.

---

## Running Locally

This section covers everything from download to a working browser session. Follow the steps for your operating system.

---

### Step 1 — Check Prerequisites

Before anything, verify these are installed on your machine.

**Check Python version (must be 3.11 or higher):**
```bash
python --version
```
Expected output: `Python 3.11.x` or higher. If not installed, download from [python.org](https://www.python.org/downloads/).

**Check Git:**
```bash
git --version
```
Expected output: `git version 2.x.x`. If not installed, download from [git-scm.com](https://git-scm.com/).

**Check Node.js (only needed if you want the React frontend):**
```bash
node --version
npm --version
```
Expected output: `v18.x.x` and `9.x.x` or higher. Download from [nodejs.org](https://nodejs.org/) if missing.

---

### Step 2 — Download the Project

```bash
git clone https://github.com/karthik-chopperla/FinanceAgent.git
cd FinanceAgent
```

You should now be inside a folder called `FinanceAgent` with this structure visible:
```
backend/   frontend/   frontend-new/   requirements.txt   .gitignore   README.md
```

---

### Step 3 — Set Up Python Environment

Creating a virtual environment keeps dependencies isolated from your system Python.

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

After activation, your terminal prompt will show `(venv)` at the start. That confirms it worked.

**Install dependencies:**
```bash
pip install -r requirements.txt
```

Expected output (last few lines):
```
Successfully installed fastapi-0.111.0 uvicorn-0.29.0 pydantic-2.7.1 requests-2.31.0 ...
```

---

### Step 4 — Start the Backend Server

Run this from inside the `FinanceAgent` folder with your virtual environment active:

```bash
uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
```

Expected output:
```
INFO:     Will watch for changes in these directories: ['...']
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
INFO:     Started reloader process [...]
INFO:     Started server process [...]
INFO:     Application startup complete.
```

Open your browser and go to: **http://localhost:8000**

You should see the AI Money Mentor interface load immediately. The vanilla frontend is bundled with the backend — no separate frontend server needed for this option.

---

### Step 5 — Verify the API is Working

Open a new terminal tab (keep the server running) and run:

```bash
curl -X POST http://localhost:8000/api/health \
  -H "Content-Type: application/json" \
  -d '{
    "age": 30,
    "monthly_income": 150000,
    "monthly_expenses": 80000,
    "savings_amount": 500000,
    "emergency_fund_months": 3,
    "insurance_status": true,
    "total_debt": 1000000,
    "emi": 20000,
    "has_long_term_investments": true
  }'
```

**Windows (PowerShell):**
```powershell
Invoke-RestMethod -Uri "http://localhost:8000/api/health" `
  -Method POST `
  -ContentType "application/json" `
  -Body '{
    "age": 30,
    "monthly_income": 150000,
    "monthly_expenses": 80000,
    "savings_amount": 500000,
    "emergency_fund_months": 3,
    "insurance_status": true,
    "total_debt": 1000000,
    "emi": 20000,
    "has_long_term_investments": true
  }'
```

You should get back a JSON response with a health score, grade, and recommended actions. If you see that, the entire system is working.

---

### Step 6 — Open Swagger UI (Optional but Recommended)

Go to **http://localhost:8000/docs**

This gives you an interactive interface to test every API endpoint without writing any code. You can fill in the request body and hit "Execute" to see live responses from each module.

---

### Optional — React Frontend (Hot Reload Dev Mode)

If you want to run the React + TypeScript frontend instead:

Keep the FastAPI backend running on port 8000, then open a second terminal:

```bash
cd frontend-new
npm install
npm run dev
```

Expected output:
```
  VITE v5.x.x  ready in xxx ms

  ➜  Local:   http://localhost:5173/
  ➜  Network: use --host to expose
```

Open **http://localhost:5173** — changes you make to frontend code will hot-reload instantly.

---

### Stopping the Server

Press `Ctrl + C` in the terminal where the server is running. To deactivate the virtual environment:

```bash
deactivate
```

---

### Troubleshooting

**`ModuleNotFoundError: No module named 'backend'`**
Make sure you are running uvicorn from the root `FinanceAgent/` folder, not from inside `backend/`.

```bash
# Wrong
cd backend
uvicorn main:app --reload

# Correct
cd FinanceAgent
uvicorn backend.main:app --reload
```

**`Address already in use` on port 8000**
Another process is using port 8000. Either stop that process or run on a different port:
```bash
uvicorn backend.main:app --reload --port 8001
```
Then open `http://localhost:8001`.

**`pip install` fails with permissions error on macOS/Linux**
Use `pip3` instead of `pip`, or prefix with `python3 -m pip install -r requirements.txt`.

**Virtual environment not activating on Windows**
Run PowerShell as Administrator and execute:
```powershell
Set-ExecutionPolicy RemoteSigned
```
Then try `venv\Scripts\activate` again.

---

### Getting Started

The backend serves the frontend automatically from `/`.

```bash
uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
```

Open `http://localhost:8000`

**Option B — React frontend with hot reload**

Start the FastAPI backend as above, then in a separate terminal:

```bash
cd frontend-new
npm install
npm run dev
```

Open `http://localhost:5173`

**Option C — API only (Swagger UI)**

```bash
uvicorn backend.main:app --reload
```

Open `http://localhost:8000/docs`

---

## API Reference

All endpoints accept and return `application/json`.

### POST /api/health

```json
{
  "age": 30,
  "monthly_income": 150000,
  "monthly_expenses": 80000,
  "savings_amount": 500000,
  "emergency_fund_months": 3,
  "insurance_status": true,
  "total_debt": 2000000,
  "emi": 25000,
  "has_long_term_investments": true
}
```

### POST /api/tax

```json
{
  "annual_salary": 1500000,
  "investment_80c": 100000,
  "insurance_80d": 25000,
  "hra": 200000,
  "home_loan_interest": 150000,
  "nps_80ccd": 50000
}
```

### POST /api/fire

```json
{
  "current_age": 30,
  "retirement_age": 55,
  "current_equity_mf": 500000,
  "current_ppf_debt": 200000,
  "monthly_investment": 30000,
  "post_retirement_expenses": 60000,
  "inflation_rate": 0.06,
  "market_return": 0.10,
  "withdrawal_rate": 0.04,
  "risk_profile": "moderate",
  "goals": [
    { "name": "Child Education", "target_amount": 2000000, "years": 15 }
  ]
}
```

### POST /api/mf

```json
{
  "holdings": [
    { "scheme_code": "119551", "units": 100.5 },
    { "scheme_code": "120503", "units": 200.0 }
  ]
}
```

### POST /api/advisor/summary

```json
{
  "health_score": 72,
  "health_actions": ["Get term life insurance"],
  "emergency_gap": 150000,
  "tax_missed_deductions": ["80C not fully utilized"],
  "tax_suggested_instruments": ["ELSS"],
  "fire_shortfall": 10000000,
  "fire_sip_needed": 8500,
  "mf_insights": [],
  "monthly_savings": 25000
}
```

### POST /api/advisor/life-event

```json
{
  "event_type": "bonus",
  "amount": 500000,
  "current_savings": 300000,
  "current_debt": 1500000,
  "current_emergency_months": 2.5,
  "emi": 30000,
  "monthly_income": 150000
}
```

**Sample response:**

```json
{
  "event_processed": "bonus",
  "total_amount": 500000,
  "allocations": [
    {
      "category": "Emergency Fund",
      "amount": 325000,
      "reason": "With a partial safety net in place, a 65/35 split builds reserves while reducing debt drag."
    },
    {
      "category": "Debt Repayment",
      "amount": 175000,
      "reason": "Secondary deployment per the calculated optimal split."
    }
  ]
}
```

---

## Key Implementation Notes

**Priority engine logic (`advisor.py`)**

The `generate_unified_summary` function applies a fixed priority hierarchy — safety tasks always rank above efficiency tasks, which always rank above growth tasks. The ordering is enforced by construction, not configuration. The function also produces a one-sentence interpretation of the user's current posture and explains why the top priority was placed first, before listing any action items.

**Phased SIP planning (`fire.py`)**

When the required additional SIP exceeds 100% of the current SIP, a one-shot recommendation is not generated. Instead, the system produces a three-stage milestone plan: 30%, 60%, and 100% of the gap, timed to align with expected income growth. This avoids recommendations that users cannot act on.

**Sensitivity analysis (`tax.py`)**

For each deduction section, the engine calculates the marginal tax saving from fully utilizing the remaining headroom. This tells users not just that they have unused deductions, but which one gives the highest return per rupee deployed.

**Life event allocation (`advisor.py`)**

The allocation split is determined by two ratios calculated from live inputs: the emergency fund gap ratio (current months / 6) and the EMI-to-income ratio. The combination of these two values maps to one of four split patterns. The logic is explicit and traceable — no black box.

---

## Configuration

**FIRE planner defaults** (`models.py`)

```python
inflation_rate: float = 0.06      # 6% annual inflation
market_return: float = 0.10       # 10% blended return
withdrawal_rate: float = 0.04     # 4% safe withdrawal rate
risk_profile: str = "moderate"
```

**Risk profile return + allocation assumptions** (`fire.py`)

| Profile | Equity Return | Debt Return | Equity Allocation |
|---|---|---|---|
| Conservative | 8% | 6% | 40% |
| Moderate | 10% | 7% | 70% |
| Aggressive | 12% | 7.5% | 85% |

**Life event allocation thresholds** (`advisor.py`)

| Emergency Fund Gap Ratio | Split |
|---|---|
| Below 0.3 (critical) | 80% Emergency Fund / 20% Debt |
| 0.3 to 0.6 (partial) | 65% Emergency Fund / 35% Debt |
| EMI exceeds 30% of income | 30% Emergency Fund / 70% Debt |
| Balanced | 50% / 50% |

---

## Contributing

1. Fork the repository
2. Create a branch: `git checkout -b feature/your-feature`
3. Commit: `git commit -m 'Add your feature'`
4. Push: `git push origin feature/your-feature`
5. Open a pull request

**Guidelines:**
- Service functions should be pure — no side effects, no global state
- All monetary values in INR
- Every API response should include a human-readable explanation, not just numbers
- No paid API dependencies for core features

---

## License

MIT License. See [LICENSE](LICENSE) for details.

---

## Author

Karthik Chopperla — [github.com/karthik-chopperla](https://github.com/karthik-chopperla)

---

*Built for the ET GenAI Hackathon. Uses MFAPI (mfapi.in) for live mutual fund data. All financial logic is rule-based and deterministic — no LLM calls, no hallucinations.*
"# MoneySaver" 
