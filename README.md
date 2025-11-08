# Quantum Steganographic Protocol# Quantum Steganography System



A complete implementation of quantum key distribution with entanglement swapping, purification, and steganographic message hiding.A modular quantum steganography system that combines Quantum Key Distribution (QKD) with steganographic encoding for secure communication.



## 🚀 Features## File Structure



- **Entanglement Swapping**: 4-qubit system creating entanglement between distant parties```

- **Entanglement Purification**: Bilateral CNOT protocol to improve fidelityResearch/

- **Mixed Basis Measurements**: Z and X basis for CHSH Bell test├── main.py                          # Main execution pipeline

- **Privacy Amplification**: SHA-256 based key compression├── quantum_metrics.py               # QuantumMetrics dataclass

- **HMAC Authentication**: Message integrity verification├── quantum_key_generator.py         # Quantum key generation with entanglement

- **Steganographic Encoding**: Case-based hiding in carrier text├── quantum_metrics_calculator.py    # Security metrics calculator

├── secure_messaging.py              # Encryption and steganography

## 📁 Project Structure├── __init__.py                      # Package initialization

├── temp.py                          # Original combined code (backup)

```└── README.md                        # This file

Research/```

├── main.py                          # Main execution script

├── quantum_protocol_config.py       # Configuration and data structures## Modules Overview

├── entanglement_swapping.py         # Entanglement swapping generator

├── entanglement_purification.py     # Purification protocols### 1. **quantum_metrics.py**

├── quantum_key_distribution.py      # QKD main protocol- `QuantumMetrics` dataclass

├── quantum_steganography.py         # Steganographic encoding/decoding- Stores quantum key quality metrics (CHSH, QBER, key length)

├── __init__.py                      # Package initialization- Validates security thresholds

└── README.md                        # This file

```### 2. **quantum_key_generator.py**

- `QuantumKeyGenerator` class

## 🏗️ Module Overview- Creates Bell pairs and entanglement swapping circuits

- Implements purification checks

### `quantum_protocol_config.py`- Generates raw quantum keys

Contains all configuration and result data structures:

- `ProtocolConfig`: Protocol parameters and thresholds### 3. **quantum_metrics_calculator.py**

- `SwappingResult`: Individual entanglement swapping result- `QuantumMetricsCalculator` class

- `ProtocolMetrics`: Complete protocol metrics and statistics- Calculates CHSH S-value for quantum entanglement verification

- Calculates Quantum Bit Error Rate (QBER)

### `entanglement_swapping.py`- Privacy amplification using SHA-256

Implements the 4-qubit entanglement swapping protocol:

- Creates two independent Bell pairs### 4. **secure_messaging.py**

- Performs Bell measurement on middle qubits- `SecureMessaging` class

- Generates entanglement between Alice and Bob- Character encryption/decryption using quantum key

- HMAC authentication

### `entanglement_purification.py`- Steganographic encoding (uppercase/lowercase)

Purification protocols to improve fidelity:

- Parity check verification### 5. **main.py**

- Bilateral CNOT purification- Complete execution pipeline

- Multi-round purification support- Demonstrates all system components

- User-friendly output with security metrics

### `quantum_key_distribution.py`

Main QKD protocol orchestration:## Usage

- Generates raw entangled pairs

- Applies purification roundsRun the main program:

- Calculates CHSH S-value

- Computes QBER```powershell

- Privacy amplificationpython main.py

```

### `quantum_steganography.py`

Steganographic encoding and decoding:Or import individual modules:

- Character encryption with rotating keys

- Case-based steganography```python

- HMAC authenticationfrom quantum_key_generator import QuantumKeyGenerator

- Message recoveryfrom secure_messaging import SecureMessaging



## 🔧 Usage# Generate quantum key

qkg = QuantumKeyGenerator()

### Basic Usagealice_bits, bob_bits, alice_bases, bob_bases = qkg.generate_raw_key(target_length=16)



```python# Use for encryption

from quantum_protocol_config import ProtocolConfigmessenger = SecureMessaging(key="1010101")

from quantum_key_distribution import QuantumKeyDistributorencrypted = messenger.encrypt_char("A", 0)

from quantum_steganography import QuantumSteganography```



# Configure protocol## Dependencies

config = ProtocolConfig(

    target_key_bits=40,- qiskit

    purification_rounds=2,- qiskit-aer

    final_key_length=7- rustworkx

)- numpy



# Generate quantum keyInstall all dependencies:

qkd = QuantumKeyDistributor(config)

pairs, metrics = qkd.generate_quantum_key()```powershell

pip install qiskit qiskit-aer rustworkx numpy

# Use key for steganography```

stego = QuantumSteganography(metrics.final_key)

encrypted = [stego.encrypt_char(c, i) for i, c in enumerate("secret")]## Security Features

```

✓ Quantum Key Distribution (QKD)  

### Running the Complete Protocol✓ Entanglement swapping  

✓ CHSH inequality test (quantum verification)  

```bash✓ QBER monitoring  

python main.py✓ Privacy amplification  

```✓ HMAC authentication  

✓ Steganographic hiding  

## 📊 Protocol Workflow

---

1. **Phase 1: Entanglement Generation***Organized structure for better maintainability and modularity*

   - Generate raw entangled pairs via swapping
   - Apply mixed basis measurements
   - Collect entanglement statistics

2. **Phase 2: Purification**
   - Perform parity checks on pair groups
   - Distill high-fidelity pairs
   - Discard low-quality pairs

3. **Phase 3: Key Distribution**
   - Calculate CHSH value (quantum advantage verification)
   - Compute QBER (error rate)
   - Apply privacy amplification

4. **Phase 4: Steganography**
   - Encrypt message with quantum key
   - Generate HMAC authentication tag
   - Hide in carrier text using case encoding
   - Decode and verify message

## 🔐 Security Features

### Quantum Security
- **CHSH Test**: Verifies quantum entanglement (S > 2.0)
- **QBER Analysis**: Monitors channel errors (< 12% threshold)
- **Fidelity Tracking**: Ensures high-quality entanglement (> 0.85)

### Classical Security
- **Privacy Amplification**: Reduces key to eliminate partial information
- **HMAC-SHA256**: Authentication and integrity verification
- **Rotating Keys**: Position-dependent encryption

## 📈 Metrics

The protocol tracks comprehensive metrics:

```
📊 Entanglement Generation:
   Total Pairs Generated: 80
   After Purification: 40
   Purification Efficiency: 50.0%
   Average Fidelity: 0.975

🔐 Quantum Key Distribution:
   Raw Key Length: 40 bits
   CHSH S-value: 2.456 ✅ QUANTUM ENTANGLED
   QBER: 5.23% ✅ EXCELLENT

🔑 Final Amplified Key: 1011001
```

## ⚙️ Configuration Options

### ProtocolConfig Parameters

| Parameter | Default | Description |
|-----------|---------|-------------|
| `target_key_bits` | 40 | Number of key bits to generate |
| `max_iterations` | 1500 | Maximum pair generation attempts |
| `final_key_length` | 7 | Length after privacy amplification |
| `purification_rounds` | 2 | Number of purification iterations |
| `basis_mix_ratio` | 0.6 | Probability of mixed basis measurement |
| `chsh_threshold` | 2.0 | Minimum CHSH value for quantum advantage |
| `qber_threshold` | 0.12 | Maximum acceptable error rate (12%) |
| `fidelity_threshold` | 0.85 | Minimum required fidelity |

## 🧪 Example Output

```
✅ Quantum Entanglement Verified!
   CHSH violation: 55.1% of maximum
   Bell inequality is violated - proves quantum nature

✅ Low Error Rate: 5.23%
✅ High Fidelity: 0.975

🔐 Message encrypted with 7-bit quantum key
✉️  Decoded Message: 'help me I am in danger'
✓  Authentication: VALID ✅
✓  Match Original: YES ✅

🎉 Protocol Status: SUCCESSFUL ✅
```

## 📚 Dependencies

- `qiskit` - Quantum computing framework
- `qiskit-aer` - Aer quantum simulator
- `numpy` - Numerical computing
- Standard library: `hashlib`, `hmac`, `random`, `dataclasses`

Install dependencies:

```bash
pip install qiskit qiskit-aer numpy
```

## 🎯 Key Advantages

1. **True Quantum Security**: Uses entanglement swapping for provable security
2. **Error Correction**: Purification improves fidelity and reduces errors
3. **Verifiable**: CHSH test proves quantum nature of correlation
4. **Stealth Communication**: Messages hidden in innocent-looking text
5. **Authenticated**: HMAC prevents tampering and forgery

## 📖 Protocol Reference

This implementation is based on:
- Entanglement swapping (Żukowski et al., 1993)
- Entanglement purification (Bennett et al., 1996)
- CHSH inequality (Clauser, Horne, Shimony, Holt, 1969)
- E91 QKD protocol concepts (Ekert, 1991)

## 🔬 Research Applications

- Secure quantum communication
- Quantum cryptography research
- Steganographic protocol development
- Quantum entanglement studies
- Bell inequality experiments

## 📝 License

Custom Protocol Design - Educational and Research Use

## 👨‍💻 Author

Custom Protocol Design Team

---

**Note**: This is a simulation using Qiskit Aer. For production quantum cryptography, use real quantum hardware or certified QKD systems.
