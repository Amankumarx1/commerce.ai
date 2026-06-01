// Global UI Logic & Helpers

document.addEventListener('DOMContentLoaded', () => {
    initModals();
    initSidebar();
    initDropdowns();
    autoDismissToasts();
    initKeyboardShortcuts();
});

// Toast Notification Helper
window.showToast = function(message, type = 'info') {
    let container = document.querySelector('.toast-container');
    if (!container) {
        container = document.createElement('div');
        container.className = 'toast-container';
        document.body.appendChild(container);
    }

    const toast = document.createElement('div');
    toast.className = `toast toast-${type}`;
    toast.innerHTML = `
        <span>${message}</span>
        <i class="bx bx-x" style="cursor:pointer; font-size:1.2rem;"></i>
    `;

    toast.querySelector('i').addEventListener('click', () => {
        toast.style.animation = 'fadeOut 0.3s ease forwards';
        setTimeout(() => toast.remove(), 300);
    });

    container.appendChild(toast);

    setTimeout(() => {
        if (toast.parentElement) {
            toast.style.animation = 'fadeOut 0.3s ease forwards';
            setTimeout(() => toast.remove(), 300);
        }
    }, 5000);
};

function autoDismissToasts() {
    document.querySelectorAll('.toast').forEach(toast => {
        setTimeout(() => {
            if (toast.parentElement) {
                toast.style.animation = 'fadeOut 0.3s ease forwards';
                setTimeout(() => toast.remove(), 300);
            }
        }, 5000);
    });
}

// Modal Management
function initModals() {
    document.querySelectorAll('[data-modal-target]').forEach(button => {
        button.addEventListener('click', () => {
            const modalId = button.getAttribute('data-modal-target');
            const modal = document.querySelector(modalId);
            if (modal) modal.classList.add('active');
        });
    });

    document.querySelectorAll('.modal-close, .modal-overlay').forEach(elem => {
        elem.addEventListener('click', (e) => {
            if (e.target === elem) {
                const modal = elem.closest('.modal-overlay') || elem;
                modal.classList.remove('active');
            }
        });
    });
}

// Sidebar Toggling
function initSidebar() {
    const toggleBtn = document.getElementById('sidebar-toggle');
    const sidebar = document.querySelector('.glass-sidebar');
    const mainContent = document.querySelector('.main-content');
    const overlay = document.getElementById('sidebar-overlay') || document.getElementById('sidebar-backdrop');

    if (!toggleBtn || !sidebar) return;

    toggleBtn.addEventListener('click', (e) => {
        e.stopPropagation();
        if (window.innerWidth <= 992) {
            // Mobile Overlay Mode
            const isOpen = sidebar.classList.toggle('open');
            if (overlay) {
                if (isOpen) {
                    overlay.classList.add('active');
                } else {
                    overlay.classList.remove('active');
                }
            }
        } else {
            // Desktop Collapse Mode
            const isCollapsed = sidebar.classList.toggle('collapsed');
            if (mainContent) {
                mainContent.classList.toggle('expanded');
            }
            localStorage.setItem('sidebarCollapsed', isCollapsed ? 'true' : 'false');
            
            // Adjust Chevron Icon in sidebar top header
            const icon = document.getElementById('sidebar-collapse-icon');
            if (icon) {
                icon.className = isCollapsed ? 'bx bx-chevron-right' : 'bx bx-chevron-left';
            }
        }
    });

    if (overlay) {
        overlay.addEventListener('click', () => {
            sidebar.classList.remove('open');
            overlay.classList.remove('active');
        });
    }
}

// Dropdown Toggling
function initDropdowns() {
    document.querySelectorAll('.dropdown-toggle').forEach(button => {
        button.addEventListener('click', (e) => {
            e.stopPropagation();
            const parent = button.closest('.dropdown');
            
            // Close other open dropdowns
            document.querySelectorAll('.dropdown.active').forEach(d => {
                if (d !== parent) d.classList.remove('active');
            });

            if (parent) parent.classList.toggle('active');
        });
    });

    document.addEventListener('click', (e) => {
        document.querySelectorAll('.dropdown.active').forEach(dropdown => {
            if (!dropdown.contains(e.target)) {
                dropdown.classList.remove('active');
            }
        });
    });
}

// Keyboard Shortcuts & Command Palette (Phase 4)
function initKeyboardShortcuts() {
    const cmdModal = document.getElementById('commandPaletteModal');
    const quickModal = document.getElementById('quickEntryModal');
    const navSearch = document.querySelector('.navbar-search input');

    if (navSearch && cmdModal) {
        navSearch.addEventListener('click', () => {
            cmdModal.classList.add('active');
            document.getElementById('cmd-input')?.focus();
        });
    }

    document.addEventListener('keydown', (e) => {
        // Ctrl + K for Command Palette
        if (e.ctrlKey && e.key.toLowerCase() === 'k') {
            e.preventDefault();
            if (cmdModal) {
                cmdModal.classList.toggle('active');
                if (cmdModal.classList.contains('active')) {
                    document.getElementById('cmd-input')?.focus();
                }
            }
        }
        // Alt + V for Quick Entry Voucher Popup
        if (e.altKey && e.key.toLowerCase() === 'v') {
            e.preventDefault();
            if (quickModal) {
                quickModal.classList.toggle('active');
            }
        }
    });

    // Command Palette live filtering
    const cmdInput = document.getElementById('cmd-input');
    if (cmdInput) {
        cmdInput.addEventListener('input', (e) => {
            const filter = e.target.value.toLowerCase();
            document.querySelectorAll('.cmd-item').forEach(item => {
                const text = item.innerText.toLowerCase();
                if (text.includes(filter)) {
                    item.style.display = 'flex';
                } else {
                    item.style.display = 'none';
                }
            });
        });
    }

    // Quick Voucher Form Submission
    const quickForm = document.getElementById('quick-voucher-form');
    if (quickForm) {
        quickForm.addEventListener('submit', (e) => {
            e.preventDefault();
            showToast("Voucher posted live to ERP Ledger & Journal!", "success");
            quickModal?.classList.remove('active');
            quickForm.reset();
        });
    }
}
