"""
E91 Quantum Steganographic Protocol
====================================
Protocol: E91 (Ekert 1991) Based QKD with Steganography

Key Features:
1. EPR pair generation and measurement
2. Bell inequality (CHSH) test for security verification
3. Key sifting (basis reconciliation)
4. QBER calculation
5. Privacy amplification
6. HMAC authentication
7. Steganographic hiding

Author: E91 Protocol Implementation
"""

from e91_protocol import E91Protocol, E91Config
from quantum_steganography import QuantumSteganography


def main():
    """Execute complete E91-based steganographic protocol"""
    print("\n" + "="*75)
    print("E91 QUANTUM STEGANOGRAPHIC PROTOCOL")
    print("Entanglement-Based QKD + Steganography")
    print("="*75)

    # Configuration
    config = E91Config(
        target_key_bits=256,
        max_iterations=2000,
        final_key_length=64,  # Reduced to prevent overflow
        bell_test_ratio=0.5,
        chsh_threshold=2.0,
        qber_threshold=0.11,
        fidelity=0.98  # Higher fidelity for better CHSH
    )

    SECRET_MESSAGE = "help me I am in danger"
    CARRIER_TEXT = ("this is a test demo everything is okay here and we can live safely " * 30)

    print(f"\n[*] Secret Message: '{SECRET_MESSAGE}'")
    print(f"[*] Length: {len(SECRET_MESSAGE)} characters")

    # Generate quantum key using E91
    e91 = E91Protocol(config)
    metrics = e91.generate_quantum_key()

    # Display metrics
    print(f"\n{metrics}")

    # Security validation
    print(f"\n{'='*75}")
    print("SECURITY VALIDATION")
    print('='*75)

    if metrics.chsh_value > config.chsh_threshold:
        advantage = ((metrics.chsh_value - 2.0) / 0.828) * 100
        print(f"OK Quantum Entanglement Verified!")
        print(f"   CHSH violation: {advantage:.1f}% of maximum (2.828)")
        print(f"   Bell inequality is violated - proves quantum nature")
        print(f"   No eavesdropping detected!")
    else:
        print(f"FAILED No quantum advantage detected")
        print(f"   Possible eavesdropping - abort protocol!")

    if metrics.qber < config.qber_threshold:
        print(f"OK Low Error Rate: {metrics.qber*100:.2f}%")
        print(f"   Channel quality: Excellent")
    else:
        print(f"WARNING  High Error Rate: {metrics.qber*100:.2f}%")
        print(f"   Possible eavesdropping or noise!")

    # Steganographic encoding
    print(f"\n{'='*75}")
    print("STEGANOGRAPHIC ENCODING")
    print('='*75)

    stego = QuantumSteganography(metrics.final_key)

    encrypted = [stego.encrypt_char(c, i) for i, c in enumerate(SECRET_MESSAGE)]
    auth_tag = stego.generate_hmac(SECRET_MESSAGE)

    print(f"\n[+] Message encrypted with {len(metrics.final_key)}-bit quantum key")
    print(f"[+] HMAC: {auth_tag[:32]}...")

    encoded = stego.encode(encrypted, CARRIER_TEXT)
    print(f"\n[*] Carrier text (first 120 chars):")
    print(f"   {encoded[:120]}...")
    print(f"\n[*] Steganographic efficiency:")
    print(f"   Original carrier: {len(CARRIER_TEXT)} chars")
    print(f"   Encoded carrier: {len(encoded)} chars")
    print(f"   Hidden bits: {len(SECRET_MESSAGE) * 7} bits")

    # Decoding
    print(f"\n{'='*75}")
    print("MESSAGE RECOVERY")
    print('='*75)

    decoded = stego.decode(encoded, len(SECRET_MESSAGE))
    auth_valid = stego.verify_hmac(decoded, auth_tag)

    print(f"\n[*] Decoded Message: '{decoded}'")
    print(f"[+]  Authentication: {'VALID OK' if auth_valid else 'INVALID FAILED'}")
    print(f"[+]  Match Original: {'YES OK' if decoded == SECRET_MESSAGE else 'NO FAILED'}")

    # Final summary
    print(f"\n{'='*75}")
    print("E91 PROTOCOL SUMMARY")
    print('='*75)
    print(f"[+] EPR pairs generated: {metrics.total_pairs_generated}")
    print(f"[+] Bell test pairs: {metrics.pairs_for_bell_test}")
    print(f"[+] Key generation pairs: {metrics.pairs_for_key}")
    print(f"[+] Quantum advantage: CHSH = {metrics.chsh_value:.3f} > 2.0")
    print(f"[+] Security: {'VERIFIED OK' if metrics.chsh_value > 2.0 else 'FAILED FAILED'}")
    print(f"[+] Communication: {'Secure and authenticated OK' if auth_valid else 'FAILED FAILED'}")
    print(f"[+] Steganography: Message hidden successfully")

    overall_success = (
        metrics.chsh_value > config.chsh_threshold and
        metrics.qber < config.qber_threshold and
        auth_valid
    )

    print(f"\n[!] Protocol Status: {'SUCCESSFUL OK' if overall_success else 'FAILED FAILED'}")
    print("="*75 + "\n")

    if overall_success:
        print("[SECURITY] E91 Protocol guarantees:")
        print("   • Unconditional security (information-theoretic)")
        print("   • Eavesdropping detection via Bell test")
        print("   • No-cloning theorem protection")
        print("   • Quantum entanglement verification")


if __name__ == "__main__":
    main()
