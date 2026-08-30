"""
Test CHSH violation with simple entanglement
"""
from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import Aer
from collections import defaultdict

backend = Aer.get_backend('qasm_simulator')

def test_simple_bell_pair():
    """Test a simple Bell pair with Z and X measurements"""

    results = defaultdict(lambda: {'alice': [], 'bob': []})
    shots_per_basis = 1000

    for alice_basis in ['Z', 'X']:
        for bob_basis in ['Z', 'X']:
            qr = QuantumRegister(2, 'q')
            cr = ClassicalRegister(2, 'c')
            qc = QuantumCircuit(qr, cr)

            # Create Bell pair |Φ+⟩ = (|00⟩ + |11⟩)/√2
            qc.h(0)
            qc.cx(0, 1)

            # Measurement basis rotations
            if alice_basis == 'X':
                qc.h(0)
            if bob_basis == 'X':
                qc.h(1)

            # Measure
            qc.measure([0, 1], [0, 1])

            # Run circuit
            transpiled = transpile(qc, backend)
            job = backend.run(transpiled, shots=shots_per_basis)
            counts = job.result().get_counts()

            # Extract individual measurement results
            for measurement, count in counts.items():
                alice_bit = int(measurement[-1])
                bob_bit = int(measurement[-2])
                results[(alice_basis, bob_basis)]['alice'].extend([alice_bit] * count)
                results[(alice_basis, bob_basis)]['bob'].extend([bob_bit] * count)

    # Calculate CHSH
    def correlation(bits_a, bits_b):
        results_a = [1 - 2*a for a in bits_a]
        results_b = [1 - 2*b for b in bits_b]
        products = [a * b for a, b in zip(results_a, results_b)]
        return sum(products) / len(products)

    E = {}
    for basis_pair in [('Z','Z'), ('Z','X'), ('X','Z'), ('X','X')]:
        E[basis_pair] = correlation(
            results[basis_pair]['alice'],
            results[basis_pair]['bob']
        )
        print(f"E{basis_pair}: {E[basis_pair]:.3f}")

    S = abs(E[('Z','Z')] - E[('Z','X')] + E[('X','Z')] + E[('X','X')])
    print(f"\nCHSH S-value: {S:.3f}")

    if S > 2.0:
        print(f"✅ Quantum advantage! Violates classical bound by {S-2:.3f}")
    else:
        print(f"❌ No violation. Classical regime.")

    return S

if __name__ == "__main__":
    print("Testing simple Bell pair CHSH violation\n")
    print("="*60)
    test_simple_bell_pair()
    print("="*60)
