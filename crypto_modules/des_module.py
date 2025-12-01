"""
DES (Data Encryption Standard) Module
Implements DES encryption and decryption with 16 Feistel rounds
"""

from Crypto.Cipher import DES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad
import binascii


class DESCipher:
    """DES Encryption Implementation"""
    
    IP = [58, 50, 42, 34, 26, 18, 10, 2,
          60, 52, 44, 36, 28, 20, 12, 4,
          62, 54, 46, 38, 30, 22, 14, 6,
          64, 56, 48, 40, 32, 24, 16, 8,
          57, 49, 41, 33, 25, 17, 9, 1,
          59, 51, 43, 35, 27, 19, 11, 3,
          61, 53, 45, 37, 29, 21, 13, 5,
          63, 55, 47, 39, 31, 23, 15, 7]
    
    FP = [40, 8, 48, 16, 56, 24, 64, 32,
          39, 7, 47, 15, 55, 23, 63, 31,
          38, 6, 46, 14, 54, 22, 62, 30,
          37, 5, 45, 13, 53, 21, 61, 29,
          36, 4, 44, 12, 52, 20, 60, 28,
          35, 3, 43, 11, 51, 19, 59, 27,
          34, 2, 42, 10, 50, 18, 58, 26,
          33, 1, 41, 9, 49, 17, 57, 25]
    
    @staticmethod
    def encrypt(plaintext, key):
        """
        Encrypt plaintext using DES
        Returns: (ciphertext_hex, iv_hex)
        """
        if isinstance(key, str):
            if len(key) == 16:
                key_bytes = bytes.fromhex(key)
            else:
                key_bytes = key.encode('utf-8')
                if len(key_bytes) < 8:
                    key_bytes = key_bytes.ljust(8, b'\0')
                else:
                    key_bytes = key_bytes[:8]
        else:
            key_bytes = key
        
        if isinstance(plaintext, str):
            plaintext_bytes = plaintext.encode('utf-8')
        else:
            plaintext_bytes = plaintext
        
        cipher = DES.new(key_bytes, DES.MODE_CBC)
        padded_plaintext = pad(plaintext_bytes, DES.block_size)
        ciphertext = cipher.encrypt(padded_plaintext)
        
        return binascii.hexlify(ciphertext).decode('utf-8'), binascii.hexlify(cipher.iv).decode('utf-8')
    
    @staticmethod
    def decrypt(ciphertext_hex, key, iv_hex):
        """
        Decrypt ciphertext using DES
        Returns: plaintext
        """
        if isinstance(key, str):
            if len(key) == 16:
                key_bytes = bytes.fromhex(key)
            else:
                key_bytes = key.encode('utf-8')
                if len(key_bytes) < 8:
                    key_bytes = key_bytes.ljust(8, b'\0')
                else:
                    key_bytes = key_bytes[:8]
        else:
            key_bytes = key
        
        ciphertext = bytes.fromhex(ciphertext_hex)
        iv = bytes.fromhex(iv_hex)
        
        cipher = DES.new(key_bytes, DES.MODE_CBC, iv)
        padded_plaintext = cipher.decrypt(ciphertext)
        plaintext = unpad(padded_plaintext, DES.block_size)
        
        return plaintext.decode('utf-8')
    
    @staticmethod
    def generate_key():
        """Generate a random 64-bit (8 byte) key"""
        return binascii.hexlify(get_random_bytes(8)).decode('utf-8')
    
    @staticmethod
    def show_permutation_info(plaintext, key):
        """Show DES encryption process with permutation details"""
        info = "DES Encryption Process:\n\n"
        info += "Key Size: 64 bits (8 bytes, 56 effective bits)\n"
        info += "Block Size: 64 bits (8 bytes)\n"
        info += "Number of Rounds: 16 Feistel rounds\n\n"
        
        if isinstance(key, str):
            if len(key) == 16:
                key_bytes = bytes.fromhex(key)
            else:
                key_bytes = key.encode('utf-8')
                if len(key_bytes) < 8:
                    key_bytes = key_bytes.ljust(8, b'\0')
                else:
                    key_bytes = key_bytes[:8]
        else:
            key_bytes = key
        
        info += f"Key (hex): {binascii.hexlify(key_bytes).decode('utf-8')}\n"
        info += f"Key (binary): {bin(int.from_bytes(key_bytes, 'big'))[2:].zfill(64)}\n\n"
        
        if isinstance(plaintext, str):
            plaintext_bytes = plaintext.encode('utf-8')
        else:
            plaintext_bytes = plaintext
        
        padded = pad(plaintext_bytes, DES.block_size)
        info += f"Plaintext: {plaintext}\n"
        info += f"Plaintext (hex): {binascii.hexlify(plaintext_bytes).decode('utf-8')}\n"
        info += f"Padded Plaintext (hex): {binascii.hexlify(padded).decode('utf-8')}\n\n"
        
        if len(padded) >= 8:
            block = padded[:8]
            block_int = int.from_bytes(block, 'big')
            block_bin = bin(block_int)[2:].zfill(64)
            
            info += "First Block (64 bits):\n"
            info += f"Hex: {binascii.hexlify(block).decode('utf-8')}\n"
            info += f"Binary: {block_bin}\n\n"
            
            info += "Initial Permutation (IP):\n"
            info += "The 64-bit block is permuted according to IP table.\n"
            ip_result = DESCipher.apply_permutation(block_bin, DESCipher.IP)
            info += f"After IP: {ip_result[:32]} {ip_result[32:]}\n"
            info += f"Left (L0):  {ip_result[:32]}\n"
            info += f"Right (R0): {ip_result[32:]}\n\n"
            
            info += "16 Feistel Rounds:\n"
            info += "Each round performs:\n"
            info += "  1. Expansion: R(i-1) expanded from 32 to 48 bits\n"
            info += "  2. Key mixing: XOR with 48-bit round key\n"
            info += "  3. S-boxes: 48 bits → 32 bits substitution\n"
            info += "  4. P-box: Permutation of 32 bits\n"
            info += "  5. L(i) = R(i-1), R(i) = L(i-1) ⊕ f(R(i-1), K(i))\n\n"
            
            info += "Final Permutation (FP):\n"
            info += "After 16 rounds, the Final Permutation (FP) is applied.\n"
            info += "FP is the inverse of IP.\n"
        
        return info
    
    @staticmethod
    def apply_permutation(bits, table):
        """Apply a permutation table to a bit string"""
        return ''.join(bits[i-1] for i in table)
