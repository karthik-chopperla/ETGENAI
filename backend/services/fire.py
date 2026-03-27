def calculate_fire(data):
    # Base Time Horizon
    years_to_retirement = data.retirement_age - data.current_age
    if years_to_retirement <= 0:
         return {"error": "Target age must exceed current age.", "trajectory": "Invalid timeline detected."}
         
    # Risk Profile Mapping
    risk_multipliers = {
        "conservative": {"equity_ret": 0.08, "debt_ret": 0.06, "equity_alloc": 0.40},
        "moderate": {"equity_ret": 0.10, "debt_ret": 0.07, "equity_alloc": 0.70},
        "aggressive": {"equity_ret": 0.12, "debt_ret": 0.075, "equity_alloc": 0.85}
    }
    
    profile = risk_multipliers.get(data.risk_profile.lower(), risk_multipliers["moderate"])
    
    # Core Goal: Retina Corpus
    inflated_monthly_expenses = data.post_retirement_expenses * ((1 + data.inflation_rate) ** years_to_retirement)
    yearly_future_expenses = inflated_monthly_expenses * 12
    core_retirement_corpus = yearly_future_expenses / data.withdrawal_rate
    
    # Additional Goals
    aux_goals_corpus = 0.0
    goal_reports = []
    
    for goal in data.goals[:3]: # Max 3
        # Adjust target value based on inflation if it's meant to hold purchasing power
        inflated_target = goal.target_amount * ((1 + data.inflation_rate) ** goal.years)
        aux_goals_corpus += inflated_target
        goal_reports.append({
             "name": goal.name,
             "target": round(inflated_target, 2),
             "years": goal.years
        })
        
    total_required_corpus = core_retirement_corpus + aux_goals_corpus
    
    months = years_to_retirement * 12
    r_eq_monthly = profile["equity_ret"] / 12.0
    r_db_monthly = profile["debt_ret"] / 12.0
    
    # Calculate Future Value of Savings
    fv_equity = data.current_equity_mf * ((1 + profile["equity_ret"]) ** years_to_retirement)
    fv_debt = data.current_ppf_debt * ((1 + profile["debt_ret"]) ** years_to_retirement)
    
    # Calculate Future Value of SIPs (split by allocation)
    equity_sip = data.monthly_investment * profile["equity_alloc"]
    debt_sip = data.monthly_investment * (1 - profile["equity_alloc"])
    
    fv_equity_sip = equity_sip * (((1 + r_eq_monthly) ** months - 1) / r_eq_monthly) * (1 + r_eq_monthly)
    fv_debt_sip = debt_sip * (((1 + r_db_monthly) ** months - 1) / r_db_monthly) * (1 + r_db_monthly)
    
    projected_corpus = fv_equity + fv_debt + fv_equity_sip + fv_debt_sip
    shortfall = max(0, total_required_corpus - projected_corpus)
    
    # Additional required SIP to cover shortfall (using weighted average return)
    blended_monthly_rate = (profile["equity_alloc"] * r_eq_monthly) + ((1 - profile["equity_alloc"]) * r_db_monthly)
    req_monthly_sip_extra = 0.0
    if shortfall > 0:
        req_monthly_sip_extra = shortfall / ((((1 + blended_monthly_rate) ** months - 1) / blended_monthly_rate) * (1 + blended_monthly_rate))
        
    # Programmatic narrative generation
    components = []
    if shortfall == 0:
        components.append(f"Based on a {int(data.inflation_rate*100)}% inflation assumption and a {data.risk_profile} approach, current projections are highly favorable toward successfully reaching ")
    else:
        components.append(f"Assuming a {int(data.inflation_rate*100)}% inflation rate and a {data.risk_profile} investment profile, current projections indicate a market gap in reaching ")
    
    components.append(f"your core combined target of ₹{round(total_required_corpus,0)}")
    
    if req_monthly_sip_extra > 0:
        pct_increase = round((req_monthly_sip_extra / data.monthly_investment) * 100) if data.monthly_investment > 0 else 0
        
        components.append(f". To mathematically bridge this gap by age {data.retirement_age}, an additional SIP of ₹{round(req_monthly_sip_extra, 0)} is indicated.")
        
        if pct_increase > 100 or data.monthly_investment == 0:
            components.append(f" Since this requires a massive {pct_increase}% jump, making it directly is often unrealistic. ")
            components.append(f"Instead, at your current pace, the goal is challenging but achievable with gradual, staged increases. ")
            # 3-step phased plan string
            step1 = round(req_monthly_sip_extra * 0.3, 0)
            step2 = round(req_monthly_sip_extra * 0.6, 0)
            step3 = round(req_monthly_sip_extra, 0)
            components.append(f"<br><br><strong>Recommended Phased Approach:</strong><br>")
            components.append(f"• <strong>Step 1 (Immediate):</strong> Increase SIP by an achievable ₹{step1} next month.<br>")
            components.append(f"• <strong>Step 2 (Mid-term):</strong> Step up the SIP by another ₹{step2 - step1} as your income grows.<br>")
            components.append(f"• <strong>Step 3 (Final Target):</strong> You can realistically reach the full target SIP level (adding ₹{step3} total) over the next 3–5 years with expected career/income growth.")
        else:
            components.append(f" This represents a {pct_increase}% increase from your current baseline. You can realistically reach this SIP level over the next 1-3 years with standard income growth.")
    else:
         components.append(f". Your current trajectory comfortably covers your future needs with a healthy surplus margin.")
         
    narrative = "".join(components)
        
    return {
         "years_to_retirement": years_to_retirement,
         "inflated_monthly_expenses": round(inflated_monthly_expenses, 2),
         "required_corpus": {
              "core_retirement": round(core_retirement_corpus, 2),
              "auxiliary_goals": round(aux_goals_corpus, 2),
              "total": round(total_required_corpus, 2)
         },
         "projected_corpus": round(projected_corpus, 2),
         "shortfall": round(shortfall, 2),
         "goals_breakdown": goal_reports,
         "recommendation": {
              "additional_sip_needed": round(req_monthly_sip_extra, 2),
              "total_target_sip": round(data.monthly_investment + req_monthly_sip_extra, 2),
              "explanation": narrative,
              "allocation_hint": f"Maintain {int(profile['equity_alloc']*100)}% equity, {int((1-profile['equity_alloc'])*100)}% debt."
         }
    }
