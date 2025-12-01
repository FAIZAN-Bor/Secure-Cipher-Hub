"""
Classical Ciphers Module
Implements Caesar, Vigenère, Monoalphabetic, Playfair, and Hill ciphers
"""

import random


class CaesarCipher:
    """Caesar Cipher Implementation"""
    
    @staticmethod
    def encrypt(plaintext, shift):
        """Encrypt plaintext using Caesar cipher"""
        result = ""
        shift = int(shift) % 26
        
        for char in plaintext:
            if char.isalpha():
                base = ord('A') if char.isupper() else ord('a')
                shifted = (ord(char) - base + shift) % 26
                result += chr(base + shifted)
            else:
                result += char
        
        return result
    
    @staticmethod
    def decrypt(ciphertext, shift):
        """Decrypt ciphertext using Caesar cipher"""
        shift = int(shift) % 26
        return CaesarCipher.encrypt(ciphertext, -shift)
    
    @staticmethod
    def show_calculation(plaintext, shift, is_encrypt=True):
        """Show calculation for all characters"""
        shift = int(shift) % 26
        operation = "Encryption" if is_encrypt else "Decryption"
        actual_shift = shift if is_encrypt else -shift
        calculation = f"{operation} Calculation (All Characters):\n\n"
        
        for i, char in enumerate(plaintext):
            if char.isalpha():
                base = ord('A') if char.isupper() else ord('a')
                char_pos = ord(char) - base
                new_pos = (char_pos + actual_shift) % 26
                new_char = chr(base + new_pos)
                
                if is_encrypt:
                    calculation += f"{i+1}. '{char}' (pos {char_pos}) + {shift} = "
                    calculation += f"({char_pos} + {shift}) mod 26 = {new_pos} → '{new_char}'\n"
                else:
                    calculation += f"{i+1}. '{char}' (pos {char_pos}) - {shift} = "
                    calculation += f"({char_pos} - {shift}) mod 26 = {new_pos} → '{new_char}'\n"
            else:
                calculation += f"{i+1}. '{char}' → '{char}' (non-alphabetic, unchanged)\n"
        
        return calculation


class VigenereCipher:
    """Vigenère Cipher Implementation"""
    
    @staticmethod
    def encrypt(plaintext, keyword):
        """Encrypt plaintext using Vigenère cipher"""
        result = ""
        keyword = keyword.upper()
        keyword_index = 0
        
        for char in plaintext:
            if char.isalpha():
                base = ord('A') if char.isupper() else ord('a')
                shift = ord(keyword[keyword_index % len(keyword)]) - ord('A')
                shifted = (ord(char) - base + shift) % 26
                result += chr(base + shifted)
                keyword_index += 1
            else:
                result += char
        
        return result
    
    @staticmethod
    def decrypt(ciphertext, keyword):
        """Decrypt ciphertext using Vigenère cipher"""
        result = ""
        keyword = keyword.upper()
        keyword_index = 0
        
        for char in ciphertext:
            if char.isalpha():
                base = ord('A') if char.isupper() else ord('a')
                shift = ord(keyword[keyword_index % len(keyword)]) - ord('A')
                shifted = (ord(char) - base - shift) % 26
                result += chr(base + shifted)
                keyword_index += 1
            else:
                result += char
        
        return result
    
    @staticmethod
    def show_calculation(plaintext, keyword, is_encrypt=True):
        """Show calculation for all characters"""
        keyword = keyword.upper()
        operation = "Encryption" if is_encrypt else "Decryption"
        calculation = f"{operation} Calculation (All Characters):\n\n"
        calculation += f"Keyword: {keyword} (repeating)\n\n"
        
        keyword_index = 0
        for i, char in enumerate(plaintext):
            if char.isalpha():
                base = ord('A') if char.isupper() else ord('a')
                char_pos = ord(char) - base
                key_char = keyword[keyword_index % len(keyword)]
                shift = ord(key_char) - ord('A')
                
                if is_encrypt:
                    new_pos = (char_pos + shift) % 26
                    new_char = chr(base + new_pos)
                    calculation += f"{i+1}. '{char}' (pos {char_pos}) + '{key_char}' (shift {shift}) = "
                    calculation += f"({char_pos} + {shift}) mod 26 = {new_pos} → '{new_char}'\n"
                else:
                    new_pos = (char_pos - shift) % 26
                    new_char = chr(base + new_pos)
                    calculation += f"{i+1}. '{char}' (pos {char_pos}) - '{key_char}' (shift {shift}) = "
                    calculation += f"({char_pos} - {shift}) mod 26 = {new_pos} → '{new_char}'\n"
                
                keyword_index += 1
            else:
                calculation += f"{i+1}. '{char}' → '{char}' (non-alphabetic, unchanged)\n"
        
        return calculation


class MonoalphabeticCipher:
    """Monoalphabetic Substitution Cipher Implementation"""
    
    @staticmethod
    def validate_key(key):
        """Validate that key contains all 26 unique letters"""
        key = key.upper().replace(' ', '')
        if len(key) != 26:
            return False, "Key must be exactly 26 characters"
        if len(set(key)) != 26:
            return False, "Key must contain 26 unique letters"
        if not key.isalpha():
            return False, "Key must contain only letters"
        return True, "Valid"
    
    @staticmethod
    def encrypt(plaintext, key):
        """Encrypt plaintext using monoalphabetic substitution"""
        key = key.upper().replace(' ', '')
        alphabet = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
        result = ""
        
        for char in plaintext:
            if char.isalpha():
                is_upper = char.isupper()
                char_upper = char.upper()
                pos = alphabet.index(char_upper)
                new_char = key[pos]
                result += new_char if is_upper else new_char.lower()
            else:
                result += char
        
        return result
    
    @staticmethod
    def decrypt(ciphertext, key):
        """Decrypt ciphertext using monoalphabetic substitution"""
        key = key.upper().replace(' ', '')
        alphabet = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
        result = ""
        
        for char in ciphertext:
            if char.isalpha():
                is_upper = char.isupper()
                char_upper = char.upper()
                pos = key.index(char_upper)
                new_char = alphabet[pos]
                result += new_char if is_upper else new_char.lower()
            else:
                result += char
        
        return result
    
    @staticmethod
    def show_calculation(text, key, is_encrypt=True):
        """Show example calculation for first few characters"""
        key = key.upper().replace(' ', '')
        alphabet = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
        
        operation = "Encryption" if is_encrypt else "Decryption"
        calculation = f"Example {operation} Calculation:\n\n"
        calculation += f"Alphabet: {alphabet}\n"
        calculation += f"Key:      {key}\n\n"
        
        count = 0
        for char in text:
            if char.isalpha() and count < 5:
                char_upper = char.upper()
                if is_encrypt:
                    pos = alphabet.index(char_upper)
                    new_char = key[pos]
                    calculation += f"'{char_upper}' at position {pos} → '{new_char}'\n"
                else:
                    pos = key.index(char_upper)
                    new_char = alphabet[pos]
                    calculation += f"'{char_upper}' at position {pos} in key → '{new_char}' in alphabet\n"
                count += 1
        
        return calculation
    
    @staticmethod
    def generate_random_key():
        """Generate a random substitution key"""
        alphabet = list('ABCDEFGHIJKLMNOPQRSTUVWXYZ')
        shuffled = alphabet.copy()
        random.shuffle(shuffled)
        return ''.join(shuffled)


class PlayfairCipher:
    """Playfair Cipher Implementation"""
    
    @staticmethod
    def create_matrix(key):
        """Create 5x5 Playfair matrix from key"""
        key = key.upper().replace('J', 'I')
        matrix = []
        used = set()
        
        for char in key:
            if char.isalpha() and char not in used:
                matrix.append(char)
                used.add(char)
        
        for char in 'ABCDEFGHIKLMNOPQRSTUVWXYZ':
            if char not in used:
                matrix.append(char)
        
        return [matrix[i:i+5] for i in range(0, 25, 5)]
    
    @staticmethod
    def find_position(matrix, char):
        """Find position of character in matrix"""
        for i, row in enumerate(matrix):
            for j, c in enumerate(row):
                if c == char:
                    return i, j
        return None, None
    
    @staticmethod
    def prepare_text(text):
        """Prepare text for Playfair cipher"""
        text = text.upper().replace('J', 'I').replace(' ', '')
        prepared = []
        i = 0
        
        while i < len(text):
            if not text[i].isalpha():
                i += 1
                continue
                
            if i == len(text) - 1:
                prepared.extend([text[i], 'X'])
                break
            
            j = i + 1
            while j < len(text) and not text[j].isalpha():
                j += 1
            
            if j >= len(text):
                prepared.extend([text[i], 'X'])
                break
            
            if text[i] == text[j]:
                prepared.extend([text[i], 'X'])
                i += 1
            else:
                prepared.extend([text[i], text[j]])
                i = j + 1
        
        return ''.join(prepared)
    
    @staticmethod
    def encrypt(plaintext, key):
        """Encrypt plaintext using Playfair cipher"""
        matrix = PlayfairCipher.create_matrix(key)
        prepared = PlayfairCipher.prepare_text(plaintext)
        result = []
        
        for i in range(0, len(prepared), 2):
            r1, c1 = PlayfairCipher.find_position(matrix, prepared[i])
            r2, c2 = PlayfairCipher.find_position(matrix, prepared[i+1])
            
            if r1 == r2:
                result.append(matrix[r1][(c1 + 1) % 5])
                result.append(matrix[r2][(c2 + 1) % 5])
            elif c1 == c2:
                result.append(matrix[(r1 + 1) % 5][c1])
                result.append(matrix[(r2 + 1) % 5][c2])
            else:
                result.append(matrix[r1][c2])
                result.append(matrix[r2][c1])
        
        return ''.join(result)
    
    @staticmethod
    def decrypt(ciphertext, key):
        """Decrypt ciphertext using Playfair cipher"""
        matrix = PlayfairCipher.create_matrix(key)
        ciphertext = ciphertext.upper().replace(' ', '')
        result = []
        
        for i in range(0, len(ciphertext), 2):
            if i + 1 >= len(ciphertext):
                break
                
            r1, c1 = PlayfairCipher.find_position(matrix, ciphertext[i])
            r2, c2 = PlayfairCipher.find_position(matrix, ciphertext[i+1])
            
            if r1 is None or r2 is None:
                continue
            
            if r1 == r2:
                result.append(matrix[r1][(c1 - 1) % 5])
                result.append(matrix[r2][(c2 - 1) % 5])
            elif c1 == c2:
                result.append(matrix[(r1 - 1) % 5][c1])
                result.append(matrix[(r2 - 1) % 5][c2])
            else:
                result.append(matrix[r1][c2])
                result.append(matrix[r2][c1])
        
        plaintext = ''.join(result)
        if plaintext.endswith('X') and len(plaintext) > 1:
            plaintext = plaintext[:-1]
        return plaintext
    
    @staticmethod
    def show_matrix(key):
        """Display the Playfair matrix"""
        matrix = PlayfairCipher.create_matrix(key)
        display = "Playfair Matrix (I/J combined):\n\n"
        for row in matrix:
            display += '  '.join(row) + '\n'
        return display


class HillCipher:
    """Hill Cipher Implementation (2x2 matrix)"""
    
    @staticmethod
    def mod_inverse(a, m=26):
        """Find modular multiplicative inverse"""
        for i in range(1, m):
            if (a * i) % m == 1:
                return i
        return None
    
    @staticmethod
    def determinant_2x2(matrix):
        """Calculate determinant of 2x2 matrix"""
        return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]
    
    @staticmethod
    def inverse_matrix_2x2(matrix):
        """Find inverse of 2x2 matrix mod 26"""
        det = HillCipher.determinant_2x2(matrix) % 26
        det_inv = HillCipher.mod_inverse(det, 26)
        
        if det_inv is None:
            raise ValueError("Matrix is not invertible (determinant has no inverse mod 26)")
        
        inv = [
            [(matrix[1][1] * det_inv) % 26, (-matrix[0][1] * det_inv) % 26],
            [(-matrix[1][0] * det_inv) % 26, (matrix[0][0] * det_inv) % 26]
        ]
        return inv
    
    @staticmethod
    def matrix_multiply(matrix, vector):
        """Multiply 2x2 matrix with 2x1 vector mod 26"""
        result = [
            (matrix[0][0] * vector[0] + matrix[0][1] * vector[1]) % 26,
            (matrix[1][0] * vector[0] + matrix[1][1] * vector[1]) % 26
        ]
        return result
    
    @staticmethod
    def encrypt(plaintext, key_matrix):
        """Encrypt plaintext using Hill cipher"""
        plaintext = plaintext.upper().replace(' ', '')
        plaintext = ''.join([c for c in plaintext if c.isalpha()])
        
        if len(plaintext) % 2 != 0:
            plaintext += 'X'
        
        result = []
        for i in range(0, len(plaintext), 2):
            vector = [ord(plaintext[i]) - ord('A'), ord(plaintext[i+1]) - ord('A')]
            encrypted = HillCipher.matrix_multiply(key_matrix, vector)
            result.append(chr(encrypted[0] + ord('A')))
            result.append(chr(encrypted[1] + ord('A')))
        
        return ''.join(result)
    
    @staticmethod
    def decrypt(ciphertext, key_matrix):
        """Decrypt ciphertext using Hill cipher"""
        ciphertext = ciphertext.upper().replace(' ', '')
        ciphertext = ''.join([c for c in ciphertext if c.isalpha()])
        
        try:
            inv_matrix = HillCipher.inverse_matrix_2x2(key_matrix)
        except ValueError as e:
            raise e
        
        result = []
        for i in range(0, len(ciphertext), 2):
            if i + 1 >= len(ciphertext):
                break
            vector = [ord(ciphertext[i]) - ord('A'), ord(ciphertext[i+1]) - ord('A')]
            decrypted = HillCipher.matrix_multiply(inv_matrix, vector)
            result.append(chr(decrypted[0] + ord('A')))
            result.append(chr(decrypted[1] + ord('A')))
        
        plaintext = ''.join(result)
        if plaintext.endswith('X') and len(plaintext) > 1:
            plaintext = plaintext[:-1]
        return plaintext
    
    @staticmethod
    def show_calculation(text, key_matrix, is_encrypt=True):
        """Show example calculation for all pairs"""
        text = text.upper().replace(' ', '')
        text = ''.join([c for c in text if c.isalpha()])
        
        if len(text) < 2:
            return "Need at least 2 characters for calculation"
        
        if len(text) % 2 != 0:
            text += 'X'
        
        operation = "Encryption" if is_encrypt else "Decryption"
        calc = f"Example {operation} Calculation:\n\n"
        
        if is_encrypt:
            matrix = key_matrix
            calc += f"Key Matrix:\n[{matrix[0][0]}  {matrix[0][1]}]\n[{matrix[1][0]}  {matrix[1][1]}]\n\n"
        else:
            try:
                matrix = HillCipher.inverse_matrix_2x2(key_matrix)
                calc += f"Inverse Key Matrix:\n[{matrix[0][0]}  {matrix[0][1]}]\n[{matrix[1][0]}  {matrix[1][1]}]\n\n"
            except ValueError as e:
                return f"Error: {str(e)}"
        
        for i in range(0, len(text), 2):
            if i + 1 >= len(text):
                break
            
            v1 = ord(text[i]) - ord('A')
            v2 = ord(text[i+1]) - ord('A')
            
            calc += f"Pair {i//2 + 1}: '{text[i]}{text[i+1]}' = [{v1}, {v2}]\n"
            
            result = HillCipher.matrix_multiply(matrix, [v1, v2])
            
            calc += f"  [{matrix[0][0]} × {v1} + {matrix[0][1]} × {v2}] mod 26 = [{matrix[0][0]*v1} + {matrix[0][1]*v2}] mod 26 = {result[0]}\n"
            calc += f"  [{matrix[1][0]} × {v1} + {matrix[1][1]} × {v2}] mod 26 = [{matrix[1][0]*v1} + {matrix[1][1]*v2}] mod 26 = {result[1]}\n"
            calc += f"  Result: [{result[0]}, {result[1]}] = '{chr(result[0] + ord('A'))}{chr(result[1] + ord('A'))}'\n\n"
        
        return calc
