"""
Quantum Steganography Module
============================
Steganographic encoding/decoding with quantum key encryption.

Features:
- Case-based steganography (upper/lower case encoding)
- Rotating key encryption
- HMAC authentication
- Message integrity verification

Author: Custom Protocol Design
"""

import hashlib
import hmac
from typing import List


class QuantumSteganography:
    """Steganographic encoding/decoding"""

    def __init__(self, key: str):
        """
        Initialize steganography with quantum-generated key
        
        Args:
            key: Binary string key generated from quantum protocol
        """
        self.key = key

    def encrypt_char(self, char: str, position: int) -> str:
        """
        Encrypt character with rotating key

        Args:
            char: Character to encrypt
            position: Position in message (used for key rotation)

        Returns:
            7-bit binary string of encrypted character
        """
        rotation = position % len(self.key)
        rotated = self.key[rotation:] + self.key[:rotation]
        # Take only 7 bits to match character size
        key_bits = rotated[:7] if len(rotated) >= 7 else rotated.ljust(7, '0')
        key_val = int(key_bits, 2)
        return format(ord(char) ^ key_val, "07b")

    def decrypt_bitstring(self, bitstring: str, position: int) -> str:
        """
        Decrypt bitstring to character

        Args:
            bitstring: 7-bit encrypted binary string
            position: Position in message (for key rotation)

        Returns:
            Decrypted character
        """
        rotation = position % len(self.key)
        rotated = self.key[rotation:] + self.key[:rotation]
        # Take only 7 bits to match character size
        key_bits = rotated[:7] if len(rotated) >= 7 else rotated.ljust(7, '0')
        key_val = int(key_bits, 2)
        return chr(int(bitstring, 2) ^ key_val)

    def generate_hmac(self, message: str) -> str:
        """
        Generate HMAC authentication tag
        
        Args:
            message: Message to authenticate
            
        Returns:
            HMAC hex digest
        """
        key_bytes = int(self.key, 2).to_bytes((len(self.key) + 7) // 8, byteorder='big')
        return hmac.new(key_bytes, message.encode(), hashlib.sha256).hexdigest()

    def verify_hmac(self, message: str, tag: str) -> bool:
        """
        Verify HMAC tag
        
        Args:
            message: Message to verify
            tag: HMAC tag to check
            
        Returns:
            True if tag is valid
        """
        return hmac.compare_digest(self.generate_hmac(message), tag)

    def encode(self, encrypted_bits: List[str], carrier: str) -> str:
        """
        Encode message in carrier text using case steganography
        
        Args:
            encrypted_bits: List of 7-bit encrypted character strings
            carrier: Carrier text to hide message in
            
        Returns:
            Encoded carrier text with hidden message
        """
        encoded = ""
        pos = 0

        for bitstring in encrypted_bits:
            for bit in bitstring:
                # Skip non-alphabetic characters
                while pos < len(carrier) and not carrier[pos].isalpha():
                    encoded += carrier[pos]
                    pos += 1
                if pos >= len(carrier):
                    break
                # Encode bit as uppercase (1) or lowercase (0)
                encoded += carrier[pos].upper() if bit == '1' else carrier[pos].lower()
                pos += 1

        # Append remaining carrier text
        if pos < len(carrier):
            encoded += carrier[pos:]
        return encoded

    def decode(self, encoded: str, msg_length: int) -> str:
        """
        Decode hidden message from carrier text
        
        Args:
            encoded: Encoded carrier text
            msg_length: Length of hidden message in characters
            
        Returns:
            Decoded message
        """
        decoded = ""
        bitstring = ""
        position = 0

        for char in encoded:
            if char.isalpha():
                # Extract bit from case
                bitstring += '1' if char.isupper() else '0'
                if len(bitstring) == 7:
                    # Decrypt character
                    decoded += self.decrypt_bitstring(bitstring, position)
                    bitstring = ""
                    position += 1
                    if position >= msg_length:
                        break
        return decoded
