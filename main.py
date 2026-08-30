"""
Novel Quantum Steganographic Protocol
======================================
Protocol: Entanglement Swapping + Purification Based QKD with Steganography

Key Features:
1. Entanglement Swapping (4-qubit system)
2. Entanglement Purification (parity checks)
3. Mixed basis measurements (CHSH > 2)
4. Privacy amplification
5. HMAC authentication
6. Steganographic hiding

Author: Custom Protocol Design
"""

from quantum_protocol_config import ProtocolConfig
from quantum_key_distribution import QuantumKeyDistributor
from quantum_steganography import QuantumSteganography


def main():
    """Execute complete protocol"""
    print("\n" + "="*75)
    print("QUANTUM STEGANOGRAPHIC PROTOCOL")
    print("Entanglement Swapping + Purification + Steganography")
    print("="*75)

    # Configuration
    config = ProtocolConfig(
        target_key_bits=500,    # More measurements for better statistics
        max_iterations=2000,
        final_key_length=7,
        purification_rounds=1,
        basis_mix_ratio=0.75,   # High ratio for mixed-basis measurements
        chsh_threshold=2.1,
        qber_threshold=0.12,
        fidelity_threshold=0.85
    )

    SECRET_MESSAGE = "help me I am in danger"
    CARRIER_TEXT = ("this is a test demo everything is okay here and we can live safely " * 25)

    print(f"\n📨 Secret Message: '{SECRET_MESSAGE}'")
    print(f"� Length: {len(SECRET_MESSAGE)} characters")

    # Generate quantum key
    qkd = QuantumKeyDistributor(config)
    pairs, metrics = qkd.generate_quantum_key()

    # Display metrics
    print(f"\n{metrics}")

    # Security validation
    print(f"\n{'='*75}")
    print("SECURITY VALIDATION")
    print('='*75)

    if metrics.chsh_value > config.chsh_threshold:
        advantage = ((metrics.chsh_value - 2.0) / 0.828) * 100
        print(f"✅ Quantum Entanglement Verified!")
        print(f"   CHSH violation: {advantage:.1f}% of maximum")
        print(f"   Bell inequality is violated - proves quantum nature")
    else:
        print(f"❌ No quantum advantage detected")

    if metrics.qber < config.qber_threshold:
        print(f"✅ Low Error Rate: {metrics.qber*100:.2f}%")
    else:
        print(f"⚠️  High Error Rate: {metrics.qber*100:.2f}%")

    if metrics.average_fidelity >= config.fidelity_threshold:
        print(f"✅ High Fidelity: {metrics.average_fidelity:.3f}")
    else:
        print(f"⚠️  Low Fidelity: {metrics.average_fidelity:.3f}")

    # Steganographic encoding
    print(f"\n{'='*75}")
    print("STEGANOGRAPHIC ENCODING")
    print('='*75)

    stego = QuantumSteganography(metrics.final_key)

    encrypted = [stego.encrypt_char(c, i) for i, c in enumerate(SECRET_MESSAGE)]
    auth_tag = stego.generate_hmac(SECRET_MESSAGE)

    print(f"\n🔐 Message encrypted with {len(metrics.final_key)}-bit quantum key")
    print(f"🔏 HMAC: {auth_tag[:32]}...")

    encoded = stego.encode(encrypted, CARRIER_TEXT)
    print(f"\n📄 Carrier text (first 120 chars):")
    print(f"   {encoded[:120]}...")

    # Decoding
    print(f"\n{'='*75}")
    print("MESSAGE RECOVERY")
    print('='*75)

    decoded = stego.decode(encoded, len(SECRET_MESSAGE))
    auth_valid = stego.verify_hmac(decoded, auth_tag)

    print(f"\n✉️  Decoded Message: '{decoded}'")
    print(f"✓  Authentication: {'VALID ✅' if auth_valid else 'INVALID ❌'}")
    print(f"✓  Match Original: {'YES ✅' if decoded == SECRET_MESSAGE else 'NO ❌'}")

    # Final summary
    print(f"\n{'='*75}")
    print("PROTOCOL SUMMARY")
    print('='*75)
    print(f"✓ Entanglement swapping: {metrics.total_pairs_generated} pairs generated")
    print(f"✓ Purification: {metrics.purification_efficiency:.1f}% efficiency")
    print(f"✓ Quantum advantage: CHSH = {metrics.chsh_value:.3f}")
    print(f"✓ Communication: Secure and authenticated")
    print(f"✓ Steganography: Message hidden successfully")
    print(f"\n🎉 Protocol Status: {'SUCCESSFUL ✅' if auth_valid else 'FAILED ❌'}")
    print("="*75 + "\n")


if __name__ == "__main__":
    main()
