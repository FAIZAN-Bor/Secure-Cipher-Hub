// AES Encryption JavaScript

async function generateKey() {
    try {
        const response = await fetch('/api/aes/generate-key');
        const data = await response.json();
        
        if (data.success) {
            document.getElementById('key').value = data.key;
            showOutput(`Random key generated:\n${data.key}`, 'success');
        }
    } catch (error) {
        showOutput(`Error: ${error.message}`, 'error');
    }
}

async function encryptAES() {
    const text = document.getElementById('text').value;
    const key = document.getElementById('key').value;
    
    if (!text) {
        showOutput('Please enter plaintext', 'error');
        return;
    }
    
    if (!key) {
        showOutput('Please enter or generate a key', 'error');
        return;
    }

    showSpinner(true);

    try {
        const response = await fetch('/api/aes/encrypt', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                plaintext: text,
                key: key
            })
        });

        const data = await response.json();
        
        if (data.success) {
            document.getElementById('iv').value = data.iv;
            showOutput(`Encryption Successful!\n\nKey (hex):\n${key}\n\nIV (hex):\n${data.iv}\n\nPlaintext:\n${text}\n\nCiphertext (hex):\n${data.ciphertext}`, 'success');
        } else {
            showOutput(`Error: ${data.error}`, 'error');
        }
    } catch (error) {
        showOutput(`Error: ${error.message}`, 'error');
    } finally {
        showSpinner(false);
    }
}

async function decryptAES() {
    const text = document.getElementById('text').value;
    const key = document.getElementById('key').value;
    const iv = document.getElementById('iv').value;
    
    if (!text) {
        showOutput('Please enter ciphertext (in hex format)', 'error');
        return;
    }
    
    if (!key) {
        showOutput('Please enter the key', 'error');
        return;
    }
    
    if (!iv) {
        showOutput('Please enter the IV', 'error');
        return;
    }

    showSpinner(true);

    try {
        const response = await fetch('/api/aes/decrypt', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                ciphertext: text,
                key: key,
                iv: iv
            })
        });

        const data = await response.json();
        
        if (data.success) {
            showOutput(`Decryption Successful!\n\nKey (hex):\n${key}\n\nIV (hex):\n${iv}\n\nCiphertext (hex):\n${text}\n\nDecrypted Plaintext:\n${data.plaintext}`, 'success');
        } else {
            showOutput(`Error: ${data.error}`, 'error');
        }
    } catch (error) {
        showOutput(`Error: ${error.message}`, 'error');
    } finally {
        showSpinner(false);
    }
}

async function showRoundInfo() {
    const text = document.getElementById('text').value;
    const key = document.getElementById('key').value;
    
    if (!text) {
        showOutput('Please enter plaintext', 'error');
        return;
    }
    
    if (!key) {
        showOutput('Please enter or generate a key', 'error');
        return;
    }

    showSpinner(true);

    try {
        const response = await fetch('/api/aes/encrypt', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                plaintext: text,
                key: key
            })
        });

        const data = await response.json();
        
        if (data.success) {
            showOutput(data.round_info, 'info');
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
    document.getElementById('key').value = '';
    document.getElementById('text').value = '';
    const textDecrypt = document.getElementById('text-decrypt');
    if (textDecrypt) textDecrypt.value = '';
    document.getElementById('iv').value = '';
    document.getElementById('output').textContent = '';
    updateProgress(0);
    showToast('♻️ Form reset successfully', 'success');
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

// Tab Switching
function switchTab(tabId) {
    const tabs = document.querySelectorAll('.tab');
    const contents = document.querySelectorAll('.tab-content');
    
    tabs.forEach(tab => tab.classList.remove('active'));
    contents.forEach(content => content.classList.remove('active'));
    
    const activeTab = Array.from(tabs).find(tab => 
        tab.textContent.toLowerCase().includes(tabId.includes('encrypt') ? 'encrypt' : 'decrypt')
    );
    
    if (activeTab) activeTab.classList.add('active');
    
    const activeContent = document.getElementById(tabId);
    if (activeContent) activeContent.classList.add('active');
}

// Hex Input Validation
function validateHexInput(input) {
    const value = input.value;
    const hexPattern = /^[0-9A-Fa-f]*$/;
    
    if (!hexPattern.test(value)) {
        input.value = value.replace(/[^0-9A-Fa-f]/g, '');
        showToast('⚠️ Hexadecimal format required (0-9, A-F)', 'warning');
    }
    
    if (input.id === 'key') {
        const counter = document.getElementById('keyCounter');
        if (counter) {
            const length = input.value.length;
            counter.textContent = `${length}/32 characters`;
            counter.style.color = length === 32 ? '#43e97b' : '#a0a0ff';
        }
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

// Copy to Clipboard
function copyToClipboard() {
    const output = document.getElementById('output');
    const text = output.textContent;
    
    if (!text || text === '⏳ Your results will be displayed here...') {
        showToast('⚠️ No output data to copy', 'warning');
        return;
    }
    
    navigator.clipboard.writeText(text).then(() => {
        const copyBtn = document.getElementById('copyBtn');
        copyBtn.textContent = '✓ Copied!';
        copyBtn.classList.add('copied');
        showToast('📋 Results copied successfully!', 'success');
        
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

// Progress Bar
function updateProgress(percent) {
    const progressBar = document.getElementById('progressBar');
    if (progressBar) {
        progressBar.style.width = `${percent}%`;
    }
}

// Initialize
document.addEventListener('DOMContentLoaded', function() {
    const savedTheme = localStorage.getItem('theme');
    if (savedTheme === 'light') {
        document.body.classList.add('light-mode');
        const toggle = document.querySelector('.theme-toggle');
        if (toggle) toggle.classList.add('light');
    }
    
    document.addEventListener('keydown', function(e) {
        if (e.ctrlKey && e.key === 'k') {
            e.preventDefault();
            toggleTheme();
        }
        if (e.ctrlKey && e.key === 'e') {
            e.preventDefault();
            encryptAES();
        }
        if (e.ctrlKey && e.key === 'd') {
            e.preventDefault();
            decryptAES();
        }
        if (e.ctrlKey && e.key === 'g') {
            e.preventDefault();
            generateKey();
        }
        if (e.ctrlKey && e.key === 'l') {
            e.preventDefault();
            clearFields();
        }
    });
    
    showToast('🔰 AES-128 Module Initialized!', 'success');
});
