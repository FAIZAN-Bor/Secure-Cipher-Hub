"""
AES (Advanced Encryption Standard) Module
Implements AES-128 encryption and decryption
"""

from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad
import binascii


class AESCipher:
    """AES-128 Encryption Implementation"""
    
    @staticmethod
    def encrypt(plaintext, key):
        """
        Encrypt plaintext using AES-128
        Returns: (ciphertext_hex, iv_hex)
        """
        if isinstance(key, str):
            if len(key) == 32:
                key_bytes = bytes.fromhex(key)
            else:
                key_bytes = key.encode('utf-8')
                if len(key_bytes) < 16:
                    key_bytes = key_bytes.ljust(16, b'\0')
                else:
                    key_bytes = key_bytes[:16]
        else:
            key_bytes = key
        
        if isinstance(plaintext, str):
            plaintext_bytes = plaintext.encode('utf-8')
        else:
            plaintext_bytes = plaintext
        
        cipher = AES.new(key_bytes, AES.MODE_CBC)
        padded_plaintext = pad(plaintext_bytes, AES.block_size)
        ciphertext = cipher.encrypt(padded_plaintext)
        
        return binascii.hexlify(ciphertext).decode('utf-8'), binascii.hexlify(cipher.iv).decode('utf-8')
    
    @staticmethod
    def decrypt(ciphertext_hex, key, iv_hex):
        """
        Decrypt ciphertext using AES-128
        Returns: plaintext
        """
        if isinstance(key, str):
            if len(key) == 32:
                key_bytes = bytes.fromhex(key)
            else:
                key_bytes = key.encode('utf-8')
                if len(key_bytes) < 16:
                    key_bytes = key_bytes.ljust(16, b'\0')
                else:
                    key_bytes = key_bytes[:16]
        else:
            key_bytes = key
        
        ciphertext = bytes.fromhex(ciphertext_hex)
        iv = bytes.fromhex(iv_hex)
        
        cipher = AES.new(key_bytes, AES.MODE_CBC, iv)
        padded_plaintext = cipher.decrypt(ciphertext)
        plaintext = unpad(padded_plaintext, AES.block_size)
        
        return plaintext.decode('utf-8')
    
    @staticmethod
    def generate_key():
        """Generate a random 128-bit (16 byte) key"""
        return binascii.hexlify(get_random_bytes(16)).decode('utf-8')
    
    @staticmethod
    def show_round_info(plaintext, key):
        """Show AES encryption process information"""
        info = "AES-128 Encryption Process:\n\n"
        info += "Key Size: 128 bits (16 bytes)\n"
        info += "Block Size: 128 bits (16 bytes)\n"
        info += "Number of Rounds: 10\n\n"
        
        if isinstance(key, str):
            if len(key) == 32:
                key_bytes = bytes.fromhex(key)
            else:
                key_bytes = key.encode('utf-8')
                if len(key_bytes) < 16:
                    key_bytes = key_bytes.ljust(16, b'\0')
                else:
                    key_bytes = key_bytes[:16]
        else:
            key_bytes = key
        
        info += f"Key (hex): {binascii.hexlify(key_bytes).decode('utf-8')}\n\n"
        
        if isinstance(plaintext, str):
            plaintext_bytes = plaintext.encode('utf-8')
        else:
            plaintext_bytes = plaintext
        
        padded = pad(plaintext_bytes, AES.block_size)
        info += f"Plaintext: {plaintext}\n"
        info += f"Plaintext (hex): {binascii.hexlify(plaintext_bytes).decode('utf-8')}\n"
        info += f"Padded Plaintext (hex): {binascii.hexlify(padded).decode('utf-8')}\n\n"
        
        info += "AES Round Operations:\n"
        info += "1. SubBytes - Substitution of bytes using S-box\n"
        info += "2. ShiftRows - Circular shift of rows\n"
        info += "3. MixColumns - Mixing of columns (not in final round)\n"
        info += "4. AddRoundKey - XOR with round key\n\n"
        
        if len(padded) >= 16:
            block = padded[:16]
            info += "First block arranged in 4x4 state matrix:\n"
            for i in range(4):
                row = []
                for j in range(4):
                    idx = j * 4 + i
                    row.append(f"{block[idx]:02x}")
                info += "  ".join(row) + "\n"
        
        return info
