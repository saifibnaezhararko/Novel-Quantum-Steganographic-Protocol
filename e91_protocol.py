"""
E91 Quantum Key Distribution Protocol
======================================
Implementation of Ekert's 1991 entanglement-based QKD protocol.

Key Features:
- EPR pair generation (Bell states)
- Mixed basis measurements (Z, X, Y for Bell test)
- CHSH Bell inequality test for security
- Key sifting and reconciliation
- Privacy amplification
- QBER calculation

Author: E91 Protocol Implementation
"""

import random
import math
import hashlib
from typing import List, Tuple, Dict
from collections import defaultdict
from dataclasses import dataclass


@dataclass
class E91Config:
    """Configuration for E91 protocol"""
    target_key_bits: int = 256
    max_iterations: int = 2000
    final_key_length: int = 128
    bell_test_ratio: float = 0.5  # Fraction of pairs used for Bell test
    chsh_threshold: float = 2.0
    qber_threshold: float = 0.11
    fidelity: float = 0.95  # Simulated EPR pair fidelity


@dataclass
class EPRPair:
    """EPR entangled pair (Bell state)"""
    alice_basis: str
    bob_basis: str
    alice_bit: int
    bob_bit: int
    bell_state: str = "|Φ+⟩"  # Default Bell state
    fidelity: float = 1.0


@dataclass
class E91Metrics:
    """E91 protocol metrics"""
    total_pairs_generated: int
    pairs_for_bell_test: int
    pairs_for_key: int
    chsh_value: float
    qber: float
    raw_key_length: int
    final_key: str
    basis_distribution: Dict[Tuple[str, str], int]

    def __str__(self):
        quantum_status = "OK QUANTUM ENTANGLED" if self.chsh_value > 2.0 else "FAILED CLASSICAL"
        qber_status = "OK EXCELLENT" if self.qber < 0.10 else "WARNING ACCEPTABLE" if self.qber < 0.15 else "FAILED HIGH"

        return (f"\n{'='*75}\n"
                f"E91 PROTOCOL METRICS\n"
                f"{'='*75}\n"
                f"[*] EPR Pair Generation:\n"
                f"   Total Pairs Generated: {self.total_pairs_generated}\n"
                f"   Pairs for Bell Test: {self.pairs_for_bell_test}\n"
                f"   Pairs for Key: {self.pairs_for_key}\n\n"
                f"[KEY] Quantum Key Distribution:\n"
                f"   Raw Key Length: {self.raw_key_length} bits\n"
                f"   CHSH S-value: {self.chsh_value:.3f} {quantum_status}\n"
                f"   QBER: {self.qber*100:.2f}% {qber_status}\n\n"
                f"[STATS] Basis Statistics:\n"
                f"   Z-A pairs: {self.basis_distribution.get(('Z','A'), 0)}\n"
                f"   Z-B pairs: {self.basis_distribution.get(('Z','B'), 0)}\n"
                f"   X-A pairs: {self.basis_distribution.get(('X','A'), 0)}\n"
                f"   X-B pairs: {self.basis_distribution.get(('X','B'), 0)}\n\n"
                f"[KEY] Final Amplified Key: {self.final_key[:64]}...\n"
                f"{'='*75}")


class E91Protocol:
    """E91 Quantum Key Distribution Protocol"""

    def __init__(self, config: E91Config):
        self.config = config

    def generate_bell_state(self) -> str:
        """
        Generate Bell state
        Using |Φ+⟩ = (|00⟩ + |11⟩)/√2 for maximum correlation
        """
        return "|Φ+⟩"  # Maximally entangled state

    def choose_measurement_bases(self) -> Tuple[str, str]:
        """
        Choose measurement bases for Alice and Bob
        E91 uses optimal angles for maximum CHSH violation
        Alice: {0°, 45°} = {Z, X}
        Bob: {22.5°, 67.5°} = {A, B}
        """
        alice_basis = random.choice(['Z', 'X'])  # 0° or 45°
        bob_basis = random.choice(['A', 'B'])    # 22.5° or 67.5°

        return alice_basis, bob_basis

    def measure_epr_pair(self, bell_state: str, alice_basis: str, bob_basis: str) -> Tuple[int, int]:
        """
        Simulate measurement of EPR pair in chosen bases
        Returns (alice_bit, bob_bit)

        For Bell state |Φ+⟩ = (|00⟩ + |11⟩)/√2:
        - Same basis: perfect correlation
        - Different basis: quantum correlation P(same) = cos²(θ/2)
        """
        # Alice measures first - completely random
        alice_bit = random.randint(0, 1)

        # Calculate correlation probability based on basis angle
        angles = {'Z': 0, 'X': 45, 'A': 22.5, 'B': 67.5}
        theta = abs(angles[alice_basis] - angles[bob_basis])

        # Quantum mechanics: P(same result) = cos²(θ/2) for |Φ+⟩
        prob_same = (math.cos(math.radians(theta / 2))) ** 2

        # Apply noise
        if random.random() > self.config.fidelity:
            prob_same = 0.5  # Noise makes it random

        # Bob's measurement
        if random.random() < prob_same:
            bob_bit = alice_bit  # Correlated
        else:
            bob_bit = 1 - alice_bit  # Anti-correlated

        return alice_bit, bob_bit

    def _get_correlation(self, basis_a: str, basis_b: str) -> float:
        """
        Get quantum correlation for different basis combinations
        Based on cos²(θ) for angle θ between measurement bases

        For CHSH: angles are 0°, 22.5°, 45° for optimal violation
        Simplified to Z(0°), X(22.5°), Y(45°)
        """
        # Use angles optimized for CHSH violation
        angles = {'Z': 0, 'X': 22.5, 'Y': 45}
        theta = abs(angles[basis_a] - angles[basis_b])
        # Quantum correlation: E = cos(2θ)
        return abs(math.cos(math.radians(2 * theta)))

    def generate_epr_pairs(self) -> List[EPRPair]:
        """Generate EPR pairs and perform measurements"""
        print(f"\n[Phase 1] Generating EPR Pairs...")
        print(f"Target: {self.config.max_iterations} pairs")

        pairs = []
        for i in range(self.config.max_iterations):
            # Generate Bell state
            bell_state = self.generate_bell_state()

            # Choose measurement bases
            alice_basis, bob_basis = self.choose_measurement_bases()

            # Measure
            alice_bit, bob_bit = self.measure_epr_pair(bell_state, alice_basis, bob_basis)

            pair = EPRPair(
                alice_basis=alice_basis,
                bob_basis=bob_basis,
                alice_bit=alice_bit,
                bob_bit=bob_bit,
                bell_state=bell_state,
                fidelity=self.config.fidelity
            )
            pairs.append(pair)

            if (i + 1) % 500 == 0:
                print(f"   Generated: {i + 1}/{self.config.max_iterations} pairs")

        print(f"   [+] Total EPR pairs: {len(pairs)}")
        return pairs

    def perform_bell_test(self, pairs: List[EPRPair]) -> float:
        """
        Perform CHSH Bell inequality test
        S = |E(a,b) - E(a,b') + E(a',b) + E(a',b')|
        Classical limit: S ≤ 2
        Quantum: S ≤ 2√2 ≈ 2.828
        """
        print(f"\n[Phase 2] Bell Inequality Test (CHSH)...")

        def correlation(bits_a, bits_b):
            if not bits_a:
                return 0.0
            n_same = sum(1 for a, b in zip(bits_a, bits_b) if a == b)
            n_diff = len(bits_a) - n_same
            return (n_same - n_diff) / len(bits_a)

        # Group pairs by basis combinations
        basis_data = defaultdict(lambda: {'alice': [], 'bob': []})
        for pair in pairs:
            basis_data[(pair.alice_basis, pair.bob_basis)]['alice'].append(pair.alice_bit)
            basis_data[(pair.alice_basis, pair.bob_basis)]['bob'].append(pair.bob_bit)

        # Calculate correlation coefficients E(a,b)
        # For optimal CHSH: Alice uses Z,X (0°,45°), Bob uses A,B (22.5°,67.5°)
        E = {}
        for basis_pair in [('Z','A'), ('Z','B'), ('X','A'), ('X','B')]:
            if basis_pair in basis_data and basis_data[basis_pair]['alice']:
                E[basis_pair] = correlation(
                    basis_data[basis_pair]['alice'],
                    basis_data[basis_pair]['bob']
                )
            else:
                E[basis_pair] = 0.0

        # CHSH S-value: S = |E(Z,A) - E(Z,B) + E(X,A) + E(X,B)|
        # With optimal angles, this should give S ≈ 2√2 ≈ 2.828
        S = abs(E[('Z','A')] - E[('Z','B')] + E[('X','A')] + E[('X','B')])

        print(f"   Correlations:")
        print(f"      E(Z,A) = {E[('Z','A')]:+.3f}")
        print(f"      E(Z,B) = {E[('Z','B')]:+.3f}")
        print(f"      E(X,A) = {E[('X','A')]:+.3f}")
        print(f"      E(X,B) = {E[('X','B')]:+.3f}")
        print(f"   [+] CHSH S-value: {S:.3f}")

        if S > 2.0:
            violation = ((S - 2.0) / 0.828) * 100
            print(f"   [+] Bell inequality violated! ({violation:.1f}% of max)")
            print(f"   [+] Quantum entanglement confirmed!")
        else:
            print(f"   WARNING  No Bell violation detected")

        return S

    def key_sifting(self, pairs: List[EPRPair]) -> Tuple[List[int], List[int]]:
        """
        Key sifting: Keep only pairs where Alice and Bob used same basis
        This is the basis reconciliation step
        """
        print(f"\n[Phase 3] Key Sifting (Basis Reconciliation)...")

        alice_key = []
        bob_key = []

        compatible_count = 0
        for pair in pairs:
            # Map compatible bases: Z(0°) with A(22.5°), X(45°) with B(67.5°)
            compatible = (
                (pair.alice_basis == 'Z' and pair.bob_basis == 'A') or
                (pair.alice_basis == 'X' and pair.bob_basis == 'B')
            )

            if compatible:
                alice_key.append(pair.alice_bit)
                bob_key.append(pair.bob_bit)
                compatible_count += 1

        sifting_efficiency = (compatible_count / len(pairs) * 100) if pairs else 0
        print(f"   Total pairs: {len(pairs)}")
        print(f"   Compatible basis pairs: {compatible_count}")
        print(f"   [+] Sifting efficiency: {sifting_efficiency:.1f}%")

        return alice_key, bob_key

    def calculate_qber(self, alice_key: List[int], bob_key: List[int]) -> float:
        """Calculate Quantum Bit Error Rate"""
        print(f"\n[Phase 4] Error Rate Analysis...")

        if not alice_key:
            return 0.0

        # Use a subset for QBER estimation (typically ~10%)
        sample_size = max(10, len(alice_key) // 10)
        errors = sum(1 for a, b in zip(alice_key[:sample_size], bob_key[:sample_size]) if a != b)
        qber = errors / sample_size

        print(f"   Sample size: {sample_size} bits")
        print(f"   Errors: {errors}")
        print(f"   [+] QBER: {qber*100:.2f}%")

        # Remove tested bits from key
        alice_key[:] = alice_key[sample_size:]
        bob_key[:] = bob_key[sample_size:]

        return qber

    def privacy_amplification(self, key_bits: List[int]) -> str:
        """
        Privacy amplification using SHA-256
        Reduces key length but ensures security against eavesdropping
        """
        print(f"\n[Phase 5] Privacy Amplification...")
        print(f"   Input key length: {len(key_bits)} bits")

        key_str = ''.join(str(b) for b in key_bits)
        digest = hashlib.sha256(key_str.encode()).hexdigest()
        bin_digest = bin(int(digest, 16))[2:].zfill(256)
        final_key = bin_digest[:self.config.final_key_length]

        print(f"   [+] Final key length: {len(final_key)} bits")

        return final_key

    def generate_quantum_key(self) -> E91Metrics:
        """
        Main E91 protocol execution
        """
        print(f"\n{'='*75}")
        print("E91 QUANTUM KEY DISTRIBUTION PROTOCOL")
        print('='*75)

        # Step 1: Generate EPR pairs
        all_pairs = self.generate_epr_pairs()

        # Split pairs for Bell test and key generation
        num_bell_test = int(len(all_pairs) * self.config.bell_test_ratio)
        bell_test_pairs = all_pairs[:num_bell_test]
        key_pairs = all_pairs[num_bell_test:]

        print(f"\nPairs allocated:")
        print(f"   Bell test: {len(bell_test_pairs)}")
        print(f"   Key generation: {len(key_pairs)}")

        # Step 2: Bell inequality test (security check)
        chsh_value = self.perform_bell_test(bell_test_pairs)

        # Step 3: Key sifting (basis reconciliation)
        alice_key, bob_key = self.key_sifting(key_pairs)

        # Step 4: QBER calculation
        qber = self.calculate_qber(alice_key, bob_key)

        # Step 5: Privacy amplification
        final_key = self.privacy_amplification(alice_key)

        # Calculate basis distribution
        basis_dist = defaultdict(int)
        for pair in all_pairs:
            basis_dist[(pair.alice_basis, pair.bob_basis)] += 1

        metrics = E91Metrics(
            total_pairs_generated=len(all_pairs),
            pairs_for_bell_test=len(bell_test_pairs),
            pairs_for_key=len(key_pairs),
            chsh_value=chsh_value,
            qber=qber,
            raw_key_length=len(alice_key),
            final_key=final_key,
            basis_distribution=dict(basis_dist)
        )

        return metrics
