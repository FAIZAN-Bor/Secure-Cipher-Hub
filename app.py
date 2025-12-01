"""
Cryptography Web Application - Flask Backend
Main application file with all API routes
"""

from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from crypto_modules.classical_ciphers import (
    CaesarCipher, VigenereCipher, MonoalphabeticCipher,
    PlayfairCipher, HillCipher
)
from crypto_modules.aes_module import AESCipher
from crypto_modules.des_module import DESCipher
from crypto_modules.diffie_hellman import DiffieHellman

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# Configure app
app.config['SECRET_KEY'] = 'your-secret-key-here-change-in-production'
app.config['JSON_SORT_KEYS'] = False


# =============================================================================
# ROUTES - WEB PAGES
# =============================================================================

@app.route('/')
def index():
    """Home page - Dashboard"""
    return render_template('index.html')


@app.route('/caesar')
def caesar():
    """Caesar Cipher page"""
    return render_template('caesar.html')


@app.route('/vigenere')
def vigenere():
    """Vigenère Cipher page"""
    return render_template('vigenere.html')


@app.route('/monoalphabetic')
def monoalphabetic():
    """Monoalphabetic Cipher page"""
    return render_template('monoalphabetic.html')


@app.route('/playfair')
def playfair():
    """Playfair Cipher page"""
    return render_template('playfair.html')


@app.route('/hill')
def hill():
    """Hill Cipher page"""
    return render_template('hill.html')


@app.route('/aes')
def aes():
    """AES Encryption page"""
    return render_template('aes.html')


@app.route('/des')
def des():
    """DES Encryption page"""
    return render_template('des.html')


@app.route('/diffie-hellman')
def diffie_hellman():
    """Diffie-Hellman Key Exchange page"""
    return render_template('diffie_hellman.html')


# =============================================================================
# API ROUTES - CAESAR CIPHER
# =============================================================================

@app.route('/api/caesar/encrypt', methods=['POST'])
def caesar_encrypt():
    """Encrypt using Caesar cipher"""
    try:
        data = request.get_json()
        plaintext = data.get('plaintext', '')
        shift = int(data.get('shift', 0))
        
        if not plaintext:
            return jsonify({'error': 'Plaintext is required'}), 400
        
        ciphertext = CaesarCipher.encrypt(plaintext, shift)
        calculation = CaesarCipher.show_calculation(plaintext, shift, is_encrypt=True)
        
        return jsonify({
            'success': True,
            'ciphertext': ciphertext,
            'calculation': calculation
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/caesar/decrypt', methods=['POST'])
def caesar_decrypt():
    """Decrypt using Caesar cipher"""
    try:
        data = request.get_json()
        ciphertext = data.get('ciphertext', '')
        shift = int(data.get('shift', 0))
        
        if not ciphertext:
            return jsonify({'error': 'Ciphertext is required'}), 400
        
        plaintext = CaesarCipher.decrypt(ciphertext, shift)
        calculation = CaesarCipher.show_calculation(ciphertext, shift, is_encrypt=False)
        
        return jsonify({
            'success': True,
            'plaintext': plaintext,
            'calculation': calculation
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500


# =============================================================================
# API ROUTES - VIGENÈRE CIPHER
# =============================================================================

@app.route('/api/vigenere/encrypt', methods=['POST'])
def vigenere_encrypt():
    """Encrypt using Vigenère cipher"""
    try:
        data = request.get_json()
        plaintext = data.get('plaintext', '')
        keyword = data.get('keyword', '')
        
        if not plaintext or not keyword:
            return jsonify({'error': 'Plaintext and keyword are required'}), 400
        
        ciphertext = VigenereCipher.encrypt(plaintext, keyword)
        calculation = VigenereCipher.show_calculation(plaintext, keyword, is_encrypt=True)
        
        return jsonify({
            'success': True,
            'ciphertext': ciphertext,
            'calculation': calculation
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/vigenere/decrypt', methods=['POST'])
def vigenere_decrypt():
    """Decrypt using Vigenère cipher"""
    try:
        data = request.get_json()
        ciphertext = data.get('ciphertext', '')
        keyword = data.get('keyword', '')
        
        if not ciphertext or not keyword:
            return jsonify({'error': 'Ciphertext and keyword are required'}), 400
        
        plaintext = VigenereCipher.decrypt(ciphertext, keyword)
        calculation = VigenereCipher.show_calculation(ciphertext, keyword, is_encrypt=False)
        
        return jsonify({
            'success': True,
            'plaintext': plaintext,
            'calculation': calculation
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500


# =============================================================================
# API ROUTES - MONOALPHABETIC CIPHER
# =============================================================================

@app.route('/api/monoalphabetic/encrypt', methods=['POST'])
def monoalphabetic_encrypt():
    """Encrypt using Monoalphabetic cipher"""
    try:
        data = request.get_json()
        plaintext = data.get('plaintext', '')
        key = data.get('key', '')
        
        if not plaintext or not key:
            return jsonify({'error': 'Plaintext and key are required'}), 400
        
        valid, msg = MonoalphabeticCipher.validate_key(key)
        if not valid:
            return jsonify({'error': msg}), 400
        
        ciphertext = MonoalphabeticCipher.encrypt(plaintext, key)
        calculation = MonoalphabeticCipher.show_calculation(plaintext, key, is_encrypt=True)
        
        return jsonify({
            'success': True,
            'ciphertext': ciphertext,
            'calculation': calculation
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/monoalphabetic/decrypt', methods=['POST'])
def monoalphabetic_decrypt():
    """Decrypt using Monoalphabetic cipher"""
    try:
        data = request.get_json()
        ciphertext = data.get('ciphertext', '')
        key = data.get('key', '')
        
        if not ciphertext or not key:
            return jsonify({'error': 'Ciphertext and key are required'}), 400
        
        valid, msg = MonoalphabeticCipher.validate_key(key)
        if not valid:
            return jsonify({'error': msg}), 400
        
        plaintext = MonoalphabeticCipher.decrypt(ciphertext, key)
        calculation = MonoalphabeticCipher.show_calculation(ciphertext, key, is_encrypt=False)
        
        return jsonify({
            'success': True,
            'plaintext': plaintext,
            'calculation': calculation
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/monoalphabetic/generate-key', methods=['GET'])
def monoalphabetic_generate_key():
    """Generate random monoalphabetic key"""
    try:
        key = MonoalphabeticCipher.generate_random_key()
        return jsonify({
            'success': True,
            'key': key
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500


# =============================================================================
# API ROUTES - PLAYFAIR CIPHER
# =============================================================================

@app.route('/api/playfair/encrypt', methods=['POST'])
def playfair_encrypt():
    """Encrypt using Playfair cipher"""
    try:
        data = request.get_json()
        plaintext = data.get('plaintext', '')
        key = data.get('key', '')
        
        if not plaintext or not key:
            return jsonify({'error': 'Plaintext and key are required'}), 400
        
        ciphertext = PlayfairCipher.encrypt(plaintext, key)
        matrix = PlayfairCipher.show_matrix(key)
        
        return jsonify({
            'success': True,
            'ciphertext': ciphertext,
            'matrix': matrix
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/playfair/decrypt', methods=['POST'])
def playfair_decrypt():
    """Decrypt using Playfair cipher"""
    try:
        data = request.get_json()
        ciphertext = data.get('ciphertext', '')
        key = data.get('key', '')
        
        if not ciphertext or not key:
            return jsonify({'error': 'Ciphertext and key are required'}), 400
        
        plaintext = PlayfairCipher.decrypt(ciphertext, key)
        matrix = PlayfairCipher.show_matrix(key)
        
        return jsonify({
            'success': True,
            'plaintext': plaintext,
            'matrix': matrix
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500


# =============================================================================
# API ROUTES - HILL CIPHER
# =============================================================================

@app.route('/api/hill/encrypt', methods=['POST'])
def hill_encrypt():
    """Encrypt using Hill cipher"""
    try:
        data = request.get_json()
        plaintext = data.get('plaintext', '')
        matrix = data.get('matrix', [[3, 3], [2, 5]])
        
        if not plaintext:
            return jsonify({'error': 'Plaintext is required'}), 400
        
        ciphertext = HillCipher.encrypt(plaintext, matrix)
        calculation = HillCipher.show_calculation(plaintext, matrix, is_encrypt=True)
        
        return jsonify({
            'success': True,
            'ciphertext': ciphertext,
            'calculation': calculation
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/hill/decrypt', methods=['POST'])
def hill_decrypt():
    """Decrypt using Hill cipher"""
    try:
        data = request.get_json()
        ciphertext = data.get('ciphertext', '')
        matrix = data.get('matrix', [[3, 3], [2, 5]])
        
        if not ciphertext:
            return jsonify({'error': 'Ciphertext is required'}), 400
        
        plaintext = HillCipher.decrypt(ciphertext, matrix)
        calculation = HillCipher.show_calculation(ciphertext, matrix, is_encrypt=False)
        
        return jsonify({
            'success': True,
            'plaintext': plaintext,
            'calculation': calculation
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500


# =============================================================================
# API ROUTES - AES
# =============================================================================

@app.route('/api/aes/encrypt', methods=['POST'])
def aes_encrypt():
    """Encrypt using AES"""
    try:
        data = request.get_json()
        plaintext = data.get('plaintext', '')
        key = data.get('key', '')
        
        if not plaintext or not key:
            return jsonify({'error': 'Plaintext and key are required'}), 400
        
        ciphertext, iv = AESCipher.encrypt(plaintext, key)
        round_info = AESCipher.show_round_info(plaintext, key)
        
        return jsonify({
            'success': True,
            'ciphertext': ciphertext,
            'iv': iv,
            'round_info': round_info
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/aes/decrypt', methods=['POST'])
def aes_decrypt():
    """Decrypt using AES"""
    try:
        data = request.get_json()
        ciphertext = data.get('ciphertext', '')
        key = data.get('key', '')
        iv = data.get('iv', '')
        
        if not ciphertext or not key or not iv:
            return jsonify({'error': 'Ciphertext, key, and IV are required'}), 400
        
        plaintext = AESCipher.decrypt(ciphertext, key, iv)
        
        return jsonify({
            'success': True,
            'plaintext': plaintext
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/aes/generate-key', methods=['GET'])
def aes_generate_key():
    """Generate random AES key"""
    try:
        key = AESCipher.generate_key()
        return jsonify({
            'success': True,
            'key': key
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500


# =============================================================================
# API ROUTES - DES
# =============================================================================

@app.route('/api/des/encrypt', methods=['POST'])
def des_encrypt():
    """Encrypt using DES"""
    try:
        data = request.get_json()
        plaintext = data.get('plaintext', '')
        key = data.get('key', '')
        
        if not plaintext or not key:
            return jsonify({'error': 'Plaintext and key are required'}), 400
        
        ciphertext, iv = DESCipher.encrypt(plaintext, key)
        perm_info = DESCipher.show_permutation_info(plaintext, key)
        
        return jsonify({
            'success': True,
            'ciphertext': ciphertext,
            'iv': iv,
            'permutation_info': perm_info
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/des/decrypt', methods=['POST'])
def des_decrypt():
    """Decrypt using DES"""
    try:
        data = request.get_json()
        ciphertext = data.get('ciphertext', '')
        key = data.get('key', '')
        iv = data.get('iv', '')
        
        if not ciphertext or not key or not iv:
            return jsonify({'error': 'Ciphertext, key, and IV are required'}), 400
        
        plaintext = DESCipher.decrypt(ciphertext, key, iv)
        
        return jsonify({
            'success': True,
            'plaintext': plaintext
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/des/generate-key', methods=['GET'])
def des_generate_key():
    """Generate random DES key"""
    try:
        key = DESCipher.generate_key()
        return jsonify({
            'success': True,
            'key': key
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500


# =============================================================================
# API ROUTES - DIFFIE-HELLMAN
# =============================================================================

@app.route('/api/diffie-hellman/find-roots', methods=['POST'])
def dh_find_roots():
    """Find primitive roots for a prime"""
    try:
        data = request.get_json()
        p = int(data.get('prime', 23))
        
        if not DiffieHellman.is_prime(p):
            return jsonify({'error': f'{p} is not a prime number'}), 400
        
        roots = DiffieHellman.find_primitive_roots(p)
        
        return jsonify({
            'success': True,
            'roots': roots
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/diffie-hellman/generate-private-key', methods=['POST'])
def dh_generate_private_key():
    """Generate random private key"""
    try:
        data = request.get_json()
        p = int(data.get('prime', 23))
        
        private_key = DiffieHellman.generate_private_key(p)
        
        return jsonify({
            'success': True,
            'private_key': private_key
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/diffie-hellman/compute-public-key', methods=['POST'])
def dh_compute_public_key():
    """Compute public key"""
    try:
        data = request.get_json()
        g = int(data.get('g', 5))
        private_key = int(data.get('private_key', 0))
        p = int(data.get('prime', 23))
        
        public_key = DiffieHellman.compute_public_key(g, private_key, p)
        
        return jsonify({
            'success': True,
            'public_key': public_key
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/diffie-hellman/compute-shared-secret', methods=['POST'])
def dh_compute_shared_secret():
    """Compute shared secret"""
    try:
        data = request.get_json()
        public_key = int(data.get('public_key', 0))
        private_key = int(data.get('private_key', 0))
        p = int(data.get('prime', 23))
        
        shared_secret = DiffieHellman.compute_shared_secret(public_key, private_key, p)
        
        return jsonify({
            'success': True,
            'shared_secret': shared_secret
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/diffie-hellman/full-calculation', methods=['POST'])
def dh_full_calculation():
    """Show full Diffie-Hellman calculation"""
    try:
        data = request.get_json()
        p = int(data.get('prime', 23))
        g = int(data.get('g', 5))
        a = int(data.get('alice_private', 0))
        b = int(data.get('bob_private', 0))
        
        if not DiffieHellman.is_prime(p):
            return jsonify({'error': f'{p} is not a prime number'}), 400
        
        steps, A, B, K = DiffieHellman.show_calculation_steps(p, g, a, b)
        
        return jsonify({
            'success': True,
            'calculation': steps,
            'alice_public': A,
            'bob_public': B,
            'shared_secret': K
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500


# =============================================================================
# ERROR HANDLERS
# =============================================================================

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({'error': 'Resource not found'}), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return jsonify({'error': 'Internal server error'}), 500


# =============================================================================
# MAIN
# =============================================================================

if __name__ == '__main__':
    print("=" * 70)
    print("🔐 CRYPTOGRAPHY WEB APPLICATION")
    print("=" * 70)
    print("Starting Flask server...")
    print("Server running at: http://127.0.0.1:5000")
    print("Press CTRL+C to quit")
    print("=" * 70)
    
    app.run(debug=True, host='0.0.0.0', port=5000)
