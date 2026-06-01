// Accounts.AI Theme Management System
(function() {
    // 1. Fetch saved preference or default to 'light'
    const savedTheme = localStorage.getItem('theme') || 'light';
    
    // 2. Determine active theme (resolve 'system' preference)
    let activeTheme = savedTheme;
    if (savedTheme === 'system') {
        activeTheme = window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
    }
    
    // 3. Apply early theme classes to html/body to prevent flash
    document.documentElement.setAttribute('data-theme', activeTheme);
    if (activeTheme === 'dark') {
        document.documentElement.classList.add('dark');
        document.addEventListener('DOMContentLoaded', () => {
            document.body.classList.remove('light-theme');
            document.body.classList.add('dark-theme');
        });
    } else {
        document.documentElement.classList.remove('dark');
        document.addEventListener('DOMContentLoaded', () => {
            document.body.classList.remove('dark-theme');
            document.body.classList.add('light-theme');
        });
    }

    // Function to apply theme changes dynamically
    window.applyTheme = function(theme) {
        let targetTheme = theme;
        if (theme === 'system') {
            targetTheme = window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
        }
        
        localStorage.setItem('theme', theme);
        document.documentElement.setAttribute('data-theme', targetTheme);
        
        if (targetTheme === 'dark') {
            document.documentElement.classList.add('dark');
            if (document.body) {
                document.body.classList.remove('light-theme');
                document.body.classList.add('dark-theme');
            }
        } else {
            document.documentElement.classList.remove('dark');
            if (document.body) {
                document.body.classList.remove('dark-theme');
                document.body.classList.add('light-theme');
            }
        }
        
        // Sync header theme-toggle button icon
        const themeBtnIcon = document.querySelector('#theme-toggle i');
        if (themeBtnIcon) {
            themeBtnIcon.className = targetTheme === 'light' ? 'bx bx-moon' : 'bx bx-sun';
        }
        
        // Sync profile segmented control buttons if they exist
        document.querySelectorAll('.theme-segment-btn').forEach(btn => {
            if (btn.getAttribute('data-theme-val') === theme) {
                btn.classList.add('active');
            } else {
                btn.classList.remove('active');
            }
        });
    };

    // System theme change listener
    window.matchMedia('(prefers-color-scheme: dark)').addEventListener('change', e => {
        if (localStorage.getItem('theme') === 'system') {
            window.applyTheme('system');
        }
    });

    // Run theme initialization on DOMContentLoaded to set correct toggle states
    document.addEventListener('DOMContentLoaded', () => {
        const themeBtn = document.getElementById('theme-toggle');
        if (themeBtn) {
            // Update icon on load
            const resolvedTheme = document.documentElement.getAttribute('data-theme');
            const themeBtnIcon = themeBtn.querySelector('i');
            if (themeBtnIcon) {
                themeBtnIcon.className = resolvedTheme === 'light' ? 'bx bx-moon' : 'bx bx-sun';
            }
            
            // Add click listener
            themeBtn.addEventListener('click', () => {
                const current = localStorage.getItem('theme') || 'light';
                const next = current === 'dark' ? 'light' : 'dark';
                window.applyTheme(next);
            });
        }
        
        // Setup listeners for Segmented Theme Selector in Profile
        document.querySelectorAll('.theme-segment-btn').forEach(btn => {
            const val = btn.getAttribute('data-theme-val');
            
            // Set initial active states
            if (val === savedTheme) {
                btn.classList.add('active');
            } else {
                btn.classList.remove('active');
            }
            
            btn.addEventListener('click', () => {
                window.applyTheme(val);
                if (typeof showToast === 'function') {
                    showToast(`Theme changed to ${val.charAt(0).toUpperCase() + val.slice(1)} Mode.`, 'info');
                }
            });
        });
    });
})();
