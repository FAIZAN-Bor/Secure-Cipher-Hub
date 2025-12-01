# 🛡️ SecureCipher Hub

A professional web-based cryptographic operations platform built with Flask (Python) and contemporary web technologies. This application implements various historical and modern encryption algorithms with interactive interfaces and detailed step-by-step calculations.

## 📚 Cryptographic Capabilities

### Historical Cipher Techniques
- **Caesar Shift** - Alphabetic rotation encryption method
- **Vigenère Square** - Polyalphabetic substitution system
- **Monoalphabetic** - Single-alphabet substitution technique
- **Playfair Matrix** - Digraph-based encryption algorithm
- **Hill Mathematical** - Matrix multiplication cipher (2×2)

### Contemporary Encryption Standards
- **AES-128 Cryptography** - Industry-standard 128-bit block cipher (CBC Mode)
- **DES Algorithm** - Classic block cipher with 16-round Feistel network

### Secure Key Exchange
- **Diffie-Hellman Protocol** - Asymmetric key agreement method

## 🚀 Getting Started

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)

### Installation

1. **Clone or download this repository**
   ```bash
   cd CryptoWebApp
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv
   
   # On Windows:
   venv\Scripts\activate
   
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   python app.py
   ```

5. **Open your browser**
   Navigate to: `http://127.0.0.1:5000`

## 📁 Project Structure

```
CryptoWebApp/
│
├── app.py                          # Main Flask application
│
├── crypto_modules/                 # Cryptography implementations
│   ├── __init__.py
│   ├── classical_ciphers.py       # Classical cipher algorithms
│   ├── aes_module.py              # AES encryption
│   ├── des_module.py              # DES encryption
│   └── diffie_hellman.py          # Diffie-Hellman key exchange
│
├── templates/                      # HTML templates
│   ├── index.html                 # Main dashboard
│   ├── caesar.html                # Caesar cipher page
│   ├── vigenere.html              # Vigenère cipher page
│   ├── monoalphabetic.html        # Monoalphabetic cipher page
│   ├── playfair.html              # Playfair cipher page
│   ├── hill.html                  # Hill cipher page
│   ├── aes.html                   # AES encryption page
│   ├── des.html                   # DES encryption page
│   └── diffie_hellman.html        # Diffie-Hellman page
│
├── static/                         # Static assets
│   ├── css/
│   │   └── style.css              # Main stylesheet
│   └── js/
│       ├── main.js                # Dashboard JavaScript
│       ├── caesar.js              # Caesar cipher JavaScript
│       └── aes.js                 # AES encryption JavaScript
│
├── requirements.txt               # Python dependencies
└── README.md                      # This file
```

## 🎨 Features

### Interactive Interface
- Modern, responsive design
- Real-time encryption/decryption
- Step-by-step calculation display
- Error handling and validation

### Educational Tools
- Shows detailed calculation steps
- Displays encryption process information
- Visual representation of algorithms
- Examples and explanations

### Security Features
- Secure random key generation
- Proper padding (PKCS7)
- CBC mode for block ciphers
- Initialization vectors (IV)

## 🔧 Technology Stack

### Backend
- **Flask** - Python web framework
- **pycryptodome** - Cryptography library
- **Flask-CORS** - Cross-Origin Resource Sharing support

### Frontend
- **HTML5** - Structure
- **CSS3** - Styling with gradients and animations
- **JavaScript (ES6+)** - Interactive functionality
- **Fetch API** - Asynchronous requests

## 📖 Usage Examples

### Caesar Cipher
1. Navigate to Caesar Cipher from the dashboard
2. Enter your plaintext
3. Set the shift value (0-25)
4. Click "Encrypt" to encrypt or "Decrypt" to decrypt
5. View step-by-step calculations

### AES Encryption
1. Navigate to AES Encryption
2. Generate or enter a 16-byte key (32 hex characters)
3. Enter your plaintext
4. Click "Encrypt" - IV will be generated automatically
5. For decryption, paste the ciphertext and IV
6. Click "Decrypt" to retrieve the original message

### Diffie-Hellman
1. Navigate to Diffie-Hellman Key Exchange
2. Select or enter a prime number (p)
3. Find primitive roots or enter a primitive root (g)
4. Generate private keys for Alice and Bob
5. Compute public keys
6. Compute the shared secret
7. View detailed calculations

## 🛡️ Security Considerations

**⚠️ Important Notes:**
- This is an educational project for learning cryptography concepts
- **NOT recommended for production use** without proper security audits
- Classical ciphers are **NOT secure** for modern applications
- DES is considered **deprecated** (use AES instead)
- Use well-tested cryptography libraries for real applications
- Always use secure random number generators
- Store keys securely

## 🎓 Educational Purpose

This project is designed for:
- Learning cryptographic algorithms
- Understanding encryption/decryption processes
- Studying classical vs modern cryptography
- Information Security courses and projects
- Demonstrating cryptographic concepts

## 🐛 Known Limitations

1. Classical ciphers are vulnerable to frequency analysis
2. DES has a small key space (56 bits effective)
3. No authentication or integrity checks implemented
4. Single-threaded server (not suitable for production)
5. No user authentication or session management

## 🔮 Future Enhancements

- [ ] Add RSA encryption
- [ ] Implement SHA hashing algorithms
- [ ] Add frequency analysis tools
- [ ] Include brute force demonstrations
- [ ] Add key management system
- [ ] Implement more modern ciphers
- [ ] Add file encryption/decryption
- [ ] Include cryptanalysis tools

## 📝 License

This project is created for educational purposes as part of an Information Security course.

## 👥 Contributors

Information Security Project 2025

## 📞 Support

For issues or questions:
1. Check the documentation
2. Review the code comments
3. Test with simple examples first
4. Verify input formats

## 🙏 Acknowledgments

- Based on standard cryptographic algorithms
- Inspired by classical cryptography education
- Uses pycryptodome library for secure implementations
- Modern web technologies for interactive learning

---

**🛡️ SecureCipher Hub - Developed for Information Security Education & Research**
