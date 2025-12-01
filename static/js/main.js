// Main JavaScript for index page

document.addEventListener('DOMContentLoaded', function() {
    // Apply card colors
    const cards = document.querySelectorAll('.module-card');
    cards.forEach(card => {
        const color = card.getAttribute('data-color');
        if (color) {
            card.style.setProperty('--card-color', color);
        }
    });

    // Add pulse animation on load
    cards.forEach((card, index) => {
        setTimeout(() => {
            card.classList.add('pulse');
            setTimeout(() => card.classList.remove('pulse'), 600);
        }, index * 100);
    });

    // Load saved theme
    const savedTheme = localStorage.getItem('theme');
    if (savedTheme === 'light') {
        document.body.classList.add('light-mode');
        const toggle = document.querySelector('.theme-toggle');
        if (toggle) toggle.classList.add('light');
    }

    // Keyboard shortcuts
    document.addEventListener('keydown', function(e) {
        // Ctrl+K to toggle theme
        if (e.ctrlKey && e.key === 'k') {
            e.preventDefault();
            toggleTheme();
        }
    });

    // Make cards clickable
    cards.forEach(card => {
        card.addEventListener('click', function(e) {
            if (!e.target.classList.contains('btn')) {
                const firstBtn = this.querySelector('.btn');
                if (firstBtn) {
                    firstBtn.click();
                }
            }
        });
    });

    // Welcome message
    setTimeout(() => {
        showToast('🛡️ Welcome to SecureCipher Hub!', 'success');
    }, 500);
});

// Theme Toggle Function
function toggleTheme() {
    const body = document.body;
    const toggle = document.querySelector('.theme-toggle');
    
    body.classList.toggle('light-mode');
    if (toggle) toggle.classList.toggle('light');
    
    const theme = body.classList.contains('light-mode') ? 'light' : 'dark';
    localStorage.setItem('theme', theme);
    
    showToast(`✨ ${theme.charAt(0).toUpperCase() + theme.slice(1)} theme activated`, 'success');
}

// Scroll to Top Function
function scrollToTop() {
    window.scrollTo({
        top: 0,
        behavior: 'smooth'
    });
}

// Toast Notification Function
function showToast(message, type = 'success') {
    const toast = document.getElementById('toast');
    if (!toast) return;
    
    toast.textContent = message;
    toast.className = `toast ${type}`;
    
    setTimeout(() => toast.classList.add('show'), 100);
    
    setTimeout(() => {
        toast.classList.remove('show');
    }, 3000);
}

// Show/Hide FAB based on scroll
window.addEventListener('scroll', function() {
    const fab = document.querySelector('.fab');
    if (fab) {
        if (window.scrollY > 300) {
            fab.style.opacity = '1';
            fab.style.pointerEvents = 'all';
        } else {
            fab.style.opacity = '0';
            fab.style.pointerEvents = 'none';
        }
    }
});

// Initialize FAB visibility
document.addEventListener('DOMContentLoaded', function() {
    const fab = document.querySelector('.fab');
    if (fab) {
        fab.style.opacity = '0';
        fab.style.pointerEvents = 'none';
    }
});
