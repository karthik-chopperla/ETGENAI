document.addEventListener("DOMContentLoaded", () => {
    
    // Global State Cache for "What-If" Impact Tracking
    window.appState = { health: null, tax: null, fire: null, mf: null };

    // Navigation
    const navLinks = document.querySelectorAll(".nav-links li");
    const sections = document.querySelectorAll(".card");
    navLinks.forEach(link => {
        link.addEventListener("click", () => {
            navLinks.forEach(l => l.classList.remove("active"));
            link.classList.add("active");
            const targetId = link.getAttribute("data-target");
            sections.forEach(sec => sec.id === targetId ? sec.classList.remove("hidden") : sec.classList.add("hidden"));
        });
    });

    async function apiCall(endpoint, payload) {
        try {
            const res = await fetch(`/api/${endpoint}`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(payload)
            });
            const data = await res.json();
            if (!res.ok) throw new Error(data.detail ? JSON.stringify(data.detail) : 'API Error');
            return data;
        } catch (error) {
            console.error(error);
            return { error: error.message };
        }
    }

    function showImpact(elId, msg) {
        const el = document.getElementById(elId);
        if (!msg) { el.classList.add("hidden"); return; }
        el.innerText = `Agent Tracker: ${msg}`;
        el.classList.remove("hidden");
    }

    // 1. Diagnostics
    document.getElementById("health-form").addEventListener("submit", async (e) => {
        e.preventDefault();
        const payload = {
            age: parseInt(document.getElementById("health-age").value),
            monthly_income: parseFloat(document.getElementById("health-income").value),
            monthly_expenses: parseFloat(document.getElementById("health-expenses").value),
            savings_amount: parseFloat(document.getElementById("health-savings").value),
            emergency_fund_months: parseFloat(document.getElementById("health-em-fund").value),
            insurance_status: document.getElementById("health-insurance").value === "true",
            total_debt: parseFloat(document.getElementById("health-total-debt").value),
            emi: parseFloat(document.getElementById("health-emi").value),
            has_long_term_investments: document.getElementById("health-goals").value === "true"
        };
        
        const resBox = document.getElementById("health-result");
        resBox.innerHTML = "Computing..."; resBox.classList.remove("hidden");
        const res = await apiCall("health", payload);
        if (res.error) return resBox.innerHTML = `<span style="color:var(--error)">Error: ${res.error}</span>`;

        // Diff Impact
        if (appState.health) {
            const diff = res.total_score - appState.health.total_score;
            if (diff !== 0) showImpact("health-impact", `${diff > 0 ? '↑' : '↓'} Your diagnostic score ${diff > 0 ? 'improved' : 'worsened'} by ${Math.abs(diff).toFixed(1)} points.`);
        }
        appState.health = res;

        resBox.innerHTML = `
            <h3>Overall Diagnostic Score: ${res.total_score}/100</h3>
            <h4>Actionable Insights:</h4>
            <ul>${res.actions.map(a => `<li>${a}</li>`).join('')}</ul>
            <h4>Targets:</h4>
            <ul>
                <li>Missing Emergency Fund: ₹${res.computed_targets.emergency_gap_in_rs.toLocaleString('en-IN')}</li>
                <li>Savings Gap: ₹${res.computed_targets.savings_gap_in_rs.toLocaleString('en-IN')}</li>
            </ul>
        `;
    });

    // 2. Tax Engine
    document.getElementById("tax-form").addEventListener("submit", async (e) => {
        e.preventDefault();
        const payload = {
            annual_salary: parseFloat(document.getElementById("tax-salary").value),
            investment_80c: parseFloat(document.getElementById("tax-80c").value),
            insurance_80d: parseFloat(document.getElementById("tax-80d").value),
            hra: parseFloat(document.getElementById("tax-hra").value),
            home_loan_interest: parseFloat(document.getElementById("tax-home").value),
            nps_80ccd: parseFloat(document.getElementById("tax-nps").value)
        };
        const resBox = document.getElementById("tax-result");
        resBox.innerHTML = "Tracing Slabs..."; resBox.classList.remove("hidden");
        
        const res = await apiCall("tax", payload);
        if (res.error) return resBox.innerHTML = `<span style="color:var(--error)">Error: ${res.error}</span>`;

        if (appState.tax) {
            const oldTax = Math.min(appState.tax.old_regime.tax_payable, appState.tax.new_regime.tax_payable);
            const newTax = Math.min(res.old_regime.tax_payable, res.new_regime.tax_payable);
            const diff = oldTax - newTax; // positive means tax saved = improved
            if(diff !== 0) {
                 const pct = oldTax > 0 ? ((Math.abs(diff)/oldTax)*100).toFixed(1) : 0;
                 showImpact("tax-impact", `${diff > 0 ? '↑' : '↓'} Your tax efficiency ${diff > 0 ? 'improved' : 'worsened'} by ${pct}% (₹${Math.abs(diff).toLocaleString('en-IN')} ${diff > 0 ? 'saved annually' : 'extra outflow'})`);
            }
        }
        appState.tax = res;

        resBox.innerHTML = `
            <h3>${res.recommendation.explanation}</h3>
            <p class="agent-text">${res.recommendation.sensitivity_analysis}</p>
            <ul>${res.recommendation.missed_deductions.map(m=>`<li><span style="color:var(--warning)">Warning:</span> ${m}</li>`).join('')}</ul>
            <div style="display:flex; gap:1rem; margin-top:1rem;">
                <div style="flex:1; border:1px solid var(--border); padding:1rem; border-radius:8px;">
                    <h4>Old Regime (Tax: ₹${res.old_regime.tax_payable.toLocaleString()})</h4>
                    <p style="font-size:0.8rem; color:var(--text-muted)">Effective Rate: ${res.old_regime.effective_tax_rate}%</p>
                    <ul style="font-size:0.85rem; margin-top:0.5rem;">${res.old_regime.slab_breakdown.map(s=>`<li>${s.range} @ ${s.rate}: ₹${s.tax}</li>`).join('')}</ul>
                </div>
                <div style="flex:1; border:1px solid var(--border); padding:1rem; border-radius:8px;">
                    <h4>New Regime (Tax: ₹${res.new_regime.tax_payable.toLocaleString()})</h4>
                    <p style="font-size:0.8rem; color:var(--text-muted)">Effective Rate: ${res.new_regime.effective_tax_rate}%</p>
                    <ul style="font-size:0.85rem; margin-top:0.5rem;">${res.new_regime.slab_breakdown.map(s=>`<li>${s.range} @ ${s.rate}: ₹${s.tax}</li>`).join('')}</ul>
                </div>
            </div>
        `;
    });

    // 3. FIRE Engine
    document.getElementById("fire-form").addEventListener("submit", async (e) => {
        e.preventDefault();
        const goals = [];
        const amt = parseFloat(document.getElementById("fire-goal1-amt").value);
        if (amt > 0) goals.push({ name: "Primary Goal", target_amount: amt, years: parseInt(document.getElementById("fire-goal1-yrs").value) || 1 });

        const payload = {
            current_age: parseInt(document.getElementById("fire-current-age").value),
            retirement_age: parseInt(document.getElementById("fire-retirement-age").value),
            current_equity_mf: parseFloat(document.getElementById("fire-equity").value),
            current_ppf_debt: parseFloat(document.getElementById("fire-debt").value),
            monthly_investment: parseFloat(document.getElementById("fire-sip").value),
            post_retirement_expenses: parseFloat(document.getElementById("fire-expenses").value),
            inflation_rate: parseFloat(document.getElementById("global-inflation").value) / 100,
            withdrawal_rate: parseFloat(document.getElementById("global-withdrawal").value) / 100,
            risk_profile: document.getElementById("fire-risk").value,
            goals: goals
        };
        
        const resBox = document.getElementById("fire-result");
        resBox.innerHTML = "Simulating Trajectory..."; resBox.classList.remove("hidden");
        const res = await apiCall("fire", payload);
        if (res.error) return resBox.innerHTML = `<span style="color:var(--error)">Error: ${res.error}</span>`;

        if(appState.fire) {
            const diff = appState.fire.shortfall - res.shortfall; // positive means shortfall went down = improved
            if(diff !== 0) {
                 const pct = appState.fire.shortfall > 0 ? ((Math.abs(diff)/appState.fire.shortfall)*100).toFixed(1) : 0;
                 showImpact("fire-impact", `${diff > 0 ? '↑' : '↓'} Your retirement readiness ${diff > 0 ? 'improved' : 'worsened'} by ${pct}% (₹${Math.abs(diff).toLocaleString('en-IN')} ${diff > 0 ? 'shortfall reduction' : 'shortfall increase'})`);
            }
        }
        appState.fire = res;

        resBox.innerHTML = `
            <h3>Trajectory Analysis</h3>
            <p class="agent-text">${res.recommendation.explanation}</p>
            <ul>
                <li>Total Required Corpus: ₹${res.required_corpus.total.toLocaleString('en-IN')}</li>
                <li>Projected Value at Target Age: ₹${res.projected_corpus.toLocaleString('en-IN')}</li>
                <li>Market Gap (Shortfall): <span style="color: var(${res.shortfall>0?'--error':'--success'})">₹${res.shortfall.toLocaleString('en-IN')}</span></li>
            </ul>
            <h4>Agent Suggestion:</h4>
            <ul>
                <li>${res.recommendation.allocation_hint}</li>
                ${res.recommendation.additional_sip_needed > 0 ? `<li>Increase SIP incrementally by ₹${res.recommendation.additional_sip_needed.toLocaleString('en-IN')}/mo to bridge gap without delaying timeline.</li>` : ''}
            </ul>
        `;
    });

    // 4. MF X-Ray (Dynamic List)
    document.getElementById("btn-add-fund").addEventListener("click", () => {
        const div = document.createElement("div"); div.className = "mf-row"; div.style.display="flex"; div.style.gap="1rem"; div.style.marginTop="0.5rem";
        div.innerHTML = `<input type="text" class="mf-code" placeholder="Scheme Code" required><input type="number" class="mf-units" placeholder="Units" step="0.001" required min="0"><button type="button" onclick="this.parentElement.remove()" style="padding:0.5rem; background:var(--error); border:none; color:#fff; cursor:pointer;">X</button>`;
        document.getElementById("mf-inputs").appendChild(div);
    });

    document.getElementById("mf-form").addEventListener("submit", async (e) => {
        e.preventDefault();
        const holdings = [];
        document.querySelectorAll(".mf-row").forEach(row => {
            holdings.push({
                scheme_code: row.querySelector(".mf-code").value,
                units: parseFloat(row.querySelector(".mf-units").value)
            });
        });

        const resBox = document.getElementById("mf-result");
        resBox.innerHTML = "Fetching Multi-Fund Data & Intersecting Holdings..."; resBox.classList.remove("hidden");
        
        const res = await apiCall("mf", { holdings });
        if (res.error) return resBox.innerHTML = `<span style="color:var(--error)">Error: ${res.error}</span>`;
        appState.mf = res;

        resBox.innerHTML = `
            <h3>Total Value: ₹${res.total_portfolio_value.toLocaleString('en-IN')}</h3>
            <h4>Insights Discovered:</h4>
            <ul>${res.insights.map(i=>`<li style="margin-bottom:0.5rem; border-left: 2px solid var(--accent); padding-left:0.5rem;">${i}</li>`).join('')}</ul>
            <h4>Fund Breakdown:</h4>
            <ul>${res.funds.map(f=>`<li>${f.name} (Code: ${f.code})<br>Value: ₹${f.value.toLocaleString('en-IN')} | Allocation: ${f.allocation_percent}%</li>`).join('')}</ul>
        `;
    });

    // 5. Life Event
    document.getElementById("event-form").addEventListener("submit", async (e) => {
        e.preventDefault();
        const payload = {
            event_type: document.getElementById("event-type").value,
            amount: parseFloat(document.getElementById("event-amount").value),
            current_savings: 0,
            current_debt: parseFloat(document.getElementById("event-debt").value),
            current_emergency_months: parseFloat(document.getElementById("event-ef").value),
            emi: parseFloat(document.getElementById("health-emi")?.value || 0),
            monthly_income: parseFloat(document.getElementById("health-income")?.value || 100000)
        };
        const resBox = document.getElementById("event-result");
        resBox.innerHTML = "Computing logical sequence..."; resBox.classList.remove("hidden");
        const res = await apiCall("advisor/life-event", payload);
        if (res.error) return resBox.innerHTML = `<span style="color:var(--error)">Error: ${res.error}</span>`;

        resBox.innerHTML = `
            <h3>Optimal Deployment Strategy</h3>
            <p style="color:var(--text-muted); margin-bottom:1rem;">Amount rules engine applied to windfall of ₹${res.total_amount.toLocaleString()}</p>
            <ol style="margin-left:1.5rem">
                ${res.allocations.map(a => `
                    <li style="margin-bottom:0.8rem;">
                        <strong>Allocate ₹${a.amount.toLocaleString('en-IN')} to ${a.category}</strong><br>
                        <span class="agent-text" style="display:inline-block; margin-top:0.2rem;">${a.reason}</span>
                    </li>
                `).join('')}
            </ol>
        `;
    });

    // 0. Master Sync
    document.getElementById("btn-master-sync").addEventListener("click", async () => {
        const resBox = document.getElementById("master-result");
        
        // Ensure minimum viable data exists
        if (!appState.health && !appState.tax && !appState.fire) {
             resBox.innerHTML = `<span style="color:var(--warning)">Please complete at least Health, Tax, or FIRE forms first!</span>`;
             resBox.classList.remove("hidden"); return;
        }

        const payload = {
            health_score: appState.health ? appState.health.total_score : 50,
            health_actions: appState.health ? appState.health.actions : [],
            emergency_gap: appState.health ? appState.health.computed_targets.emergency_gap_in_rs : 0,
            tax_missed_deductions: appState.tax ? appState.tax.recommendation.missed_deductions : [],
            tax_suggested_instruments: appState.tax ? appState.tax.recommendation.suggested_instruments : [],
            fire_shortfall: appState.fire ? appState.fire.shortfall : 0,
            fire_sip_needed: appState.fire ? appState.fire.recommendation.additional_sip_needed : 0,
            mf_insights: appState.mf ? appState.mf.insights : []
        };

        resBox.innerHTML = "Synthesizing cross-module data..."; resBox.classList.remove("hidden");
        const res = await apiCall("advisor/summary", payload);
        if (res.error) return resBox.innerHTML = `<span style="color:var(--error)">Error: ${res.error}</span>`;

        const renderTask = (item) => `
            <li style="margin-bottom:1.2rem; padding: 1rem; border: 1px solid var(--border); border-radius: 8px; background: rgba(0,0,0,0.2);">
                <div style="font-weight:600; font-size: 1.1rem; color: var(--accent); margin-bottom: 0.3rem;">${item.title}</div>
                <div style="margin-bottom: 0.2rem; font-size: 0.95rem;"><strong>Action:</strong> ${item.action}</div>
                <div style="margin-bottom: 0.5rem; font-size: 0.95rem; color: var(--warning);"><strong>Timeline:</strong> ${item.timeline}</div>
                <div style="font-size: 0.85rem; color: var(--text-muted); border-left: 2px solid var(--border); padding-left: 0.5rem; font-style: italic;">
                    <strong>Why:</strong> ${item.reason}
                </div>
            </li>
        `;

        resBox.innerHTML = `
            <h3>Advisor Assessment</h3>
            <p style="font-size: 1.05rem; line-height: 1.5; margin-bottom: 1.5rem; border-left: 3px solid var(--accent); padding-left: 1rem;">
                ${res.interpretation_summary}
            </p>
            
            <h4>Top Priorities</h4>
            <ul style="list-style: none; padding: 0;">
                ${res.top_priorities.map(renderTask).join('')}
            </ul>

            ${res.next_steps.length > 0 ? `
                <h4 style="margin-top: 2rem;">Suggested Next Steps (Next 30 Days)</h4>
                <ul style="list-style: none; padding: 0;">
                    ${res.next_steps.map(renderTask).join('')}
                </ul>
            ` : ''}
        `;
    });

});
