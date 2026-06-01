// Interactive Drag & Drop Final Account Builder Engine
// Connected to live Trial Balance API with dynamic mapping & fallback sandbox items

document.addEventListener('DOMContentLoaded', async () => {
    const tbSourceItems = document.getElementById('tb-source-items');
    const calcGp = document.getElementById('calc-gp');
    const calcNp = document.getElementById('calc-np');
    const calcAssets = document.getElementById('calc-assets');
    const calcLiabilities = document.getElementById('calc-liabilities');
    const calcStatus = document.getElementById('calc-status');
    const aiFeedback = document.getElementById('ai-feedback-box');
    const dropZones = document.querySelectorAll('.drop-zone');

    let draggedItem = null;
    let expectedItemsCount = 6; // Standard practice target

    // Account mapping definitions
    const correctCategoryMap = {
        // Trading Debit (Dr)
        'opening stock': 'trading_dr',
        'stock': 'trading_dr',
        'purchases': 'trading_dr',
        'carriage inward': 'trading_dr',
        'carriage inwards': 'trading_dr',
        'wages': 'trading_dr',
        'factory rent': 'trading_dr',
        'coal': 'trading_dr',
        'power': 'trading_dr',
        'fuel': 'trading_dr',
        
        // Trading Credit (Cr)
        'sales': 'trading_cr',
        'closing stock': 'trading_cr',
        
        // P&L Debit (Dr)
        'salaries': 'pl_dr',
        'salary': 'pl_dr',
        'salary & wages': 'pl_dr',
        'rent': 'pl_dr',
        'insurance': 'pl_dr',
        'bad debts': 'pl_dr',
        'depreciation': 'pl_dr',
        'discount allowed': 'pl_dr',
        'advertising': 'pl_dr',
        'office expenses': 'pl_dr',
        'printing & stationery': 'pl_dr',
        'stationery': 'pl_dr',
        'interest paid': 'pl_dr',
        'postage': 'pl_dr',
        'telephone charges': 'pl_dr',
        
        // P&L Credit (Cr)
        'discount received': 'pl_cr',
        'commission received': 'pl_cr',
        'interest received': 'pl_cr',
        'rent received': 'pl_cr',
        
        // Assets (Dr)
        'machinery': 'asset',
        'furniture': 'asset',
        'land': 'asset',
        'buildings': 'asset',
        'building': 'asset',
        'cash': 'asset',
        'cash in hand': 'asset',
        'bank': 'asset',
        'cash at bank': 'asset',
        'debtors': 'asset',
        'sundry debtors': 'asset',
        'bills receivable': 'asset',
        'goodwill': 'asset',
        'patents': 'asset',
        'prepaid insurance': 'asset',
        
        // Liabilities (Cr)
        'capital': 'liability',
        'creditors': 'liability',
        'sundry creditors': 'liability',
        'bills payable': 'liability',
        'bank loan': 'liability',
        'loan': 'liability',
        'outstanding rent': 'liability',
        'outstanding salary': 'liability'
    };

    // Default sandbox fallback items if no ledger entries exist
    const defaultSandboxItems = [
        { name: "Opening Stock", amount: 50000, correct: "trading_dr" },
        { name: "Purchases", amount: 150000, correct: "trading_dr" },
        { name: "Sales", amount: 300000, correct: "trading_cr" },
        { name: "Salary & Wages", amount: 40000, correct: "pl_dr" },
        { name: "Machinery", amount: 200000, correct: "asset" },
        { name: "Capital", amount: 140000, correct: "liability" }
    ];

    // Helper to dynamically determine correct zone
    function determineCorrectZone(name, debit, credit) {
        const cleanName = name.replace(/^To\s+/i, '').replace(/\s+A\/c$/i, '').trim().toLowerCase();
        
        // Try exact match and then keyword match
        if (correctCategoryMap[cleanName]) {
            return correctCategoryMap[cleanName];
        }
        for (const [key, zone] of Object.entries(correctCategoryMap)) {
            if (cleanName.includes(key)) {
                return zone;
            }
        }
        
        // Fallback checks
        if (debit > 0) {
            return 'pl_dr'; // Default debit balance to P&L debit
        } else {
            return 'liability'; // Default credit balance to Balance Sheet liability
        }
    }

    // Fetch live trial balance or fallback to sandbox
    async function loadTrialBalanceItems() {
        try {
            const response = await fetch('/api/trial-balance/generate');
            const data = await response.json();
            
            // Remove the loading indicator
            const loader = document.getElementById('tb-loader');
            if (loader) loader.remove();
            
            let itemsToRender = [];
            
            if (data.rows && data.rows.length > 2) {
                // Map API trial balance to drag-and-drop items
                itemsToRender = data.rows.map(row => {
                    const amount = row.debit > 0 ? row.debit : row.credit;
                    const correctZone = determineCorrectZone(row.account_title, row.debit, row.credit);
                    return {
                        name: row.account_title,
                        amount: amount,
                        correct: correctZone
                    };
                });
                expectedItemsCount = itemsToRender.length;
            } else {
                // Sandbox starter fallback
                itemsToRender = defaultSandboxItems;
                expectedItemsCount = defaultSandboxItems.length;
                if (aiFeedback) {
                    aiFeedback.innerHTML = `
                        <div class="p-3 slide-down" style="background: var(--bg-primary); border-left: 4px solid var(--warning); border-radius: var(--radius-sm);">
                            <strong style="color: var(--warning);"><i class="bx bx-info-circle"></i> Sandbox Mode Active:</strong><br>
                            You have no dynamic ledger transactions yet. We have populated standard sandbox items to let you test classifications!
                        </div>
                    `;
                }
            }

            // Render items
            itemsToRender.forEach(item => {
                const itemEl = document.createElement('div');
                itemEl.className = 'tb-draggable p-3';
                itemEl.draggable = true;
                itemEl.setAttribute('data-item', item.name);
                itemEl.setAttribute('data-amount', item.amount);
                itemEl.setAttribute('data-correct', item.correct);
                
                // Color style based on category
                let colorClass = 'var(--info)';
                if (item.correct.includes('cr')) colorClass = 'var(--success)';
                if (item.correct === 'liability') colorClass = 'var(--danger)';
                if (item.correct === 'pl_dr') colorClass = 'var(--warning)';

                itemEl.style.cssText = `
                    background: var(--bg-primary);
                    border: 1px solid var(--border-color);
                    border-radius: var(--radius-sm);
                    cursor: grab;
                    display: flex;
                    align-items: center;
                    gap: 12px;
                    box-shadow: 0 4px 12px rgba(0,0,0,0.1);
                `;
                
                itemEl.innerHTML = `
                    <i class="bx bx-grid-vertical text-muted"></i>
                    <div>
                        <strong style="font-size: 0.95rem;">${item.name}</strong><br>
                        <span style="font-size: 0.8rem; color: ${colorClass};">₹${item.amount.toLocaleString('en-IN')}</span>
                    </div>
                `;

                // Add drag events
                itemEl.addEventListener('dragstart', () => {
                    draggedItem = itemEl;
                    itemEl.style.opacity = '0.5';
                });

                itemEl.addEventListener('dragend', () => {
                    draggedItem = null;
                    itemEl.style.opacity = '1';
                });

                tbSourceItems.appendChild(itemEl);
            });

        } catch (error) {
            console.error("Failed to load trial balance items:", error);
            const loader = document.getElementById('tb-loader');
            if (loader) {
                loader.innerHTML = `<span style="color: var(--danger);"><i class="bx bx-error"></i> Failed to retrieve trial balance. Please refresh.</span>`;
            }
        }
    }

    // Drop Zone Setup
    dropZones.forEach(zone => {
        zone.addEventListener('dragover', e => {
            e.preventDefault();
            zone.style.background = 'rgba(255, 255, 255, 0.05)';
        });

        zone.addEventListener('dragleave', () => {
            zone.style.background = 'var(--bg-secondary)';
        });

        zone.addEventListener('drop', async e => {
            e.preventDefault();
            zone.style.background = 'var(--bg-secondary)';

            if (!draggedItem) return;

            const targetZoneKey = zone.getAttribute('data-zone');
            const correctZoneKey = draggedItem.getAttribute('data-correct');
            const itemName = draggedItem.getAttribute('data-item');

            // Move element into drop zone
            zone.appendChild(draggedItem);
            draggedItem.style.margin = '4px 0';
            draggedItem.style.width = '100%';

            // LIVE VALIDATION & FEEDBACK
            if (targetZoneKey === correctZoneKey) {
                draggedItem.style.border = '2px solid var(--success)';
                draggedItem.style.background = 'rgba(16, 185, 129, 0.1)';
                if (aiFeedback) {
                    aiFeedback.innerHTML = `
                        <div class="p-3 slide-down" style="background: var(--bg-primary); border-left: 4px solid var(--success); border-radius: var(--radius-sm);">
                            <strong style="color: var(--success);"><i class="bx bx-check-circle"></i> Excellent Classification:</strong><br>
                            ${itemName} correctly placed in <strong>${getZoneName(targetZoneKey)}</strong>. It aligns perfectly with match policies!
                        </div>
                    `;
                }
            } else {
                draggedItem.style.border = '2px solid var(--danger)';
                draggedItem.style.background = 'rgba(239, 68, 68, 0.1)';
                if (aiFeedback) {
                    aiFeedback.innerHTML = `
                        <div class="p-3 slide-down" style="background: var(--bg-primary); border-left: 4px solid var(--danger); border-radius: var(--radius-sm);">
                            <strong style="color: var(--danger);"><i class="bx bx-error-circle"></i> AI Accounting Correction:</strong><br>
                            ${itemName} was placed in ${getZoneName(targetZoneKey)}, but it belongs in <strong>${getZoneName(correctZoneKey)}</strong>.<br>
                            <span style="font-size: 0.85rem; color: var(--text-muted); margin-top: 6px; display: inline-block;">${getAiExplanation(itemName, correctZoneKey)}</span>
                        </div>
                    `;
                }
            }

            // Recalculate statements in real-time
            await recalculateFinalAccounts();
        });
    });

    function getZoneName(key) {
        const names = {
            trading_dr: "Trading A/c (Debit - Direct Exp)",
            trading_cr: "Trading A/c (Credit - Direct Rev)",
            pl_dr: "P&L A/c (Debit - Indirect Exp)",
            pl_cr: "P&L A/c (Credit - Indirect Income)",
            asset: "Balance Sheet (Assets)",
            liability: "Balance Sheet (Liabilities & Capital)"
        };
        return names[key] || key;
    }

    function getAiExplanation(item, correctKey) {
        const explanations = {
            "Opening Stock": "Opening Stock represents unsold inventory from the previous year brought into factory operations, making it a direct trading debit.",
            "Purchases": "Purchases represent direct acquisition of raw materials or trading stock for manufacturing/reselling, forming core cost of goods sold.",
            "Sales": "Sales represent primary operating revenue generated from transferring goods to customers, credited directly to Trading A/c.",
            "Salary & Wages": "Salaries are administrative expenses incurred for office staff, making them indirect operating costs for P&L debit.",
            "Machinery": "Machinery is a long-term tangible fixed asset providing future economic benefits over multiple years, placed on the Asset side.",
            "Capital": "Capital is the owner's internal investment/claim on the business entity, treated as an internal liability under the entity concept."
        };

        if (explanations[item]) return explanations[item];

        // Generic dynamic explanations based on accounting rules
        const rules = {
            asset: `${item} is a long-term resource or liquid asset owned by the business that holds future economic values, classifying it as an Asset.`,
            liability: `${item} is an outstanding financial obligation or owner equity claim against business assets, placing it under Liabilities & Capital.`,
            trading_dr: `${item} represents a direct manufacturing cost or cost of purchase incurred to bring raw materials/inventories into sales condition.`,
            trading_cr: `${item} is a core operational revenue directly derived from selling goods or direct manufacturing activities.`,
            pl_dr: `${item} is an indirect operating or administrative expense incurred to run the corporate/sales office that does not scale with production.`,
            pl_cr: `${item} is a non-operating or secondary revenue flow (like commissions, discounts, or dividends received).`
        };
        return rules[correctKey] || "Classify according to direct vs. indirect nature or asset vs. liability rules.";
    }

    async function recalculateFinalAccounts() {
        const items = [];
        document.querySelectorAll('.drop-zone .tb-draggable').forEach(el => {
            items.push({
                name: el.getAttribute('data-item'),
                amount: parseFloat(el.getAttribute('data-amount')) || 0,
                type: el.parentElement.getAttribute('data-zone')
            });
        });

        try {
            const res = await fetch('/api/final-accounts/calculate', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ items: items })
            });
            const data = await res.json();
            if (data.success && data.calculations) {
                const calc = data.calculations;
                if (calcGp) calcGp.innerText = `₹${calc.gross_profit.toLocaleString('en-IN')}`;
                if (calcNp) calcNp.innerText = `₹${calc.net_profit.toLocaleString('en-IN')}`;
                if (calcAssets) calcAssets.innerText = `₹${calc.balance_sheet_total_assets.toLocaleString('en-IN')}`;
                if (calcLiabilities) calcLiabilities.innerText = `₹${calc.balance_sheet_total_liabilities.toLocaleString('en-IN')}`;
                
                if (calcStatus) {
                    if (calc.is_bs_tally && items.length >= expectedItemsCount) {
                        calcStatus.innerHTML = '<span class="badge badge-success" style="font-size: 0.8rem; padding: 6px 12px;">Tallied Perfectly! (Assets = Liabilities)</span>';
                    } else if (items.length < expectedItemsCount) {
                        calcStatus.innerHTML = `<span class="badge badge-warning" style="font-size: 0.8rem;">Allocated ${items.length}/${expectedItemsCount} Items</span>`;
                    } else {
                        calcStatus.innerHTML = `<span class="badge badge-danger" style="font-size: 0.8rem;">Mismatch: ₹${Math.abs(calc.balance_sheet_total_assets - calc.balance_sheet_total_liabilities).toLocaleString('en-IN')}</span>`;
                    }
                }
            }
        } catch (err) {
            console.error("Failed to calculate final accounts:", err);
        }
    }

    // Initialize loading
    await loadTrialBalanceItems();
});
