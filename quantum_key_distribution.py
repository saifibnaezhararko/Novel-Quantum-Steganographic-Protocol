"""
Quantum Key Distribution Module
===============================
Main QKD protocol implementing entanglement swapping, purification,
and privacy amplification.

Features:
- Mixed basis measurements for CHSH Bell test
- QBER calculation
- Privacy amplification using SHA-256
- Comprehensive metrics tracking

Author: Custom Protocol Design
"""

import random
import hashlib
from typing import List, Tuple, Dict
from collections import defaultdict
from quantum_protocol_config import ProtocolConfig, SwappingResult, ProtocolMetrics
from entanglement_swapping import EntanglementSwappingGenerator
from entanglement_purification import EntanglementPurification


class QuantumKeyDistributor:
    """Main QKD protocol with swapping and purification"""

    def __init__(self, config: ProtocolConfig):
        self.config = config
        self.swapping_gen = EntanglementSwappingGenerator(config)
        self.purifier = EntanglementPurification(config)

    def choose_measurement_bases(self) -> Tuple[str, str]:
        """Choose measurement bases for Alice and Bob"""
        if random.random() < self.config.basis_mix_ratio:
            # Mixed bases for Bell test
            alice_basis = random.choice(['Z', 'X'])
            bob_basis = random.choice(['Z', 'X'])
        else:
            # Same basis for key generation
            basis = random.choice(['Z', 'X'])
            alice_basis = bob_basis = basis

        return alice_basis, bob_basis

    def generate_quantum_key(self) -> Tuple[List[SwappingResult], ProtocolMetrics]:
        """
        Main protocol: Generate quantum key using swapping + purification
        """
        print(f"\n{'='*75}")
        print("QUANTUM KEY GENERATION WITH SWAPPING + PURIFICATION")
        print('='*75)

        raw_pairs = []
        total_generated = 0

        print(f"\n[Phase 1] Generating entanglement-swapped pairs...")
        print(f"Target: {self.config.target_key_bits * 2} pairs (before purification)")

        # Generate more pairs than needed (some will be discarded in purification)
        target_raw = self.config.target_key_bits * 2

        while total_generated < target_raw and total_generated < self.config.max_iterations:
            alice_basis, bob_basis = self.choose_measurement_bases()
            pair = self.swapping_gen.generate_swapped_pair(alice_basis, bob_basis)
            raw_pairs.append(pair)
            total_generated += 1

            if total_generated % 100 == 0:
                print(f"   Generated: {total_generated}/{target_raw} pairs")

        print(f"   ✓ Total raw pairs: {len(raw_pairs)}")

        # Purification
        print(f"\n[Phase 2] Entanglement Purification...")
        print(f"   Rounds: {self.config.purification_rounds}")

        purified_pairs = raw_pairs
        for round_num in range(self.config.purification_rounds):
            purified_pairs = self.purifier.multi_round_purification(purified_pairs)
            print(f"   Round {round_num + 1}: {len(purified_pairs)} pairs remaining")

        # Trim to target length
        final_pairs = purified_pairs[:self.config.target_key_bits]

        efficiency = (len(final_pairs) / total_generated * 100) if total_generated > 0 else 0
        print(f"   ✓ Final purified pairs: {len(final_pairs)}")
        print(f"   ✓ Purification efficiency: {efficiency:.1f}%")

        # Calculate metrics
        alice_bits = [p.alice_bit for p in final_pairs]
        bob_bits = [p.bob_bit for p in final_pairs]
        alice_bases = [p.alice_basis for p in final_pairs]
        bob_bases = [p.bob_basis for p in final_pairs]

        chsh = self._calculate_chsh(alice_bits, bob_bits, alice_bases, bob_bases)
        qber = self._calculate_qber(alice_bits, bob_bits, alice_bases, bob_bases)
        avg_fidelity = sum(p.fidelity for p in final_pairs) / len(final_pairs) if final_pairs else 0
        basis_dist = self._get_basis_distribution(alice_bases, bob_bases)
        final_key = self._privacy_amplification(alice_bits)

        metrics = ProtocolMetrics(
            total_pairs_generated=total_generated,
            pairs_after_purification=len(final_pairs),
            purification_efficiency=efficiency,
            raw_key_length=len(final_pairs),
            chsh_value=chsh,
            qber=qber,
            average_fidelity=avg_fidelity,
            final_key=final_key,
            basis_distribution=basis_dist
        )

        return final_pairs, metrics

    def _calculate_chsh(self, alice_bits, bob_bits, alice_bases, bob_bases) -> float:
        """Calculate CHSH S-value"""
        def correlation(bits_a, bits_b):
            if not bits_a:
                return 0.0
            n_same = sum(1 for a, b in zip(bits_a, bits_b) if a == b)
            n_diff = len(bits_a) - n_same
            return (n_same - n_diff) / len(bits_a)

        basis_data = defaultdict(lambda: {'alice': [], 'bob': []})
        for a, b, ab, bb in zip(alice_bits, bob_bits, alice_bases, bob_bases):
            basis_data[(ab, bb)]['alice'].append(a)
            basis_data[(ab, bb)]['bob'].append(b)

        E = {}
        for basis_pair in [('Z','Z'), ('Z','X'), ('X','Z'), ('X','X')]:
            if basis_pair in basis_data and basis_data[basis_pair]['alice']:
                E[basis_pair] = correlation(
                    basis_data[basis_pair]['alice'],
                    basis_data[basis_pair]['bob']
                )
            else:
                E[basis_pair] = 0.0

        S = abs(E[('Z','Z')] - E[('Z','X')] + E[('X','Z')] + E[('X','X')])
        return S

    def _calculate_qber(self, alice_bits, bob_bits, alice_bases, bob_bases) -> float:
        """Calculate QBER for same-basis measurements"""
        same_basis = [(a, b) for a, b, ab, bb in zip(alice_bits, bob_bits, alice_bases, bob_bases)
                     if ab == bb]
        if not same_basis:
            return 0.0
        errors = sum(1 for a, b in same_basis if a != b)
        return errors / len(same_basis)

    def _get_basis_distribution(self, alice_bases, bob_bases) -> Dict:
        """Get basis usage statistics"""
        dist = defaultdict(int)
        for a, b in zip(alice_bases, bob_bases):
            dist[(a, b)] += 1
        return dict(dist)

    def _privacy_amplification(self, bits: List[int]) -> str:
        """Privacy amplification using SHA-256"""
        key_str = ''.join(str(b) for b in bits)
        digest = hashlib.sha256(key_str.encode()).hexdigest()
        bin_digest = bin(int(digest, 16))[2:].zfill(256)
        return bin_digest[:self.config.final_key_length]
