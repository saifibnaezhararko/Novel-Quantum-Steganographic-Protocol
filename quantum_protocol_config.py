"""
Quantum Steganographic Protocol - Configuration and Data Classes
================================================================
Contains all configuration and result data structures for the protocol.

Author: Custom Protocol Design
"""

from dataclasses import dataclass
from typing import Dict, Tuple


@dataclass
class ProtocolConfig:
    """Configuration for quantum steganographic protocol"""
    target_key_bits: int = 40
    max_iterations: int = 1500
    final_key_length: int = 7
    purification_rounds: int = 2
    basis_mix_ratio: float = 0.6
    chsh_threshold: float = 2.0
    qber_threshold: float = 0.12
    fidelity_threshold: float = 0.85


@dataclass
class SwappingResult:
    """Result from entanglement swapping"""
    alice_bit: int
    bob_bit: int
    alice_basis: str
    bob_basis: str
    bell_measurement: str
    fidelity: float
    purified: bool


@dataclass
class ProtocolMetrics:
    """Protocol performance metrics"""
    total_pairs_generated: int
    pairs_after_purification: int
    purification_efficiency: float
    raw_key_length: int
    chsh_value: float
    qber: float
    average_fidelity: float
    final_key: str
    basis_distribution: Dict[Tuple[str, str], int]

    def __str__(self):
        quantum_status = "✅ QUANTUM ENTANGLED" if self.chsh_value > 2.0 else "❌ CLASSICAL"
        qber_status = "✅ EXCELLENT" if self.qber < 0.10 else "⚠️ ACCEPTABLE" if self.qber < 0.15 else "❌ HIGH"

        return (f"\n{'='*75}\n"
                f"QUANTUM STEGANOGRAPHIC PROTOCOL METRICS\n"
                f"{'='*75}\n"
                f"📊 Entanglement Generation:\n"
                f"   Total Pairs Generated: {self.total_pairs_generated}\n"
                f"   After Purification: {self.pairs_after_purification}\n"
                f"   Purification Efficiency: {self.purification_efficiency:.1f}%\n"
                f"   Average Fidelity: {self.average_fidelity:.3f}\n\n"
                f"🔐 Quantum Key Distribution:\n"
                f"   Raw Key Length: {self.raw_key_length} bits\n"
                f"   CHSH S-value: {self.chsh_value:.3f} {quantum_status}\n"
                f"   QBER: {self.qber*100:.2f}% {qber_status}\n\n"
                f"📈 Basis Statistics:\n"
                f"   Z-Z pairs: {self.basis_distribution.get(('Z','Z'), 0)}\n"
                f"   Z-X pairs: {self.basis_distribution.get(('Z','X'), 0)}\n"
                f"   X-Z pairs: {self.basis_distribution.get(('X','Z'), 0)}\n"
                f"   X-X pairs: {self.basis_distribution.get(('X','X'), 0)}\n\n"
                f"🔑 Final Amplified Key: {self.final_key}\n"
                f"{'='*75}")
