// Advanced Accounting Simulations Logic

document.addEventListener('DOMContentLoaded', () => {
    initFinalAccountBuilder();
    initBusinessSimulation();
    initTallySimulation();
});

// 1. Final Account Builder
function initFinalAccountBuilder() {
    const builderForm = document.getElementById('final-account-builder');
    if (!builderForm) return;

    builderForm.addEventListener('submit', (e) => {
        e.preventDefault();

        let tradingDr = 0, tradingCr = 0;
        let plDr = 0, plCr = 0;
        let assets = 0, liabilities = 0;

        document.querySelectorAll('.fa-item').forEach(row => {
            const amount = parseFloat(row.querySelector('.fa-amount').value) || 0;
            const type = row.querySelector('.fa-type').value;

            if (type === 'trading_dr') tradingDr += amount;
            else if (type === 'trading_cr') tradingCr += amount;
            else if (type === 'pl_dr') plDr += amount;
            else if (type === 'pl_cr') plCr += amount;
            else if (type === 'asset') assets += amount;
            else if (type === 'liability') liabilities += amount;
        });

        const grossProfit = tradingCr - tradingDr;
        if (grossProfit > 0) plCr += grossProfit;
        else plDr += Math.abs(grossProfit);

        const netProfit = plCr - plDr;
        if (netProfit > 0) liabilities += netProfit;
        else liabilities -= Math.abs(netProfit);

        document.getElementById('gp-result').innerText = `₹${grossProfit.toFixed(2)}`;
        document.getElementById('np-result').innerText = `₹${netProfit.toFixed(2)}`;
        document.getElementById('bs-assets').innerText = `₹${assets.toFixed(2)}`;
        document.getElementById('bs-liabilities').innerText = `₹${liabilities.toFixed(2)}`;

        const bsStatus = document.getElementById('bs-status');
        if (Math.abs(assets - liabilities) < 0.01) {
            bsStatus.innerHTML = `<span class="badge badge-success blast-effect">Balance Sheet Tallied!</span>`;
            if (typeof showToast === 'function') showToast("Congratulations! Final Accounts prepared and Balance Sheet tallied.", "success");
        } else {
            bsStatus.innerHTML = `<span class="badge badge-danger">Mismatch (₹${Math.abs(assets - liabilities).toFixed(2)})</span>`;
            if (typeof showToast === 'function') showToast("Balance Sheet does not tally. Check your item classifications.", "danger");
        }
    });
}

// 2. Business Simulation
function initBusinessSimulation() {
    const startBtn = document.getElementById('start-sim-btn');
    if (!startBtn) return;

    let cash = 500000;
    let inventory = 100000;
    let bankLoan = 0;
    let day = 1;

    const cashElem = document.getElementById('sim-cash');
    const invElem = document.getElementById('sim-inventory');
    const loanElem = document.getElementById('sim-loan');
    const dayElem = document.getElementById('sim-day');
    const logElem = document.getElementById('sim-log');

    function updateSimUI() {
        if (cashElem) cashElem.innerText = `₹${cash.toLocaleString()}`;
        if (invElem) invElem.innerText = `₹${inventory.toLocaleString()}`;
        if (loanElem) loanElem.innerText = `₹${bankLoan.toLocaleString()}`;
        if (dayElem) dayElem.innerText = `Day ${day}`;
    }

    function addLog(msg) {
        if (logElem) logElem.insertAdjacentHTML('afterbegin', `<p class="slide-down"><strong>Day ${day}:</strong> ${msg}</p>`);
    }

    document.getElementById('buy-goods-btn')?.addEventListener('click', () => {
        if (cash >= 50000) {
            cash -= 50000;
            inventory += 50000;
            day++;
            addLog("Purchased inventory worth ₹50,000 for cash.");
            updateSimUI();
        } else {
            if (typeof showToast === 'function') showToast("Insufficient cash to buy goods!", "danger");
        }
    });

    document.getElementById('sell-goods-btn')?.addEventListener('click', () => {
        if (inventory >= 30000) {
            inventory -= 30000;
            const salesRevenue = 45000; // 50% profit
            cash += salesRevenue;
            day++;
            addLog(`Sold goods costing ₹30,000 for ₹45,000 cash (Profit: ₹15,000).`);
            updateSimUI();
        } else {
            if (typeof showToast === 'function') showToast("Insufficient inventory to sell!", "danger");
        }
    });

    document.getElementById('take-loan-btn')?.addEventListener('click', () => {
        bankLoan += 200000;
        cash += 200000;
        day++;
        addLog("Took a bank loan of ₹2,00,000.");
        updateSimUI();
    });

    updateSimUI();
}

// 3. Tally ERP Simulation
function initTallySimulation() {
    const menuItems = document.querySelectorAll('.tally-menu-item');
    const screens = document.querySelectorAll('.tally-screen');

    if (!menuItems.length) return;

    menuItems.forEach(item => {
        item.addEventListener('click', () => {
            const target = item.getAttribute('data-screen');
            screens.forEach(s => s.classList.remove('active'));
            document.getElementById(target)?.classList.add('active');
        });
    });
}
