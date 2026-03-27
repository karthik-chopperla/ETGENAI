def calculate_health_score(data):
    # 1. Emergency Fund Score (Target: 6 months of expenses)
    ef_target = data.monthly_expenses * 6
    current_ef = data.emergency_fund_months * data.monthly_expenses
    ef_gap = max(0, ef_target - current_ef)
    ef_score = min(100, (current_ef / ef_target * 100) if ef_target > 0 else 100)
    
    # 2. Insurance Score
    ins_score = 100 if data.insurance_status else 0
    
    # 3. Debt Health (EMI to Income)
    debt_score = 0
    if data.monthly_income > 0:
        dti = data.emi / data.monthly_income
        if dti == 0:
            debt_score = 100
        elif dti > 0.5:
            debt_score = 0
        else:
            debt_score = 100 - (dti / 0.5) * 100
    else:
        debt_score = 0 if data.emi > 0 else 100
        
    # 4. Savings Behavior
    savings_score = 0
    savings_ratio = 0
    savings_gap = 0
    if data.monthly_income > 0:
        target_savings = data.monthly_income * 0.20
        savings_gap = max(0, target_savings - data.savings_amount)
        savings_ratio = data.savings_amount / data.monthly_income
        savings_score = min(100, (savings_ratio / 0.2) * 100)
        
    # 5. Spending Discipline (Target >= 50% needs)
    spending_discipline_score = 0
    if data.monthly_income > 0:
        spending_ratio = data.monthly_expenses / data.monthly_income
        if spending_ratio > 0.8:
            spending_discipline_score = 0
        else:
            spending_discipline_score = min(100, ((0.8 - spending_ratio) / 0.3) * 100)
    elif data.monthly_expenses == 0:
        spending_discipline_score = 100

    # 6. Goal Preparedness
    goal_score = 100 if data.has_long_term_investments else 0

    total_score = (ef_score + ins_score + debt_score + savings_score + spending_discipline_score + goal_score) / 6.0
    
    # Dynamic Action Outputs
    actions = []
    if ef_gap > 0:
        progress_pct = round((current_ef / ef_target) * 100) if ef_target > 0 else 0
        progress_str = f"You’ve completed {progress_pct}% of your baseline emergency fund target. "
        
        months_to_fund = round(ef_gap / data.savings_amount, 1) if data.savings_amount > 0 else 0
        
        if data.savings_amount > 0:
            base_msg = progress_str + f"Consider allocating towards the remaining ₹{round(ef_gap,0)} gap. At your current savings rate, this takes {months_to_fund} months to secure. "
            if months_to_fund > 24:
                 accelerated_savings = data.savings_amount * 1.2 # 20% increase
                 fast_months = round(ef_gap / accelerated_savings, 1)
                 base_msg += f"However, if you increase your savings allocation by 20%, your safety timeline drops significantly to {fast_months} months."
            actions.append(base_msg)
        else:
            actions.append(progress_str + f"Building an emergency fund of ₹{round(ef_gap,0)} is a key priority. This provides a crucial safety net for unexpected expenses without relying on borrowing.")
    if ins_score == 0:
         actions.append("Priority: Acquiring comprehensive health and term insurance is recommended to protect your family's financial stability and current assets.")
    if savings_gap > 0:
         pct_increase_needed = round((savings_gap / data.savings_amount) * 100) if data.savings_amount > 0 else 100
         actions.append(f"Consider optimizing expenses to increase your monthly savings by ~{min(pct_increase_needed, 30)}% (₹{round(savings_gap,0)} target). Reaching the 20% optimal benchmark sustainably accelerates your long-term wealth creation.")
         
    return {
         "total_score": round(total_score, 1),
         "breakdown": {
              "emergency_fund": round(ef_score, 1),
              "insurance_coverage": round(ins_score, 1),
              "debt_management": round(debt_score, 1),
              "savings_rate": round(savings_score, 1),
              "spending_discipline": round(spending_discipline_score, 1),
              "goal_preparedness": round(goal_score, 1)
         },
         "computed_targets": {
              "emergency_gap_in_rs": round(ef_gap, 2),
              "savings_gap_in_rs": round(savings_gap, 2)
         },
         "actions": actions
    }
