// Caesar Cipher JavaScript

async function encryptCaesar() {
    const text = document.getElementById('text').value;
    const shift = document.getElementById('shift').value;
    
    if (!validateInput()) {
        return;
    }

    showSpinner(true);
    updateProgress(30);

    try {
        updateProgress(50);
        const response = await fetch('/api/caesar/encrypt', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                plaintext: text,
                shift: parseInt(shift)
            })
        });

        updateProgress(80);
        const data = await response.json();
        
        if (data.success) {
            showOutput(`✅ Encoding Complete!\n\nEncoded Text: ${data.ciphertext}`, 'success');
            showToast('🔐 Message encoded successfully!', 'success');
            updateProgress(100);
        } else {
            showOutput(`❌ Error: ${data.error}`, 'error');
            showToast('Encryption failed', 'error');
        }
    } catch (error) {
        showOutput(`❌ Error: ${error.message}`, 'error');
        showToast('Connection error', 'error');
    } finally {
        showSpinner(false);
        setTimeout(() => updateProgress(0), 500);
    }
}

async function decryptCaesar() {
    const text = document.getElementById('text').value;
    const shift = document.getElementById('shift').value;
    
    if (!validateInput()) {
        return;
    }

    showSpinner(true);
    updateProgress(30);

    try {
        updateProgress(50);
        const response = await fetch('/api/caesar/decrypt', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                ciphertext: text,
                shift: parseInt(shift)
            })
        });

        updateProgress(80);
        const data = await response.json();
        
        if (data.success) {
            showOutput(`✅ Decoding Complete!\n\nDecoded Message: ${data.plaintext}`, 'success');
            showToast('🔑 Message decoded successfully!', 'success');
            updateProgress(100);
        } else {
            showOutput(`❌ Error: ${data.error}`, 'error');
            showToast('Decryption failed', 'error');
        }
    } catch (error) {
        showOutput(`❌ Error: ${error.message}`, 'error');
        showToast('Connection error', 'error');
    } finally {
        showSpinner(false);
        setTimeout(() => updateProgress(0), 500);
    }
}

async function showEncryptSteps() {
    const text = document.getElementById('text').value;
    const shift = document.getElementById('shift').value;
    
    if (!text) {
        showOutput('Please enter text first', 'error');
        return;
    }

    showSpinner(true);

    try {
        const response = await fetch('/api/caesar/encrypt', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                plaintext: text,
                shift: parseInt(shift)
            })
        });

        const data = await response.json();
        
        if (data.success) {
            showOutput(data.calculation, 'info');
        } else {
            showOutput(`Error: ${data.error}`, 'error');
        }
    } catch (error) {
        showOutput(`Error: ${error.message}`, 'error');
    } finally {
        showSpinner(false);
    }
}

async function showDecryptSteps() {
    const text = document.getElementById('text').value;
    const shift = document.getElementById('shift').value;
    
    if (!text) {
        showOutput('Please enter text first', 'error');
        return;
    }

    showSpinner(true);

    try {
        const response = await fetch('/api/caesar/decrypt', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                ciphertext: text,
                shift: parseInt(shift)
            })
        });

        const data = await response.json();
        
        if (data.success) {
            showOutput(data.calculation, 'info');
        } else {
            showOutput(`Error: ${data.error}`, 'error');
        }
    } catch (error) {
        showOutput(`Error: ${error.message}`, 'error');
    } finally {
        showSpinner(false);
    }
}

function clearFields() {
    document.getElementById('text').value = '';
    document.getElementById('output').textContent = '';
}

function showOutput(message, type = 'info') {
    const outputBox = document.getElementById('output');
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

function showSpinner(show) {
    const overlay = document.getElementById('loadingOverlay');
    if (overlay) {
        overlay.className = show ? 'loading-overlay active' : 'loading-overlay';
    }
}

// Character Counter
function updateCharCount(textarea) {
    const counter = document.getElementById('charCounter');
    if (counter) {
        const count = textarea.value.length;
        counter.textContent = `${count} character${count !== 1 ? 's' : ''}`;
    }
}

// Update Shift Range
function updateShiftValue(value) {
    document.getElementById('shift').value = value;
}

function updateShiftRange(value) {
    const shiftRange = document.getElementById('shiftRange');
    if (shiftRange) {
        shiftRange.value = value;
    }
}

// Copy to Clipboard
function copyToClipboard() {
    const output = document.getElementById('output');
    const text = output.textContent;
    
    if (!text || text === '⏳ Your results will be displayed here...') {
        showToast('⚠️ No content available to copy', 'warning');
        return;
    }
    
    navigator.clipboard.writeText(text).then(() => {
        const copyBtn = document.getElementById('copyBtn');
        copyBtn.textContent = '✓ Copied!';
        copyBtn.classList.add('copied');
        showToast('📋 Content copied to clipboard!', 'success');
        
        setTimeout(() => {
            copyBtn.textContent = '📋 Copy';
            copyBtn.classList.remove('copied');
        }, 2000);
    }).catch(err => {
        showToast('Failed to copy', 'error');
    });
}

// Theme Toggle
function toggleTheme() {
    const body = document.body;
    const toggle = document.querySelector('.theme-toggle');
    
    body.classList.toggle('light-mode');
    if (toggle) toggle.classList.toggle('light');
    
    const theme = body.classList.contains('light-mode') ? 'light' : 'dark';
    localStorage.setItem('theme', theme);
    
    showToast(`✨ ${theme.charAt(0).toUpperCase() + theme.slice(1)} theme enabled`, 'success');
}

// Toast Notification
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

// Update Progress Bar
function updateProgress(percent) {
    const progressBar = document.getElementById('progressBar');
    if (progressBar) {
        progressBar.style.width = `${percent}%`;
    }
}

// Input Validation
function validateInput() {
    const textInput = document.getElementById('text');
    const shiftInput = document.getElementById('shift');
    
    let valid = true;
    
    if (!textInput.value.trim()) {
        textInput.classList.add('error');
        showToast('⚠️ Message content required', 'error');
        valid = false;
    } else {
        textInput.classList.remove('error');
        textInput.classList.add('success');
    }
    
    const shift = parseInt(shiftInput.value);
    if (isNaN(shift) || shift < 0 || shift > 25) {
        shiftInput.classList.add('error');
        showToast('⚠️ Rotation value: 0-25 range required', 'error');
        valid = false;
    } else {
        shiftInput.classList.remove('error');
        shiftInput.classList.add('success');
    }
    
    return valid;
}

// Keyboard Shortcuts
document.addEventListener('DOMContentLoaded', function() {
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
        
        // Ctrl+E to encrypt
        if (e.ctrlKey && e.key === 'e') {
            e.preventDefault();
            encryptCaesar();
        }
        
        // Ctrl+D to decrypt
        if (e.ctrlKey && e.key === 'd') {
            e.preventDefault();
            decryptCaesar();
        }
        
        // Ctrl+L to clear
        if (e.ctrlKey && e.key === 'l') {
            e.preventDefault();
            clearFields();
        }
        
        // Ctrl+C when output is focused
        const output = document.getElementById('output');
        if (e.ctrlKey && e.key === 'c' && document.activeElement === output) {
            copyToClipboard();
        }
    });
    
    // Update character counter on load
    const textarea = document.getElementById('text');
    if (textarea) {
        updateCharCount(textarea);
    }
});
