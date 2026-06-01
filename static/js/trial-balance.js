// Trial Balance Worksheet Logic

document.addEventListener('DOMContentLoaded', () => {
    const checkBtn = document.getElementById('check-tb-btn');
    if (!checkBtn) return;

    checkBtn.addEventListener('click', () => {
        let totalDr = 0;
        let totalCr = 0;

        document.querySelectorAll('.tb-dr').forEach(inp => {
            totalDr += parseFloat(inp.value) || 0;
        });

        document.querySelectorAll('.tb-cr').forEach(inp => {
            totalCr += parseFloat(inp.value) || 0;
        });

        const totalDrElem = document.getElementById('tb-total-dr');
        const totalCrElem = document.getElementById('tb-total-cr');
        const statusElem = document.getElementById('tb-status');

        if (totalDrElem) totalDrElem.innerText = `₹${totalDr.toFixed(2)}`;
        if (totalCrElem) totalCrElem.innerText = `₹${totalCr.toFixed(2)}`;

        if (statusElem) {
            if (totalDr > 0 && Math.abs(totalDr - totalCr) < 0.01) {
                statusElem.innerHTML = `<span class="badge badge-success blast-effect"><i class="bx bx-check-double"></i> Trial Balance Tallied!</span>`;
                if (typeof showToast === 'function') showToast("Excellent! Trial Balance tallies perfectly.", "success");
            } else {
                const diff = Math.abs(totalDr - totalCr).toFixed(2);
                statusElem.innerHTML = `<span class="badge badge-danger"><i class="bx bx-error"></i> Suspense A/c Required (₹${diff})</span>`;
                if (typeof showToast === 'function') showToast(`Trial Balance mismatch of ₹${diff}. Check your ledger postings!`, "danger");
            }
        }
    });
});
