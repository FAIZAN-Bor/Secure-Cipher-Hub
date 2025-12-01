"""
Diffie-Hellman Key Exchange Module
Implements Diffie-Hellman algorithm for secure key exchange
"""

import random


class DiffieHellman:
    """Diffie-Hellman Key Exchange Implementation"""
    
    COMMON_PRIMES = {
        "Small (23)": 23,
        "Medium (467)": 467,
        "Large (2579)": 2579,
        "Very Large (32771)": 32771
    }
    
    @staticmethod
    def is_prime(n):
        """Check if a number is prime"""
        if n < 2:
            return False
        if n == 2:
            return True
        if n % 2 == 0:
            return False
        for i in range(3, int(n**0.5) + 1, 2):
            if n % i == 0:
                return False
        return True
    
    @staticmethod
    def is_primitive_root(g, p):
        """Check if g is a primitive root modulo p"""
        if g >= p or g < 1:
            return False
        
        if p < 1000:
            required_set = set(range(1, p))
            actual_set = set(pow(g, i, p) for i in range(1, p))
            return required_set == actual_set
        else:
            return pow(g, p-1, p) == 1
    
    @staticmethod
    def find_primitive_roots(p, count=5):
        """Find primitive roots for a prime p"""
        roots = []
        for g in range(2, min(p, 100)):
            if DiffieHellman.is_primitive_root(g, p):
                roots.append(g)
                if len(roots) >= count:
                    break
        return roots
    
    @staticmethod
    def generate_private_key(p):
        """Generate a random private key (less than p)"""
        return random.randint(2, p - 2)
    
    @staticmethod
    def compute_public_key(g, private_key, p):
        """Compute public key: A = g^a mod p or B = g^b mod p"""
        return pow(g, private_key, p)
    
    @staticmethod
    def compute_shared_secret(public_key, private_key, p):
        """Compute shared secret: K = B^a mod p or K = A^b mod p"""
        return pow(public_key, private_key, p)
    
    @staticmethod
    def show_calculation_steps(p, g, a, b):
        """Show detailed calculation steps for Diffie-Hellman"""
        steps = "Diffie-Hellman Key Exchange Calculation:\n\n"
        steps += "=" * 60 + "\n"
        steps += "PUBLIC PARAMETERS:\n"
        steps += "=" * 60 + "\n"
        steps += f"Prime number (p): {p}\n"
        steps += f"Primitive root (g): {g}\n\n"
        
        steps += "=" * 60 + "\n"
        steps += "ALICE'S CALCULATIONS:\n"
        steps += "=" * 60 + "\n"
        steps += f"Private key (a): {a}\n"
        steps += f"Public key calculation: A = g^a mod p\n"
        steps += f"A = {g}^{a} mod {p}\n"
        
        if p < 10000:
            ga = g ** a
            steps += f"A = {ga} mod {p}\n"
        
        A = pow(g, a, p)
        steps += f"A = {A}\n\n"
        
        steps += "=" * 60 + "\n"
        steps += "BOB'S CALCULATIONS:\n"
        steps += "=" * 60 + "\n"
        steps += f"Private key (b): {b}\n"
        steps += f"Public key calculation: B = g^b mod p\n"
        steps += f"B = {g}^{b} mod {p}\n"
        
        if p < 10000:
            gb = g ** b
            steps += f"B = {gb} mod {p}\n"
        
        B = pow(g, b, p)
        steps += f"B = {B}\n\n"
        
        steps += "=" * 60 + "\n"
        steps += "PUBLIC KEY EXCHANGE:\n"
        steps += "=" * 60 + "\n"
        steps += f"Alice sends A = {A} to Bob\n"
        steps += f"Bob sends B = {B} to Alice\n\n"
        
        steps += "=" * 60 + "\n"
        steps += "SHARED SECRET COMPUTATION:\n"
        steps += "=" * 60 + "\n"
        
        steps += "\nAlice computes:\n"
        steps += f"K = B^a mod p\n"
        steps += f"K = {B}^{a} mod {p}\n"
        
        if p < 10000:
            Ba = B ** a
            steps += f"K = {Ba} mod {p}\n"
        
        K_alice = pow(B, a, p)
        steps += f"K = {K_alice}\n\n"
        
        steps += "Bob computes:\n"
        steps += f"K = A^b mod p\n"
        steps += f"K = {A}^{b} mod {p}\n"
        
        if p < 10000:
            Ab = A ** b
            steps += f"K = {Ab} mod {p}\n"
        
        K_bob = pow(A, b, p)
        steps += f"K = {K_bob}\n\n"
        
        steps += "=" * 60 + "\n"
        steps += "RESULT:\n"
        steps += "=" * 60 + "\n"
        
        if K_alice == K_bob:
            steps += f"✓ Shared Secret Key (K): {K_alice}\n"
            steps += f"✓ Both Alice and Bob computed the same key!\n"
        else:
            steps += "✗ ERROR: Keys don't match!\n"
        
        steps += "\n" + "=" * 60 + "\n"
        steps += "SECURITY:\n"
        steps += "=" * 60 + "\n"
        steps += "- Public values (p, g, A, B) can be intercepted\n"
        steps += "- Private keys (a, b) remain secret\n"
        steps += f"- Without 'a' or 'b', computing K from (p, g, A, B) is hard\n"
        steps += "- This is the Discrete Logarithm Problem\n"
        
        return steps, A, B, K_alice
