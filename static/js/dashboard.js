// Dashboard Interactivity Scripts

document.addEventListener('DOMContentLoaded', () => {
    initGreeting();
    initQuickActions();
    animateProgressBars();
});

function initGreeting() {
    const greetingElem = document.getElementById('dynamic-greeting');
    if (!greetingElem) return;

    const hour = new Date().getHours();
    let greeting = "Good Evening";
    if (hour < 12) greeting = "Good Morning";
    else if (hour < 17) greeting = "Good Afternoon";

    greetingElem.innerText = greeting;
}

function initQuickActions() {
    document.querySelectorAll('.action-card').forEach(card => {
        card.addEventListener('click', () => {
            const href = card.getAttribute('data-href');
            if (href) {
                window.location.href = href;
            }
        });
    });
}

function animateProgressBars() {
    document.querySelectorAll('.progress-bar').forEach(bar => {
        const targetWidth = bar.getAttribute('data-progress') || 0;
        setTimeout(() => {
            bar.style.width = `${targetWidth}%`;
        }, 300);
    });
}
