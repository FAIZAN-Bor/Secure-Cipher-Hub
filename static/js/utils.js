// Utility Functions for Cryptography Suite

// Theme Management
function toggleTheme() {
    const body = document.body;
    const toggle = document.querySelector('.theme-toggle');
    
    body.classList.toggle('light-mode');
    if (toggle) toggle.classList.toggle('light');
    
    const theme = body.classList.contains('light-mode') ? 'light' : 'dark';
    localStorage.setItem('theme', theme);
    
    showToast(`Switched to ${theme} mode`, 'success');
}

function loadTheme() {
    const savedTheme = localStorage.getItem('theme');
    if (savedTheme === 'light') {
        document.body.classList.add('light-mode');
        const toggle = document.querySelector('.theme-toggle');
        if (toggle) toggle.classList.add('light');
    }
}

// Toast Notifications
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

// Copy to Clipboard
function copyToClipboard(elementId = 'output') {
    const output = document.getElementById(elementId);
    if (!output) return;
    
    const text = output.textContent;
    
    if (!text || text === '⏳ Your results will be displayed here...') {
        showToast('⚠️ No content available', 'warning');
        return;
    }
    
    navigator.clipboard.writeText(text).then(() => {
        const copyBtn = document.getElementById('copyBtn');
        if (copyBtn) {
            copyBtn.textContent = '✓ Copied!';
            copyBtn.classList.add('copied');
            
            setTimeout(() => {
                copyBtn.textContent = '📋 Copy';
                copyBtn.classList.remove('copied');
            }, 2000);
        }
        showToast('📋 Content copied successfully!', 'success');
    }).catch(err => {
        showToast('❌ Copy operation failed', 'error');
        console.error('Copy error:', err);
    });
}

// Character Counter
function updateCharCount(textarea, counterId = 'charCounter') {
    const counter = document.getElementById(counterId);
    if (counter) {
        const count = textarea.value.length;
        counter.textContent = `${count} character${count !== 1 ? 's' : ''}`;
    }
}

// Progress Bar
function updateProgress(percent) {
    const progressBar = document.getElementById('progressBar');
    if (progressBar) {
        progressBar.style.width = `${percent}%`;
    }
}

// Loading Spinner
function showSpinner(show) {
    const overlay = document.getElementById('loadingOverlay');
    if (overlay) {
        overlay.className = show ? 'loading-overlay active' : 'loading-overlay';
    }
}

// Output Display with Styling
function showOutput(message, type = 'info') {
    const outputBox = document.getElementById('output');
    if (!outputBox) return;
    
    outputBox.textContent = message;
    outputBox.className = 'output-box';
    
    if (type === 'success') {
        outputBox.style.borderColor = '#43e97b';
    } else if (type === 'error') {
        outputBox.style.borderColor = '#f5576c';
    } else {
        outputBox.style.borderColor = '#2a2a4a';
    }
}

// Input Validation
function validateTextField(fieldId, errorMessage) {
    const field = document.getElementById(fieldId);
    if (!field) return false;
    
    if (!field.value.trim()) {
        field.classList.add('error');
        showToast('⚠️ ' + errorMessage, 'error');
        return false;
    }
    
    field.classList.remove('error');
    field.classList.add('success');
    return true;
}

function validateNumberField(fieldId, min, max, errorMessage) {
    const field = document.getElementById(fieldId);
    if (!field) return false;
    
    const value = parseInt(field.value);
    if (isNaN(value) || value < min || value > max) {
        field.classList.add('error');
        showToast('⚠️ ' + errorMessage, 'error');
        return false;
    }
    
    field.classList.remove('error');
    field.classList.add('success');
    return true;
}

// Clear All Input Fields
function clearAllFields(...fieldIds) {
    fieldIds.forEach(id => {
        const field = document.getElementById(id);
        if (field) {
            field.value = '';
            field.classList.remove('error', 'success');
        }
    });
    
    const output = document.getElementById('output');
    if (output) output.textContent = '';
    
    updateProgress(0);
    showToast('♻️ Form reset complete', 'success');
}

// Smooth Scroll to Top
function scrollToTop() {
    window.scrollTo({
        top: 0,
        behavior: 'smooth'
    });
}

// Download Text as File
function downloadAsFile(content, filename) {
    const blob = new Blob([content], { type: 'text/plain' });
    const url = window.URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = filename;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    window.URL.revokeObjectURL(url);
    showToast(`📥 File saved: ${filename}`, 'success');
}

// Format JSON for Display
function formatJSON(obj) {
    return JSON.stringify(obj, null, 2);
}

// Debounce Function
function debounce(func, wait) {
    let timeout;
    return function executedFunction(...args) {
        const later = () => {
            clearTimeout(timeout);
            func(...args);
        };
        clearTimeout(timeout);
        timeout = setTimeout(later, wait);
    };
}

// Initialize Common Features
function initializeCommonFeatures() {
    // Load theme
    loadTheme();
    
    // Keyboard shortcuts
    document.addEventListener('keydown', function(e) {
        // Ctrl+K to toggle theme
        if (e.ctrlKey && e.key === 'k') {
            e.preventDefault();
            toggleTheme();
        }
    });
    
    // FAB visibility on scroll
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
    
    // Initialize FAB
    const fab = document.querySelector('.fab');
    if (fab) {
        fab.style.opacity = '0';
        fab.style.pointerEvents = 'none';
    }
}

// Initialize on DOM load
if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initializeCommonFeatures);
} else {
    initializeCommonFeatures();
}

// Export functions for use in other scripts
window.CryptoUtils = {
    toggleTheme,
    showToast,
    copyToClipboard,
    updateCharCount,
    updateProgress,
    showSpinner,
    showOutput,
    validateTextField,
    validateNumberField,
    clearAllFields,
    scrollToTop,
    downloadAsFile,
    formatJSON,
    debounce
};
