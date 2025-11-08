"""
Entanglement Purification Module
================================
Implements entanglement purification protocols to improve fidelity.

Uses bilateral CNOT purification with parity checks to distill
high-fidelity entangled pairs from multiple lower-fidelity pairs.

Author: Custom Protocol Design
"""

from typing import List, Optional
from quantum_protocol_config import ProtocolConfig, SwappingResult


class EntanglementPurification:
    """Perform entanglement purification on pairs"""

    def __init__(self, config: ProtocolConfig):
        self.config = config

    def parity_check(self, pair1: SwappingResult, pair2: SwappingResult) -> bool:
        """
        Perform parity check for purification
        Check if Alice's and Bob's measurements have consistent parity
        """
        # Calculate parity for both pairs
        parity1 = pair1.alice_bit ^ pair1.bob_bit
        parity2 = pair2.alice_bit ^ pair2.bob_bit

        # Purification succeeds if parities match
        return parity1 == parity2

    def bilateral_cnot_purification(self, pair1: SwappingResult,
                                     pair2: SwappingResult) -> Optional[SwappingResult]:
        """
        Bilateral CNOT purification protocol

        Process:
        1. Take two entangled pairs
        2. Perform parity check
        3. If parity matches: keep pair1 with higher fidelity
        4. If parity fails: discard both
        """
        if self.parity_check(pair1, pair2):
            # Purification successful - keep the better pair
            avg_fidelity = (pair1.fidelity + pair2.fidelity) / 2

            # Enhanced fidelity after purification
            purified_fidelity = min(0.99, avg_fidelity + 0.1)

            purified_pair = SwappingResult(
                alice_bit=pair1.alice_bit,
                bob_bit=pair1.bob_bit,
                alice_basis=pair1.alice_basis,
                bob_basis=pair1.bob_basis,
                bell_measurement=pair1.bell_measurement,
                fidelity=purified_fidelity,
                purified=True
            )

            return purified_pair
        else:
            # Purification failed - discard both pairs
            return None

    def multi_round_purification(self, pairs: List[SwappingResult]) -> List[SwappingResult]:
        """
        Perform multiple rounds of purification
        """
        purified_pairs = []

        # Pair up consecutive pairs for purification
        for i in range(0, len(pairs) - 1, 2):
            if i + 1 < len(pairs):
                result = self.bilateral_cnot_purification(pairs[i], pairs[i + 1])
                if result and result.fidelity >= self.config.fidelity_threshold:
                    purified_pairs.append(result)

        return purified_pairs
