// Interactive Journal Entry Builder & Simulator Logic

const accountMaster = [
    { name: "Cash A/c", type: "Real Account", rule: "Debit what comes in, Credit what goes out" },
    { name: "Cash at Bank", type: "Real Account", rule: "Debit what comes in, Credit what goes out" },
    { name: "Capital A/c", type: "Personal Account", rule: "Debit the receiver, Credit the giver" },
    { name: "Sales A/c", type: "Nominal Account", rule: "Debit all expenses & losses, Credit all income & gains" },
    { name: "Purchases A/c", type: "Nominal Account", rule: "Debit all expenses & losses, Credit all income & gains" },
    { name: "Machinery A/c", type: "Real Account", rule: "Debit what comes in, Credit what goes out" },
    { name: "Furniture A/c", type: "Real Account", rule: "Debit what comes in, Credit what goes out" },
    { name: "Rent A/c", type: "Nominal Account", rule: "Debit all expenses & losses, Credit all income & gains" },
    { name: "Salary A/c", type: "Nominal Account", rule: "Debit all expenses & losses, Credit all income & gains" },
    { name: "Ramesh (Debtor)", type: "Personal Account", rule: "Debit the receiver, Credit the giver" },
    { name: "Suresh (Creditor)", type: "Personal Account", rule: "Debit the receiver, Credit the giver" }
];

const transactionProblems = [
    {
        statement: "Started business with cash ₹5,00,000 and machinery ₹2,00,000.",
        hint: "Debit the incoming assets (Cash A/c, Machinery A/c) and credit Capital A/c."
    },
    {
        statement: "Purchased furniture worth ₹75,000 from Suresh on credit.",
        hint: "Debit Furniture A/c (Real A/c - asset incoming) and credit Suresh (Personal A/c - giver)."
    },
    {
        statement: "Sold goods to Ramesh for ₹1,20,000 and received ₹50,000 cash immediately.",
        hint: "Debit Cash A/c (₹50k) and Ramesh (₹70k), Credit Sales A/c (₹1.20L)."
    },
    {
        statement: "Paid monthly office rent ₹25,000 and staff salaries ₹40,000 via bank transfer.",
        hint: "Debit Rent A/c and Salary A/c (Nominal expenses), Credit Bank A/c."
    }
];

document.addEventListener('DOMContentLoaded', () => {
    const journalForm = document.getElementById('journal-form');
    const addRowBtn = document.getElementById('add-row-btn');
    const rowsContainer = document.getElementById('journal-rows');
    const totalDrElem = document.getElementById('total-debit');
    const totalCrElem = document.getElementById('total-credit');
    const tallyStatusElem = document.getElementById('tally-status');
    const tallyPanel = document.getElementById('tally-panel');
    const nextProblemBtn = document.getElementById('next-problem-btn');
    const problemStatement = document.getElementById('problem-statement');
    const problemHint = document.getElementById('problem-hint');

    if (!journalForm || !rowsContainer) return;

    let currentProblemIndex = 0;

    if (nextProblemBtn && problemStatement && problemHint) {
        nextProblemBtn.addEventListener('click', () => {
            currentProblemIndex = (currentProblemIndex + 1) % transactionProblems.length;
            const p = transactionProblems[currentProblemIndex];
            problemStatement.innerText = p.statement;
            problemHint.innerHTML = `<i class="bx bx-bulb text-gradient"></i> <strong>AI Hint:</strong> ${p.hint}`;
            if (typeof showToast === 'function') showToast("Loaded new transaction problem!", "info");
        });
    }

    if (addRowBtn) {
        addRowBtn.addEventListener('click', () => {
            const newRow = document.createElement('tr');
            newRow.className = 'journal-row slide-down';
            newRow.innerHTML = `
                <td style="width: 15%;">
                    <input type="date" class="form-control j-date" required>
                </td>
                <td style="width: 40%; position: relative;">
                    <div class="input-group" style="position: relative;">
                        <input type="text" class="form-control j-title" placeholder="e.g. Account Title" required autocomplete="off">
                        <div class="autocomplete-dropdown" style="display: none; position: absolute; top: 100%; left: 0; right: 0; background: var(--bg-secondary); border: 1px solid var(--accent-primary); border-radius: var(--radius-sm); box-shadow: 0 8px 25px rgba(0,0,0,0.5); z-index: 1000; max-height: 200px; overflow-y: auto;"></div>
                    </div>
                    <div class="account-type-badge mt-1" style="display: none;">
                        <span class="badge badge-info" style="font-size: 0.75rem;"></span>
                    </div>
                </td>
                <td style="width: 15%;">
                    <input type="number" class="form-control j-debit text-right" placeholder="0.00" min="0" step="0.01">
                </td>
                <td style="width: 15%;">
                    <input type="number" class="form-control j-credit text-right" placeholder="0.00" min="0" step="0.01">
                </td>
                <td style="width: 15%;" class="text-center">
                    <button type="button" class="btn btn-danger remove-row" style="padding: 6px 12px;" title="Remove Row"><i class="bx bx-trash"></i></button>
                </td>
            `;
            rowsContainer.appendChild(newRow);
            attachRowListeners(newRow);
            calculateTotals();
            if (typeof showToast === 'function') showToast("Added new entry row.", "info");
        });
    }

    function attachRowListeners(row) {
        const titleInput = row.querySelector('.j-title');
        const dropdown = row.querySelector('.autocomplete-dropdown');
        const typeBadgeContainer = row.querySelector('.account-type-badge');
        const typeBadge = row.querySelector('.account-type-badge span');
        const drInput = row.querySelector('.j-debit');
        const crInput = row.querySelector('.j-credit');
        const removeBtn = row.querySelector('.remove-row');

        // Autocomplete & Account Type Detection
        titleInput.addEventListener('input', () => {
            const query = titleInput.value.toLowerCase().trim();
            if (!query) {
                dropdown.style.display = 'none';
                typeBadgeContainer.style.display = 'none';
                return;
            }

            const matches = accountMaster.filter(a => a.name.toLowerCase().includes(query));
            if (matches.length > 0) {
                dropdown.innerHTML = matches.map(m => `
                    <div class="dropdown-item p-2" style="cursor: pointer; border-bottom: 1px solid var(--border-color); display: flex; justify-content: space-between; align-items: center;">
                        <strong style="color: var(--text-primary); font-size: 0.9rem;">${m.name}</strong>
                        <span class="badge badge-primary" style="font-size: 0.7rem;">${m.type}</span>
                    </div>
                `).join('');
                dropdown.style.display = 'block';

                // Attach click listeners to dropdown items
                dropdown.querySelectorAll('.dropdown-item').forEach((item, idx) => {
                    item.addEventListener('click', (e) => {
                        e.stopPropagation();
                        const selectedMatch = matches[idx];
                        titleInput.value = selectedMatch.name;
                        dropdown.style.display = 'none';
                        updateAccountDetection(selectedMatch);
                    });
                });
            } else {
                dropdown.style.display = 'none';
            }

            // Check exact match
            const exact = accountMaster.find(a => a.name.toLowerCase() === query);
            if (exact) {
                updateAccountDetection(exact);
            }
        });

        // Hide dropdown when clicking outside
        document.addEventListener('click', (e) => {
            if (!titleInput.contains(e.target) && !dropdown.contains(e.target)) {
                dropdown.style.display = 'none';
            }
        });

        function updateAccountDetection(acc) {
            typeBadge.innerText = `${acc.type} (${acc.rule.split(',')[0]})`;
            typeBadgeContainer.style.display = 'block';

            // Update Live AI Hints Panel
            const aiHintContent = document.getElementById('ai-hint-content');
            if (aiHintContent) {
                aiHintContent.innerHTML = `
                    <p class="slide-down" style="margin-bottom: 6px;">
                        <i class="bx bx-check-shield text-gradient"></i> <strong>${acc.name}</strong> is classified as a <span class="badge badge-info">${acc.type}</span>.
                    </p>
                    <p class="slide-down" style="font-size: 0.9rem; color: var(--text-secondary);">
                        <i class="bx bx-bulb text-warning"></i> <strong>Golden Rule:</strong> ${acc.rule}.
                    </p>
                `;
            }
        }

        // Mutual exclusion & Live Totals
        drInput.addEventListener('input', () => {
            if (parseFloat(drInput.value) > 0) {
                crInput.value = '';
            }
            calculateTotals();
        });

        crInput.addEventListener('input', () => {
            if (parseFloat(crInput.value) > 0) {
                drInput.value = '';
                if (!titleInput.value.trim().startsWith('To ') && titleInput.value.trim().length > 0) {
                    titleInput.value = 'To ' + titleInput.value.replace(/^To\s+/i, '');
                }
            }
            calculateTotals();
        });

        if (removeBtn) {
            removeBtn.addEventListener('click', () => {
                if (rowsContainer.querySelectorAll('.journal-row').length <= 2) {
                    if (typeof showToast === 'function') showToast("A journal entry requires at least 2 rows.", "warning");
                    return;
                }
                row.remove();
                calculateTotals();
                if (typeof showToast === 'function') showToast("Row removed.", "info");
            });
        }
    }

    document.querySelectorAll('.journal-row').forEach(attachRowListeners);

    function calculateTotals() {
        let totalDr = 0;
        let totalCr = 0;

        document.querySelectorAll('.j-debit').forEach(inp => {
            totalDr += parseFloat(inp.value) || 0;
        });

        document.querySelectorAll('.j-credit').forEach(inp => {
            totalCr += parseFloat(inp.value) || 0;
        });

        if (totalDrElem) totalDrElem.innerText = `₹${totalDr.toFixed(2)}`;
        if (totalCrElem) totalCrElem.innerText = `₹${totalCr.toFixed(2)}`;

        if (tallyStatusElem && tallyPanel) {
            if (totalDr === 0 && totalCr === 0) {
                tallyStatusElem.innerHTML = `<span class="badge badge-warning"><i class="bx bx-time-five"></i> Enter Amounts</span>`;
                tallyPanel.style.borderColor = 'var(--border-color)';
                tallyPanel.style.boxShadow = 'none';
            } else if (totalDr > 0 && Math.abs(totalDr - totalCr) < 0.01) {
                tallyStatusElem.innerHTML = `<span class="badge badge-success blast-effect" style="box-shadow: 0 0 15px var(--success);"><i class="bx bx-check-double"></i> Tallied Perfectly</span>`;
                tallyPanel.style.borderColor = 'var(--success)';
                tallyPanel.style.boxShadow = '0 0 25px rgba(16, 185, 129, 0.3)';
            } else {
                const diff = Math.abs(totalDr - totalCr).toFixed(2);
                tallyStatusElem.innerHTML = `<span class="badge badge-danger"><i class="bx bx-error-circle"></i> Difference: ₹${diff}</span>`;
                tallyPanel.style.borderColor = 'var(--danger)';
                tallyPanel.style.boxShadow = '0 0 25px rgba(239, 68, 68, 0.3)';
            }
        }
    }

    journalForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        
        let totalDr = 0;
        let totalCr = 0;
        const entries = [];
        let hasErrors = false;

        document.querySelectorAll('.journal-row').forEach(row => {
            const entry_date = row.querySelector('.j-date').value;
            const account_title = row.querySelector('.j-title').value;
            const debit = parseFloat(row.querySelector('.j-debit').value) || 0;
            const credit = parseFloat(row.querySelector('.j-credit').value) || 0;

            if (account_title.trim()) {
                if (!entry_date) {
                    if (typeof showToast === 'function') showToast("Please provide a date for all entries.", "danger");
                    hasErrors = true;
                }
                entries.push({ entry_date, account_title, debit, credit, description: document.getElementById('narration')?.value || '' });
                totalDr += debit;
                totalCr += credit;
            }
        });

        if (hasErrors) return;

        if (entries.length < 2) {
            if (typeof showToast === 'function') showToast("A transaction requires at least two accounts (Debit and Credit).", "warning");
            return;
        }

        if (Math.abs(totalDr - totalCr) > 0.01) {
            if (typeof showToast === 'function') showToast(`Transaction does not tally! Difference: ₹${Math.abs(totalDr - totalCr).toFixed(2)}`, "danger");
            return;
        }

        // Submit each entry line to API
        try {
            for (const entry of entries) {
                const res = await fetch('/api/journal/add', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify(entry)
                });
                const data = await res.json();
                if (!data.success) {
                    if (typeof showToast === 'function') showToast(data.errors.join(', '), "danger");
                    return;
                }
            }

            if (typeof showToast === 'function') showToast("Journal Voucher posted successfully to General Ledger!", "success");
            journalForm.reset();
            calculateTotals();
            if (typeof window.loadJournalEntries === 'function') {
                window.loadJournalEntries();
            }
        } catch (err) {
            if (typeof showToast === 'function') showToast("Failed to post journal entry.", "danger");
        }
    });
});
