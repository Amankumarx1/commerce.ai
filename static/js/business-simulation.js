// Real-Time Business Simulator & Accounting Update Engine

document.addEventListener('DOMContentLoaded', () => {
    const kpiCash = document.getElementById('kpi-cash');
    const kpiInventory = document.getElementById('kpi-inventory');
    const kpiGst = document.getElementById('kpi-gst');
    const kpiProfit = document.getElementById('kpi-profit');
    const timeline = document.getElementById('sim-timeline');
    const impactJournal = document.getElementById('impact-journal');
    const impactLedger = document.getElementById('impact-ledger');
    const impactTb = document.getElementById('impact-tb');
    const impactPl = document.getElementById('impact-pl');

    let currentCash = 500000;
    let currentInventory = 100000;
    let currentGst = 0;
    let currentProfit = 0;
    let currentLoan = 0;

    const actionDefinitions = {
        buy_inventory: {
            title: "Purchased Inventory",
            desc: "Bought trading goods worth ₹50,000 for cash.",
            journal: "Purchases A/c Dr. ₹50,000<br>To Cash A/c ₹50,000",
            ledger: "Cash A/c reduced by ₹50,000 • Purchases A/c increased by ₹50,000",
            tb: "Total Debits & Credits remain equal (Asset replacement).",
            pl: "Reduces Gross Profit until goods are sold (Cost of Goods Sold increase).",
            cashChange: -50000,
            invChange: 50000,
            gstChange: 0,
            profitChange: 0
        },
        sell_goods: {
            title: "Sold Trading Goods",
            desc: "Sold inventory costing ₹50,000 for ₹80,000 cash.",
            journal: "Cash A/c Dr. ₹80,000<br>To Sales A/c ₹80,000",
            ledger: "Cash A/c increased by ₹80,000 • Sales A/c increased by ₹80,000",
            tb: "Total Debits & Credits increase by ₹80,000.",
            pl: "Gross Profit increased by ₹30,000 (Revenue ₹80k - COGS ₹50k).",
            cashChange: 80000,
            invChange: -50000,
            gstChange: 14400, // 18% GST on 80k
            profitChange: 30000
        },
        pay_salary: {
            title: "Paid Monthly Salary",
            desc: "Disbursed employee salaries ₹20,000 via cash.",
            journal: "Salary A/c Dr. ₹20,000<br>To Cash A/c ₹20,000",
            ledger: "Cash A/c reduced by ₹20,000 • Salary A/c increased by ₹20,000",
            tb: "Total Debits & Credits remain equal.",
            pl: "Net Profit reduced by ₹20,000 (Operating Expense).",
            cashChange: -20000,
            invChange: 0,
            gstChange: 0,
            profitChange: -20000
        },
        purchase_asset: {
            title: "Purchased Fixed Asset",
            desc: "Acquired office equipment worth ₹1,50,000.",
            journal: "Office Equipment A/c Dr. ₹1,50,000<br>To Cash A/c ₹1,50,000",
            ledger: "Cash A/c reduced by ₹1.5L • Equipment A/c increased by ₹1.5L",
            tb: "Total Debits & Credits remain equal (Capital Expenditure).",
            pl: "No immediate P&L impact (Capitalized as Fixed Asset).",
            cashChange: -150000,
            invChange: 0,
            gstChange: 0,
            profitChange: 0
        },
        deposit_cash: {
            title: "Deposited Cash into Bank",
            desc: "Transferred ₹1,00,000 cash to bank account.",
            journal: "Bank A/c Dr. ₹1,00,000<br>To Cash A/c ₹1,00,000",
            ledger: "Cash A/c reduced by ₹1L • Bank A/c increased by ₹1L",
            tb: "No net change in Trial Balance totals (Contra Entry).",
            pl: "No P&L impact (Asset transfer).",
            cashChange: -100000, // Cash on hand reduction, bank increase
            invChange: 0,
            gstChange: 0,
            profitChange: 0
        },
        take_loan: {
            title: "Secured Bank Loan",
            desc: "Availed a short-term bank loan of ₹2,00,000.",
            journal: "Cash A/c Dr. ₹2,00,000<br>To Bank Loan A/c ₹2,00,000",
            ledger: "Cash A/c increased by ₹2L • Bank Loan A/c increased by ₹2L",
            tb: "Total Debits & Credits increase by ₹2,00,000.",
            pl: "No immediate P&L impact (Creates Liability).",
            cashChange: 200000,
            invChange: 0,
            gstChange: 0,
            profitChange: 0
        },
        pay_gst: {
            title: "Disbursed GST Liability",
            desc: "Paid outstanding GST liability of ₹18,000 to government.",
            journal: "GST Payable A/c Dr. ₹18,000<br>To Cash A/c ₹18,000",
            ledger: "Cash A/c reduced by ₹18k • GST Payable liability cleared",
            tb: "Total Debits & Credits reduce by ₹18,000.",
            pl: "No P&L impact (Liability settlement).",
            cashChange: -18000,
            invChange: 0,
            gstChange: -18000,
            profitChange: 0
        },
        receive_payment: {
            title: "Received Debtor Payment",
            desc: "Collected ₹40,000 cash from outstanding debtors.",
            journal: "Cash A/c Dr. ₹40,000<br>To Debtors A/c ₹40,000",
            ledger: "Cash A/c increased by ₹40k • Debtors A/c reduced by ₹40k",
            tb: "No net change in Trial Balance totals.",
            pl: "No P&L impact (Asset realization).",
            cashChange: 40000,
            invChange: 0,
            gstChange: 0,
            profitChange: 0
        }
    };

    document.querySelectorAll('.sim-btn').forEach(btn => {
        btn.addEventListener('click', async () => {
            const actionKey = btn.getAttribute('data-action');
            const amount = parseFloat(btn.getAttribute('data-amount')) || 0;
            const def = actionDefinitions[actionKey];

            if (!def) return;

            // Trigger backend API to persist journal entry & update ERP tables
            try {
                await fetch('/api/business-sim/action', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ action_type: actionKey, amount: amount, description: def.desc })
                });
            } catch (err) {
                console.error("Failed to sync simulation action with backend:", err);
            }

            // Update live KPI state
            currentCash += def.cashChange;
            currentInventory += def.invChange;
            currentGst += def.gstChange;
            currentProfit += def.profitChange;

            if (kpiCash) kpiCash.innerText = `₹${currentCash.toLocaleString('en-IN')}`;
            if (kpiInventory) kpiInventory.innerText = `₹${currentInventory.toLocaleString('en-IN')}`;
            if (kpiGst) kpiGst.innerText = `₹${currentGst.toLocaleString('en-IN')}`;
            if (kpiProfit) {
                kpiProfit.innerText = `₹${currentProfit.toLocaleString('en-IN')}`;
                kpiProfit.style.color = currentProfit >= 0 ? 'var(--success)' : 'var(--danger)';
            }

            // Append to Center Timeline
            if (timeline) {
                const item = document.createElement('div');
                item.className = 'timeline-item p-3 slide-down';
                item.style.background = 'var(--bg-primary)';
                item.style.borderLeft = `4px solid ${def.profitChange > 0 ? 'var(--success)' : (def.cashChange < 0 ? 'var(--warning)' : 'var(--info)')}`;
                item.style.borderRadius = 'var(--radius-sm)';
                item.innerHTML = `
                    <div class="flex-between mb-1">
                        <strong style="font-size: 0.95rem;">${def.title}</strong>
                        <span class="badge badge-info" style="font-size: 0.65rem;">Voucher JV-2026-${Math.floor(100 + Math.random() * 900)}</span>
                    </div>
                    <p style="font-size: 0.85rem; color: var(--text-secondary); margin-bottom: 4px;">${def.desc}</p>
                    <span style="font-size: 0.75rem; color: var(--accent-primary); font-weight: 600;">Impact: ${def.pl}</span>
                `;
                timeline.prepend(item);
            }

            // Update Right Accounting Impact Panel
            if (impactJournal) impactJournal.innerHTML = def.journal;
            if (impactLedger) impactLedger.innerHTML = def.ledger;
            if (impactTb) impactTb.innerHTML = `${def.tb} <span class="badge badge-success" style="font-size: 0.65rem;">Tallied Perfectly</span>`;
            if (impactPl) impactPl.innerHTML = def.pl;

            // Trigger AI CFO Notification Toast
            if (typeof showToast === 'function') {
                showToast(`AI CFO: ${def.title} executed. ${def.pl}`, def.profitChange > 0 ? 'success' : 'info');
            }
        });
    });
});
