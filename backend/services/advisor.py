from pydantic import BaseModel

class MasterAdvisorInput(BaseModel):
    health_score: float
    health_actions: list
    emergency_gap: float
    tax_missed_deductions: list
    tax_suggested_instruments: list
    fire_shortfall: float
    fire_sip_needed: float
    mf_insights: list
    monthly_savings: float = 20000.0 # Default if not passed

def generate_unified_summary(data: MasterAdvisorInput):
    # Priority Justification Line
    justification = ""
    if data.emergency_gap > 0 and data.health_score < 60:
        justification = "Your current financial situation shows a high safety gap and foundational vulnerabilities, so the plan strictly prioritizes stability before growth."
    elif data.emergency_gap <= 0 and data.tax_missed_deductions:
        justification = "With your emergency safety net fully funded, the priority mathematically shifts to eliminating high-cost tax leakage to maximize investable surplus."
    elif data.emergency_gap <= 0 and not data.tax_missed_deductions and data.fire_shortfall > 0:
        justification = "Your foundational safety and tax efficiency are optimized; the priority is now entirely focused on compound growth to bridge your retirement shortfall."
    else:
        justification = "Your baseline financials are stable, allowing a balanced approach to optimization."

    all_tasks = []

    # Level 1: Financial Safety
    if data.emergency_gap > 0:
        monthly = data.monthly_savings if data.monthly_savings > 0 else 10000
        months = round(data.emergency_gap / monthly)
        all_tasks.append({
            "title": "Build Emergency Reserve",
            "target": f"₹{round(data.emergency_gap, 0)}",
            "action": f"Allocate ₹{round(monthly, 0)} per month to a liquid fund.",
            "timeline": f"~{months} months" if months > 0 else "Immediate",
            "reason": "A fully funded emergency reserve prevents you from liquidating equity at a loss or taking high-interest debt during unexpected life events."
        })
        
    for action in data.health_actions:
        if "insurance" in action.lower() or "coverage" in action.lower():
            all_tasks.append({
                "title": "Secure Insurance Coverage",
                "target": "Adequate Policy Coverage",
                "action": "Allocate ₹1,500 - ₹3,000 per month for premiums.",
                "timeline": "Next 30 Days",
                "reason": "Insurance forms the bedrock of financial planning by protecting your accumulated assets from catastrophic medical or life events."
            })
            break

    # Level 2: Financial Leakage (Tax)
    if data.tax_missed_deductions:
        # Summing missed deductions if any
        # Format from tax.py: "Opportunity to optimize tax outflow: Consider deploying an additional ₹X under Section 80C and ₹Y under Section 80CCD(1B)..."
        # We can extract the numbers if we want but keeping it simple
        all_tasks.append({
            "title": "Optimize Tax Efficiency",
            "target": "Max Available Deductions",
            "action": "Deploy monthly SIPs into tax-shield instruments (ELSS/NPS).",
            "timeline": "Before March 31",
            "reason": "Tax leakage directly erodes your real returns. Maximizing structural tax shields provides a guaranteed boost to your net wealth."
        })

    # Level 3: Long-term Growth
    if data.fire_shortfall > 0:
        all_tasks.append({
            "title": "Bridge Retirement Shortfall",
            "target": f"₹{round(data.fire_shortfall, 0)} Market Gap",
            "action": f"Increase SIPs by ₹{round(data.fire_sip_needed, 0)} per month.",
            "timeline": "Progressive (Next 3-5 Years)",
            "reason": "Incremental increases to your SIP now compound significantly over time, ensuring your time horizon holds."
        })
        
    has_overlap = any("Overlap" in insight for insight in data.mf_insights)
    if has_overlap:
        all_tasks.append({
            "title": "Resolve Portfolio Overlap",
            "target": "Streamlined Mutual Fund Holdings",
            "action": "Consolidate overlapping active/index funds.",
            "timeline": "Next 60 Days",
            "reason": "Holding the same underlying stocks across multiple funds creates a false sense of diversification while inflating your total expense ratio (TER)."
        })

    top_priorities = all_tasks[:2]
    next_steps = all_tasks[2:5]

    if not top_priorities:
        top_priorities.append({
            "title": "Maintain Current Trajectory",
            "target": "Continuous Compounding",
            "action": "Continue your current automated investments and debt-free behavior per month.",
            "timeline": "Ongoing",
            "reason": "Consistency is the ultimate driver of wealth. Your current systems are fully optimized."
        })

    return {
        "interpretation_summary": justification,
        "top_priorities": top_priorities,
        "next_steps": next_steps
    }

def process_life_event(data):
    allocation_plan = []
    
    ef_gap_ratio = data.current_emergency_months / 6.0
    debt_burden_ratio = data.emi / data.monthly_income if data.monthly_income > 0 else 0
    
    has_ef_need = ef_gap_ratio < 1.0
    has_debt_need = data.current_debt > 0
    
    ef_pct = 0.0
    debt_pct = 0.0
    reason_text = ""
    
    if has_ef_need and has_debt_need:
        if ef_gap_ratio < 0.3:
            ef_pct = 0.80
            debt_pct = 0.20
            reason_text = "Allocating fully to your emergency fund would maximize safety, but splitting 80/20 ensures debt interest does not compound aggressively while still solving your immediate liquidity crisis."
        elif ef_gap_ratio < 0.6:
            ef_pct = 0.65
            debt_pct = 0.35
            reason_text = "With a partial safety net in place, a 65/35 split dynamically builds your reserves while materially reducing long-term debt drag."
        elif debt_burden_ratio > 0.3:
            debt_pct = 0.70
            ef_pct = 0.30
            reason_text = "Your debt EMI is severely constraining your monthly cash flow. A 70/30 split prioritizes deleveraging to free up income while lightly topping off emergency reserves."
        else:
            ef_pct = 0.50
            debt_pct = 0.50
            reason_text = "Both your debt burden and safety net gaps are moderate. A balanced 50/50 approach optimizes psychological comfort and mathematical efficiency."
    elif has_ef_need:
        ef_pct = 1.0
        reason_text = "With zero high-interest debt, accelerating full emergency funding is the mathematical priority before investing."
    elif has_debt_need:
        debt_pct = 1.0
        reason_text = "With a fully secured safety net, 100% debt elimination yields the highest risk-free guaranteed return."
    else:
        # No debt, EF is full
        pass

    remaining = data.amount
    
    if ef_pct > 0:
        val = remaining * ef_pct
        allocation_plan.append({"category": "Emergency Fund", "amount": round(val, 0), "reason": reason_text})
        
    if debt_pct > 0:
        val = remaining * debt_pct
        if len(allocation_plan) == 1:
            # We already have ef reason, no need to duplicate large string, just state secondary chunk logic
            allocation_plan.append({"category": "Debt Repayment", "amount": round(val, 0), "reason": "Secondary deployment per the calculated optimal split."})
        else:
            allocation_plan.append({"category": "Debt Repayment", "amount": round(val, 0), "reason": reason_text})
            
    if not has_ef_need and not has_debt_need:
        allocation_plan.append({"category": "Investment Suite", "amount": round(remaining, 0), "reason": "Your foundations are rock solid. 100% of this windfall accelerates your long-term compounding engine."})
         
    return {
         "event_processed": data.event_type,
         "total_amount": data.amount,
         "allocations": allocation_plan
    }
