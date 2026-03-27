def calculate_tax(data):
    # Old Regime Calculations
    old_standard_deduction = 50000
    capped_80c = min(data.investment_80c, 150000)
    capped_80ccd_nps = min(data.nps_80ccd, 50000) # Section 80CCD(1B)
    capped_home_loan = min(data.home_loan_interest, 200000)
    
    total_old_deductions = old_standard_deduction + capped_80c + capped_80ccd_nps + data.insurance_80d + data.hra + capped_home_loan
    old_taxable = max(0, data.annual_salary - total_old_deductions)
    
    # Old Slabs (simplistic updated mapping)
    old_slabs = [
        {"max": 250000, "rate": 0.0},
        {"max": 500000, "rate": 0.05},
        {"max": 1000000, "rate": 0.20},
        {"max": float('inf'), "rate": 0.30}
    ]

    def compute_slabs(income, slabs):
        tax = 0
        breakdown = []
        prev_limit = 0
        for slab in slabs:
            chunk = min(income, slab["max"]) - prev_limit
            if chunk > 0:
                slab_tax = chunk * slab["rate"]
                tax += slab_tax
                breakdown.append({
                    "range": f"₹{int(prev_limit)} to ₹{slab['max'] if slab['max'] != float('inf') else 'Above'}",
                    "amount_in_slab": round(chunk, 2),
                    "rate": f"{int(slab['rate']*100)}%",
                    "tax": round(slab_tax, 2)
                })
            else:
                break
            prev_limit = slab["max"]
            if income <= prev_limit:
                break
        return tax, breakdown
        
    old_base_tax, old_breakdown = compute_slabs(old_taxable, old_slabs)
    if old_taxable <= 500000:
        old_base_tax = 0 # 87A rebate
        old_breakdown.append({"range": "87A Rebate", "amount_in_slab": 0, "rate": "N/A", "tax": -old_base_tax})
    old_tax = old_base_tax * 1.04 # 4% health & education cess

    # New Regime Calculations (Budget 2024 mapping)
    new_standard_deduction = 75000
    new_taxable = max(0, data.annual_salary - new_standard_deduction)
    
    new_slabs = [
        {"max": 300000, "rate": 0.0},
        {"max": 700000, "rate": 0.05},
        {"max": 1000000, "rate": 0.10},
        {"max": 1200000, "rate": 0.15},
        {"max": 1500000, "rate": 0.20},
        {"max": float('inf'), "rate": 0.30}
    ]

    new_base_tax, new_breakdown = compute_slabs(new_taxable, new_slabs)
    if new_taxable <= 700000: # 87A rebate
        new_base_tax = 0
        new_breakdown.append({"range": "87A Rebate", "amount_in_slab": 0, "rate": "N/A", "tax": -new_base_tax})
    new_tax = new_base_tax * 1.04 # Cess
    
    # Master comparison
    tax_saved = abs(old_tax - new_tax)
    monthly_impact = round(tax_saved / 12, 0)
    
    if old_tax < new_tax:
        better_regime = "Old Regime"
        explanation = f"The Old Regime is optimal here, successfully increasing your monthly take-home pay by ₹{monthly_impact} (₹{round(tax_saved, 2)} annually). This saving is risk-free and guaranteed."
    elif new_tax < old_tax:
        better_regime = "New Regime"
        explanation = f"The New Regime is mathematically optimal, actively increasing your monthly take-home by ₹{monthly_impact} (₹{round(tax_saved, 2)} annually). This structured saving is risk-free and guaranteed."
    else:
        better_regime = "Tie (Both Regimes Yield Parity)"
        explanation = "Both regimes produce similar tax outcomes. The New Regime is recommended for its simplicity with no investment lock-in requirements, while the Old Regime may offer structural flexibility if you prefer long-term disciplined investing."

    if better_regime == "New Regime" and new_tax == 0 and data.annual_salary > 0:
        explanation += " Under Section 87A, your computed tax liability drops to zero due to the applicable rebate."
    elif better_regime == "Old Regime" and old_tax == 0 and data.annual_salary > 0:
        explanation += " Utilizing these structural deductions successfully triggers the Section 87A rebate, bringing your final tax liability to absolute zero."
    
    # Recommendations & Instrument Flagging
    missed_deductions = []
    savings_instruments = []
    missed_80c = 0
    missed_nps = 0
    
    if data.investment_80c < 150000:
        missed_80c = 150000 - data.investment_80c
        savings_instruments.append({"name": "ELSS (Equity Linked Savings Scheme)", "liquidity": "3 Years Lock-in", "risk": "High (Market Linked)"})
        savings_instruments.append({"name": "PPF (Public Provident Fund)", "liquidity": "15 Years Lock-in", "risk": "Low (Guaranteed)"})
    if data.nps_80ccd < 50000:
        missed_nps = 50000 - data.nps_80ccd
        savings_instruments.append({"name": "NPS (National Pension System) Tier-1", "liquidity": "Lock-in till age 60", "risk": "Moderate (Market linked)"})
        
    if missed_80c > 0 or missed_nps > 0:
        parts = []
        if missed_80c > 0: parts.append(f"₹{missed_80c} under Section 80C")
        if missed_nps > 0: parts.append(f"₹{missed_nps} under Section 80CCD(1B)")
        missed_deductions.append(f"Opportunity to optimize tax outflow: Consider deploying an additional {' and '.join(parts)} to fully maximize your structural tax shields.")

    # Sensitivity Analysis 
    breakeven_deduction = max(0, new_taxable - old_taxable) if old_tax > new_tax else 0
    sensitivity = ""
    if better_regime == "New Regime":
        diff = old_tax - new_tax
        if diff > 0 and old_taxable <= 1000000:
             req_extra = diff / 0.20 # Approximate 20% bracket fallback
             sensitivity = f"Currently, the Old Regime results in a ₹{round(diff,2)} tax drag. To make it beneficial, you would need roughly ₹{round(req_extra,0)} more in verifiable deductions (like Home Loan interest). Without these, the New Regime preserves more of your monthly liquidity."
    elif better_regime == "Old Regime":
        diff = new_tax - old_tax
        if diff > 0:
             sensitivity = f"The Old Regime successfully preserves ₹{round(diff,2)} of your wealth. Ensure you maintain compliance by actually investing the declared amounts in 80C/NPS; failing to do so will revert the mathematical advantage back to the New Regime."

    return {
        "old_regime": {
            "taxable_income": round(old_taxable, 2),
            "tax_payable": round(old_tax, 2),
            "effective_tax_rate": round((old_tax / data.annual_salary) * 100, 2) if data.annual_salary else 0,
            "slab_breakdown": old_breakdown,
            "total_deductions_used": total_old_deductions
        },
        "new_regime": {
            "taxable_income": round(new_taxable, 2),
            "tax_payable": round(new_tax, 2),
            "effective_tax_rate": round((new_tax / data.annual_salary) * 100, 2) if data.annual_salary else 0,
            "slab_breakdown": new_breakdown,
            "total_deductions_used": new_standard_deduction
        },
        "recommendation": {
            "best": better_regime,
            "savings_difference": round(tax_saved, 2),
            "explanation": explanation,
            "missed_deductions": missed_deductions,
            "suggested_instruments": savings_instruments,
            "sensitivity_analysis": sensitivity
        }
    }
