// Ledger T-Account Calculator & Viewer Logic

document.addEventListener('DOMContentLoaded', () => {
    initLedgerCalculator();
});

function initLedgerCalculator() {
    const calcBtn = document.getElementById('calculate-ledger-btn');
    if (!calcBtn) return;

    calcBtn.addEventListener('click', () => {
        let totalDr = 0;
        let totalCr = 0;

        document.querySelectorAll('.dr-amount').forEach(inp => {
            totalDr += parseFloat(inp.value) || 0;
        });

        document.querySelectorAll('.cr-amount').forEach(inp => {
            totalCr += parseFloat(inp.value) || 0;
        });

        const drTotalElem = document.getElementById('ledger-dr-total');
        const crTotalElem = document.getElementById('ledger-cr-total');
        const balanceElem = document.getElementById('ledger-closing-balance');

        // Remove any existing balancing row before recalculating
        document.querySelectorAll('.balancing-row').forEach(r => r.remove());

        const grandTotal = Math.max(totalDr, totalCr);
        let balance = Math.abs(totalDr - totalCr);
        let balanceText = "Nil Balance";

        if (totalDr > totalCr) {
            balanceText = `By Balance c/d (₹${balance.toFixed(2)})`;
            if (crTotalElem) crTotalElem.parentElement.insertAdjacentHTML('beforebegin', `
                <div class="t-row balancing-row" style="color:var(--warning); font-weight:600;">
                    <span>By Balance c/d</span>
                    <span>₹${balance.toFixed(2)}</span>
                </div>
            `);
        } else if (totalCr > totalDr) {
            balanceText = `To Balance c/d (₹${balance.toFixed(2)})`;
            if (drTotalElem) drTotalElem.parentElement.insertAdjacentHTML('beforebegin', `
                <div class="t-row balancing-row" style="color:var(--warning); font-weight:600;">
                    <span>To Balance c/d</span>
                    <span>₹${balance.toFixed(2)}</span>
                </div>
            `);
        }

        if (drTotalElem) drTotalElem.innerText = `₹${grandTotal.toFixed(2)}`;
        if (crTotalElem) crTotalElem.innerText = `₹${grandTotal.toFixed(2)}`;
        if (balanceElem) balanceElem.innerHTML = `<span class="badge badge-warning">${balanceText}</span>`;

        if (typeof showToast === 'function') {
            showToast("Ledger balanced successfully!", "success");
        }
        calcBtn.disabled = true;
    });
}
