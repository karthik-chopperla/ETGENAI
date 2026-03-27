# 💰 AI Money Mentor

> **ET GenAI Hackathon Project** — An intelligent, agent-like financial advisory system that provides dynamic, human-like guidance across financial health, tax planning, FIRE retirement, mutual fund portfolio analysis, and adaptive life-event planning.

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.11+-blue?style=for-the-badge&logo=python" />
  <img src="https://img.shields.io/badge/FastAPI-0.111.0-green?style=for-the-badge&logo=fastapi" />
  <img src="https://img.shields.io/badge/React-18-61DAFB?style=for-the-badge&logo=react" />
  <img src="https://img.shields.io/badge/Vite-5-646CFF?style=for-the-badge&logo=vite" />
  <img src="https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge" />
</p>

---

## 📚 Table of Contents

- [Overview](#-overview)
- [Features](#-features)
- [Architecture](#-architecture)
- [Project Structure](#-project-structure)
- [Tech Stack](#-tech-stack)
- [Getting Started](#-getting-started)
  - [Prerequisites](#prerequisites)
  - [Backend Setup](#backend-setup)
  - [Frontend Setup](#frontend-setup)
  - [Running the Application](#running-the-application)
- [API Reference](#-api-reference)
- [Key Modules Explained](#-key-modules-explained)
- [How It Works](#-how-it-works)
- [Configuration](#-configuration)
- [Contributing](#-contributing)
- [License](#-license)

---

## 🌟 Overview

AI Money Mentor is a **full-stack financial advisory web application** that goes beyond simple calculators. It acts as a personalized AI financial advisor by applying **adaptive, rule-based decision engines** to deliver prioritized, traceable action plans based on your unique financial situation.

> 💡 **This system doesn't just calculate your finances — it prioritizes your financial life like a real advisor would.**

### What makes it different?

| Traditional Finance Apps | AI Money Mentor |
|---|---|
| Generic advice | Personalized, context-aware guidance |
| Static calculations | Dynamic, reasoning-driven outputs |
| Single-domain tools | Unified cross-domain advisory engine |
| "Invest ₹X" | "Here's *why* you should invest ₹X *now*, and here's the phased plan" |

---

### Design Philosophy

Every recommendation answers four questions:

| Question | Example |
|---|---|
| **What to do** | Increase SIP into ELSS |
| **How much** | ₹8,500/month additional |
| **By when** | Before March 31 |
| **Why it matters** | Tax leakage directly erodes real returns |

- Advice is **actionable, not theoretical** — no vague suggestions like "invest more".
- Avoids recommending growth before **foundational safety is secured**.
- Avoids overwhelming users with unrealistic numbers using **phased planning**.

---

## ✨ Features

### 🏥 Financial Health Score
- Calculates a composite **0–100 financial health score** based on savings rate, emergency fund coverage, debt burden, insurance status, and investment discipline.
- Generates diagnostic reasons with **priority-based severity signals** (High / Medium / Low priority).
- Recommends specific corrective actions with impact estimates.

### 🧾 Tax Wizard (Indian Tax Regime)
- **Side-by-side comparison** of Old vs New tax regimes for Indian taxpayers.
- **Granular sensitivity analysis** to show exactly how each additional rupee of deduction (80C, 80D, HRA, NPS 80CCD, Home Loan Interest) reduces your tax liability.
- Handles **Section 87A rebate scenarios**, where tax liability becomes zero for eligible income levels — demonstrating true domain depth.
- Proactively identifies **missed deduction opportunities** and recommends optimal tax-shield instruments.

### 🔥 FIRE Planner (Financial Independence, Retire Early)
- Multi-goal retirement corpus calculation with **inflation-adjusted projections**.
- Supports **three risk profiles**: Conservative, Moderate, Aggressive with different equity/debt allocation ratios.
- **Phased SIP step-up recommendations** for large shortfalls — instead of demanding an unrealistic jump, it gives a practical 3-step increase plan.
- Uses a **phased SIP growth strategy** when required investment exceeds feasible limits, preventing unrealistic one-shot recommendations.
- Tracks auxiliary financial goals (child's education, home purchase, etc.) alongside core retirement corpus.

### 📊 Mutual Fund Portfolio X-Ray
- Fetches live NAV data from **MFAPI (free, no API key needed)**.
- Detects **potential overlap across funds using representative holdings** to flag false diversification.
- Provides fund-level insights with allocation suggestions and TER warnings.

> ⚠️ **Note:** Overlap analysis is based on representative holdings of fund categories (mock dataset), since real-time stock-level holdings APIs are paid/restricted. NAV data is fetched live.

### 🧠 Unified Advisor Engine
- Aggregates outputs from Health, Tax, FIRE, and MF modules into a **single coherent action plan**.
- Introduces a **priority-based decision engine** — users are never advised to invest before fixing foundational risks:
  1. 🛡️ **Financial Safety** — Emergency Fund, Insurance coverage
  2. 🔧 **Financial Leakage** — Debt burden, Tax inefficiency
  3. 📈 **Wealth Creation** — FIRE corpus, SIP growth, MF optimization
- Generates a **human-readable interpretation layer** that summarizes the user's overall financial condition in 1–2 lines and explains *why* certain priorities come first — making it feel like AI reasoning, not a calculator.

### 🔄 What-If Simulation Engine
- Dynamically recalculates all outputs as users adjust any input (savings, retirement age, deductions, SIP amount).
- Shows real-time impact such as:
  - *"Tax reduced by ₹5,000"* when NPS contribution increases
  - *"Retirement accelerated by 2 years"* when SIP rises by ₹5,000/month
- This **live feedback loop** is a major differentiator over static financial tools.

### ⚡ Life Event Advisor
- Handles one-time financial events: **bonus, unexpected expense, salary raise**.
- Dynamically calculates optimal allocation split (Emergency Fund vs Debt Repayment vs Investment) based on current financial state ratios.
- Provides **transparent reasoning** for every allocation decision (e.g., "80/20 split because your emergency fund gap ratio is below 0.3").

---

## 🏗 Architecture

```
┌─────────────────────────────────────────────────────┐
│                   FRONTEND                         │
│  ┌─────────┐  ┌──────────┐  ┌─────────────────┐   │
│  │ Vanilla │  │  React + │  │  Real-Time Forms │   │
│  │ HTML/JS │  │  Vite TS │  │  & Dashboards    │   │
│  └────┬────┘  └────┬─────┘  └────────┬─────────┘   │
│       └────────────┴────────────────┘              │
│                     │ HTTP/REST                     │
└─────────────────────┼───────────────────────────────┘
                       │
┌─────────────────────▼───────────────────────────────┐
│                  FASTAPI BACKEND                    │
│  ┌─────────────────────────────────────────────┐   │
│  │              API Routes                     │   │
│  │  /api/health  /api/tax   /api/fire          │   │
│  │  /api/mf      /api/advisor/summary          │   │
│  │               /api/advisor/life-event       │   │
│  └──────────────────┬──────────────────────────┘   │
│                      │                              │
│  ┌───────────────────▼──────────────────────────┐  │
│  │           Intelligence Services              │  │
│  │  ┌──────────┐ ┌───────┐ ┌──────┐ ┌───────┐  │  │
│  │  │ health.py│ │tax.py │ │fire  │ │ mf.py │  │  │
│  │  │          │ │       │ │ .py  │ │       │  │  │
│  │  └────┬─────┘ └───┬───┘ └──┬───┘ └──┬────┘  │  │
│  │       └──────────┬┘        └──────┘        │  │
│  │                  │                          │  │
│  │           ┌──────▼──────┐                  │  │
│  │           │ advisor.py  │                  │  │
│  │           │(Master Engine)                 │  │
│  │           └─────────────┘                  │  │
│  └──────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────┘
                       │
              ┌────────▼────────┐
              │  MFAPI (Free)   │
              │ mfapi.in/mf/... │
              └─────────────────┘
```

---

## 📁 Project Structure

```
ai_money_mentor/
│
├── backend/                        # Python FastAPI backend
│   ├── main.py                     # App entrypoint, route definitions, static serving
│   ├── models.py                   # Pydantic data models & request schemas
│   └── services/
│       ├── advisor.py              # Unified advisor engine + life event processor
│       ├── fire.py                 # FIRE retirement corpus planner
│       ├── health.py               # Financial health score calculator
│       ├── mf.py                   # Mutual fund portfolio X-ray (MFAPI integration)
│       └── tax.py                  # Tax wizard (Old vs New regime comparison)
│
├── frontend/                       # Vanilla HTML/CSS/JS frontend (served by FastAPI)
│   ├── index.html                  # Main HTML shell
│   ├── style.css                   # Stylesheet
│   └── app.js                      # All frontend logic (fetch, rendering, interactivity)
│
├── frontend-new/                   # Modern React + Vite + TypeScript frontend
│   ├── src/
│   │   ├── App.tsx                 # Root component & routing
│   │   ├── main.tsx                # React entry point
│   │   ├── App.css                 # Component styles
│   │   └── index.css               # Global styles
│   ├── public/                     # Static public assets
│   ├── package.json                # Node dependencies & scripts
│   ├── vite.config.ts              # Vite build configuration
│   ├── tsconfig.json               # TypeScript configuration
│   └── eslint.config.js            # ESLint configuration
│
├── requirements.txt                # Python backend dependencies
└── .gitignore                      # Git ignore rules
```

---

## 🛠 Tech Stack

### Backend
| Technology | Version | Purpose |
|---|---|---|
| **Python** | 3.11+ | Core language |
| **FastAPI** | 0.111.0 | REST API framework + static file serving |
| **Pydantic** | 2.7.1 | Data validation & serialization |
| **Uvicorn** | 0.29.0 | ASGI server |
| **Requests** | 2.31.0 | HTTP client for MFAPI calls |

### Frontend (Vanilla)
| Technology | Purpose |
|---|---|
| **HTML5** | Semantic structure |
| **CSS3** | Custom styling & animations |
| **Vanilla JavaScript** | Fetch API, DOM manipulation, all interactivity |

### Frontend (Modern — `frontend-new`)
| Technology | Version | Purpose |
|---|---|---|
| **React** | 18 | Component-based UI framework |
| **TypeScript** | 5 | Type-safe JavaScript |
| **Vite** | 5 | Lightning-fast build tool & dev server |

### External APIs
| API | Cost | Purpose |
|---|---|---|
| **MFAPI (mfapi.in)** | Free | Live mutual fund NAV data |

> ✅ **No paid API keys required.** The entire system runs on zero external API costs.

---

## 🚀 Getting Started

### Prerequisites

- **Python 3.11+** — [Download](https://www.python.org/downloads/)
- **Node.js 18+** (for frontend-new only) — [Download](https://nodejs.org/)
- **Git** — [Download](https://git-scm.com/)

---

### Backend Setup

**1. Clone the repository**
```bash
git clone https://github.com/karthik-chopperla/FinanceAgent.git
cd FinanceAgent
```

**2. Create and activate a virtual environment**
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python -m venv venv
source venv/bin/activate
```

**3. Install Python dependencies**
```bash
pip install -r requirements.txt
```

---

### Frontend Setup (React — `frontend-new`)

```bash
cd frontend-new
npm install
```

> The **vanilla `frontend/`** directory requires no installation — it is served directly by FastAPI as static files.

---

### Running the Application

#### Option A: Full Stack (FastAPI backend + Vanilla frontend)

The backend serves the vanilla frontend automatically at `http://localhost:8000`.

```bash
# From the project root (ai_money_mentor/)
uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
```

Open **http://localhost:8000** in your browser.

#### Option B: React Frontend (Development with Hot Reload)

Run the FastAPI backend as above, then in a separate terminal:

```bash
cd frontend-new
npm run dev
```

The React app will start at **http://localhost:5173** (proxying API calls to FastAPI on port 8000).

#### Option C: API Only (Swagger UI)

```bash
uvicorn backend.main:app --reload
```

Open **http://localhost:8000/docs** for the interactive Swagger API documentation.

---

## 📡 API Reference

All endpoints accept and return `application/json`.

### `POST /api/health` — Financial Health Score

**Request Body:**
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

**Response:**
```json
{
  "score": 72,
  "grade": "B",
  "summary": "Good financial health with room for improvement.",
  "diagnostics": [...],
  "actions": [...]
}
```

---

### `POST /api/tax` — Tax Wizard

**Request Body:**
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

**Response:**
```json
{
  "old_regime_tax": 142500,
  "new_regime_tax": 187500,
  "recommended_regime": "old",
  "savings_with_recommended": 45000,
  "sensitivity_analysis": {...},
  "missed_deductions": [...],
  "suggested_instruments": [...]
}
```

---

### `POST /api/fire` — FIRE Retirement Planner

**Request Body:**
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
    {"name": "Child's Education", "target_amount": 2000000, "years": 15}
  ]
}
```

**Response:**
```json
{
  "years_to_retirement": 25,
  "inflated_monthly_expenses": 257000,
  "required_corpus": {
    "core_retirement": 77100000,
    "auxiliary_goals": 4800000,
    "total": 81900000
  },
  "projected_corpus": 65000000,
  "shortfall": 16900000,
  "recommendation": {
    "additional_sip_needed": 8500,
    "total_target_sip": 38500,
    "explanation": "...",
    "allocation_hint": "Maintain 70% equity, 30% debt."
  }
}
```

---

### `POST /api/mf` — Mutual Fund Portfolio X-Ray

**Request Body:**
```json
{
  "holdings": [
    {"scheme_code": "119551", "units": 100.5},
    {"scheme_code": "120503", "units": 200.0}
  ]
}
```

---

### `POST /api/advisor/summary` — Unified Advisor

**Request Body:**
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

---

### `POST /api/advisor/life-event` — Life Event Advisor

**Request Body:**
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

**Response:**
```json
{
  "event_processed": "bonus",
  "total_amount": 500000,
  "allocations": [
    {
      "category": "Emergency Fund",
      "amount": 325000,
      "reason": "With a partial safety net in place, a 65/35 split dynamically builds your reserves..."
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

## 🧩 Key Modules Explained

### `services/health.py`
Calculates a weighted financial health score across 6 dimensions:
- **Savings Rate** (income - expenses ratio)
- **Emergency Fund Coverage** (n months of expenses covered)
- **Debt Burden** (EMI-to-income ratio)
- **Insurance Status** (binary but weighted)
- **Investment Discipline** (long-term investment presence)
- **Age-adjusted savings adequacy**

### `services/tax.py`
- Computes Old Regime tax after all applicable deductions.
- Computes New Regime tax using the 2024 slab rates.
- Runs a **marginal sensitivity analysis**: for each section (80C, 80D, HRA, etc.), shows how much additional tax saving is possible.
- Identifies sections not fully utilized.

### `services/fire.py`
- Inflation-adjusts target corpus using compound growth.
- Splits SIP investment into equity and debt buckets per risk profile.
- Computes FV of existing savings + ongoing SIPs.
- If shortfall exists and the required SIP jump is >100%, generates a **3-phase step-up plan** with specific ₹ targets at each phase.

### `services/mf.py`
- Calls `https://api.mfapi.in/mf/{scheme_code}` for live NAV.
- Computes portfolio value per holding.
- Checks for active vs. index fund overlap in portfolio.
- Flags high-overlap holdings with a TER warning.

### `services/advisor.py` — The Master Brain
- `generate_unified_summary()`: Takes aggregated metrics from all 4 modules and produces a **ranked list of tasks** (top 2 critical priorities + next 3 steps) with clear reasoning. The priority order — Safety → Leakage → Growth — ensures users are never directed toward investments before foundational risks are resolved.
- Generates a **human-readable interpretation summary**: a 1–2 line natural language explanation of *why* the current priority order was chosen, making the output feel like a real advisor's reasoning, not an automated report.
- `process_life_event()`: Uses financial ratios (EF gap ratio, debt burden ratio) to determine the optimal split — not a fixed formula, but **context-sensitive** allocation logic.

---

## ⚙️ Configuration

Key parameters can be adjusted in each service:

### FIRE Planner Defaults (`models.py`)
```python
inflation_rate: float = 0.06      # 6% inflation
market_return: float = 0.10       # 10% overall market return
withdrawal_rate: float = 0.04     # 4% safe withdrawal rate (SWR rule)
risk_profile: str = "moderate"
```

### Risk Profile Multipliers (`fire.py`)
```python
risk_multipliers = {
    "conservative": {"equity_ret": 0.08, "debt_ret": 0.06, "equity_alloc": 0.40},
    "moderate":     {"equity_ret": 0.10, "debt_ret": 0.07, "equity_alloc": 0.70},
    "aggressive":   {"equity_ret": 0.12, "debt_ret": 0.075, "equity_alloc": 0.85}
}
```

### Life Event Allocation Thresholds (`advisor.py`)
| EF Gap Ratio | Split |
|---|---|
| < 0.3 (critical shortage) | 80% Emergency Fund / 20% Debt |
| 0.3 – 0.6 (partial) | 65% Emergency Fund / 35% Debt |
| Debt burden EMI > 30% income | 30% Emergency Fund / 70% Debt |
| Balanced | 50% Emergency Fund / 50% Debt |

---

## 🤝 Contributing

Contributions are welcome! Here's how:

1. **Fork** the repository
2. **Create** a feature branch: `git checkout -b feature/AmazingFeature`
3. **Commit** your changes: `git commit -m 'Add some AmazingFeature'`
4. **Push** to the branch: `git push origin feature/AmazingFeature`
5. **Open** a Pull Request

### Development Guidelines
- Backend logic should remain **pure functions** (no side effects) in the services layer.
- All monetary values should be returned in **INR (₹)**.
- Add **narrative explanations** (not just numbers) to all API responses.
- The system must remain **API-key-free** for all core features.

---

## 📄 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

---

## 👨‍💻 Author

**Karthik Chopperla**  
GitHub: [@karthik-chopperla](https://github.com/karthik-chopperla)

---

## 🏆 Acknowledgements

- **ET GenAI Hackathon** — The inspiration and context for this project.
- **MFAPI** (`mfapi.in`) — Free, open Mutual Fund NAV API for India.
- **FastAPI** — For making Python API development a joy.
- **4% Rule** — William Bengen's seminal research on safe withdrawal rates.

---

<p align="center">
  Built with ❤️ for smarter financial decisions — because your money deserves a plan, not just a number.
</p>
