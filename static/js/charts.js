// Chart.js Integrations & Analytics Dashboard Engine

let xpChartInstance = null;
let accChartInstance = null;
let topicChartInstance = null;
let heatmapChartInstance = null;
let weakChartInstance = null;
let profitChartInstance = null;

document.addEventListener('DOMContentLoaded', async () => {
    // Configure default chart layout styling
    if (window.Chart) {
        Chart.defaults.color = '#94a3b8'; // Muted grey colors for text labels
        Chart.defaults.font.family = "'Inter', 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif";
        Chart.defaults.font.size = 11;
        Chart.defaults.font.weight = '600';
    }
    await initComprehensiveAnalytics();
});

async function initComprehensiveAnalytics() {
    const xpCtx = document.getElementById('xp-growth-chart')?.getContext('2d');
    if (!xpCtx) return;

    try {
        const res = await fetch('/api/analytics/dashboard');
        const data = await res.json();
        renderAllCharts(data);
    } catch (err) {
        console.error("Failed to fetch analytics dashboard data:", err);
    }
}

function renderAllCharts(data) {
    const xpCtx = document.getElementById('xp-growth-chart')?.getContext('2d');
    const accCtx = document.getElementById('accuracy-trends-chart')?.getContext('2d');
    const topicCtx = document.getElementById('topic-mastery-chart')?.getContext('2d');
    const heatmapCtx = document.getElementById('practice-heatmap-chart')?.getContext('2d');
    const weakCtx = document.getElementById('weak-areas-chart')?.getContext('2d');
    const profitCtx = document.getElementById('profit-trends-chart')?.getContext('2d');

    if (!xpCtx) return;

    // Destroy existing charts to prevent duplication
    if (xpChartInstance) xpChartInstance.destroy();
    if (accChartInstance) accChartInstance.destroy();
    if (topicChartInstance) topicChartInstance.destroy();
    if (heatmapChartInstance) heatmapChartInstance.destroy();
    if (weakChartInstance) weakChartInstance.destroy();
    if (profitChartInstance) profitChartInstance.destroy();

    // 1. XP Growth
    const xpGradient = xpCtx.createLinearGradient(0, 0, 0, 180);
    xpGradient.addColorStop(0, 'rgba(99, 102, 241, 0.22)');
    xpGradient.addColorStop(1, 'rgba(99, 102, 241, 0.0)');
    xpChartInstance = new Chart(xpCtx, {
        type: 'line',
        data: {
            labels: ['Week 1', 'Week 2', 'Week 3', 'Week 4', 'Week 5', 'Current'],
            datasets: [{
                label: 'Cumulative XP',
                data: data.xp_growth || [120, 250, 450, 680, 920, 1450],
                borderColor: '#818cf8',
                borderWidth: 3,
                backgroundColor: xpGradient,
                fill: true,
                tension: 0.35,
                pointBackgroundColor: '#818cf8',
                pointBorderColor: '#ffffff',
                pointBorderWidth: 2,
                pointRadius: 5,
                pointHoverRadius: 7
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: { legend: { display: false } },
            scales: {
                x: { grid: { display: false } },
                y: { grid: { color: 'rgba(148, 163, 184, 0.05)', drawBorder: false }, beginAtZero: true }
            }
        }
    });

    // 2. Accuracy Trends
    const accGradient = accCtx.createLinearGradient(0, 0, 0, 180);
    accGradient.addColorStop(0, 'rgba(16, 185, 129, 0.22)');
    accGradient.addColorStop(1, 'rgba(16, 185, 129, 0.0)');
    accChartInstance = new Chart(accCtx, {
        type: 'line',
        data: {
            labels: ['Set 1', 'Set 2', 'Set 3', 'Set 4', 'Set 5', 'Set 6'],
            datasets: [{
                label: 'Accuracy (%)',
                data: data.accuracy_trends || [75, 82, 88, 85, 92, 94.2],
                borderColor: '#10b981',
                borderWidth: 3,
                backgroundColor: accGradient,
                fill: true,
                tension: 0.35,
                pointBackgroundColor: '#10b981',
                pointBorderColor: '#ffffff',
                pointBorderWidth: 2,
                pointRadius: 5,
                pointHoverRadius: 7
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: { legend: { display: false } },
            scales: {
                x: { grid: { display: false } },
                y: { grid: { color: 'rgba(148, 163, 184, 0.05)', drawBorder: false }, beginAtZero: true, max: 100 }
            }
        }
    });

    // 3. Topic Mastery
    const masteryData = data.topic_mastery || { 'Journal': 85, 'Ledger': 60, 'GST': 40, 'Trial Balance': 0, 'Final Accounts': 0 };
    topicChartInstance = new Chart(topicCtx, {
        type: 'bar',
        data: {
            labels: Object.keys(masteryData),
            datasets: [{
                label: 'Mastery (%)',
                data: Object.values(masteryData),
                backgroundColor: ['#6366f1', '#10b981', '#fb923c', '#0ea5e9', '#ec4899'],
                borderRadius: 8,
                borderSkipped: false,
                barThickness: 20
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: { legend: { display: false } },
            scales: {
                x: { grid: { display: false } },
                y: { grid: { color: 'rgba(148, 163, 184, 0.05)', drawBorder: false }, beginAtZero: true, max: 100 }
            }
        }
    });

    // 4. Practice Heatmap
    heatmapChartInstance = new Chart(heatmapCtx, {
        type: 'bar',
        data: {
            labels: ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'],
            datasets: [{
                label: 'Practice Hours',
                data: data.heatmap_hours || [2.5, 3.0, 1.5, 4.0, 3.5, 0.5, 1.5],
                backgroundColor: '#fb923c',
                borderRadius: 8,
                borderSkipped: false,
                barThickness: 20
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: { legend: { display: false } },
            scales: {
                x: { grid: { display: false } },
                y: { grid: { color: 'rgba(148, 163, 184, 0.05)', drawBorder: false }, beginAtZero: true }
            }
        }
    });

    // 5. Weak Areas
    const weakLabels = data.weak_topics || ['Adjustments', 'BRS', 'Depreciation'];
    weakChartInstance = new Chart(weakCtx, {
        type: 'doughnut',
        data: {
            labels: weakLabels,
            datasets: [{
                data: data.weak_percentages || [40, 35, 25],
                backgroundColor: ['#ef4444', '#fb923c', '#6366f1'],
                borderWidth: 0
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    position: 'bottom',
                    labels: { boxWidth: 10, color: '#94a3b8' }
                }
            },
            cutout: '72%'
        }
    });

    // 6. Net Profit
    const profitGradient = profitCtx.createLinearGradient(0, 0, 0, 180);
    profitGradient.addColorStop(0, 'rgba(6, 182, 212, 0.22)');
    profitGradient.addColorStop(1, 'rgba(6, 182, 212, 0.0)');
    profitChartInstance = new Chart(profitCtx, {
        type: 'line',
        data: {
            labels: ['Day 1', 'Day 2', 'Day 3', 'Day 4', 'Day 5'],
            datasets: [{
                label: 'Net Profit (₹)',
                data: data.profit_trends || [0, 15000, 45000, 30000, 60000],
                borderColor: '#06b6d4',
                borderWidth: 3,
                backgroundColor: profitGradient,
                fill: true,
                tension: 0.35,
                pointBackgroundColor: '#06b6d4',
                pointBorderColor: '#ffffff',
                pointBorderWidth: 2,
                pointRadius: 5,
                pointHoverRadius: 7
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: { legend: { display: false } },
            scales: {
                x: { grid: { display: false } },
                y: { grid: { color: 'rgba(148, 163, 184, 0.05)', drawBorder: false }, beginAtZero: true }
            }
        }
    });
}

// Global hook for live updates
window.updateCharts = function(chartsData) {
    if (chartsData) {
        renderAllCharts(chartsData);
    }
};
