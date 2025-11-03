# Python Blockchain System

A complete decentralized blockchain system built in Python featuring proof-of-work mining, consensus algorithm, REST API, and automatic node synchronization across distributed networks.

---

## Features

- **Blockchain Core:** Complete blockchain implementation with cryptographic hashing (SHA-256)
- **Proof of Work:** Mining algorithm with adjustable difficulty
- **Transaction System:** Add and manage transactions between users
- **Mining Rewards:** Automatic reward distribution to miners
- **Decentralized Network:** Multiple nodes running simultaneously
- **Consensus Algorithm:** Longest chain rule for network synchronization
- **REST API:** Flask-based API for easy interaction
- **Auto-Synchronization:** Nodes automatically sync every 5 seconds
- **Chain Validation:** Cryptographic verification of blockchain integrity

---

## Requirements

- Python 3.7+
- Flask
- Requests library

---

## Installation

### Clone the repository:
```bash
git clone https://github.com/yourusername/python-blockchain-system.git
cd python-blockchain-system
```

### Create a virtual environment (recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### Install dependencies:
```bash
pip install -r requirements.txt
```

---

## Usage

### Running a Single Node
To run a single blockchain node:
```bash
python blockchain_app.py 5000
```
The node will be accessible at `http://127.0.0.1:5000`

---

### Running Multiple Nodes (Network Simulation)
To simulate a decentralized network with multiple nodes:
```bash
python run_network.py
```
This will start 3 nodes on ports **5000**, **5001**, and **5002**.  
They will automatically connect and synchronize.

---

## API Endpoints

### Mine a Block
```bash
GET http://127.0.0.1:5000/mine_block
```
Mines a new block with pending transactions and adds it to the blockchain.

---

### Add a Transaction
```bash
POST http://127.0.0.1:5000/add_transaction
Content-Type: application/json
{
  "sender": "Alice",
  "receiver": "Bob",
  "amount": 10
}
```
Adds a new transaction to the pending transaction pool.

---

### Get the Blockchain
```bash
GET http://127.0.0.1:5000/get_chain
```
Returns the complete blockchain with all blocks.

---

### Connect Nodes
```bash
POST http://127.0.0.1:5000/connect_node
Content-Type: application/json
{
  "nodes": ["http://127.0.0.1:5001", "http://127.0.0.1:5002"]
}
```
Registers other nodes in the network.

---

### Synchronize Chain
```bash
GET http://127.0.0.1:5000/replace_chain
```
Executes the consensus algorithm to sync with the network's longest valid chain.

---

## Example Workflow

1. **Start the Network**
   ```bash
   python run_network.py
   ```

2. **Add a Transaction**
   ```bash
   curl -X POST http://127.0.0.1:5000/add_transaction \
     -H "Content-Type: application/json" \
     -d '{"sender": "Hamza", "receiver": "Ali", "amount": 10}'
   ```

3. **Mine the Block**
   ```bash
   curl http://127.0.0.1:5000/mine_block
   ```

4. **View the Blockchain**
   ```bash
   curl http://127.0.0.1:5000/get_chain
   ```

5. **Check Other Nodes (Auto-Synced)**
   ```bash
   curl http://127.0.0.1:5001/get_chain
   curl http://127.0.0.1:5002/get_chain
   ```
   All nodes will show the same blockchain!

---

## Architecture

### Block Structure
Each block contains:
- `index`: Block number in the chain  
- `timestamp`: Block creation time  
- `transactions`: List of transactions in the block  
- `proof`: Proof of work (nonce)  
- `previous_hash`: SHA-256 hash of the previous block  

---

### Proof of Work
The mining algorithm finds a proof value where:
```
SHA256(proof² - previous_proof²)
```
starts with `0000` (4 leading zeros).

---

### Consensus Mechanism
- Nodes query each other for their chains  
- The longest valid chain is adopted  
- Invalid chains are rejected  
- Auto-synchronization occurs every 5 seconds  

---

## Security Features

- **Cryptographic Hashing:** SHA-256 ensures block immutability  
- **Chain Validation:** Verifies hash linkage and proof of work  
- **Tamper Detection:** Any modification invalidates the chain  
- **Consensus Protection:** Only valid chains are accepted  

---

## Project Structure
```
python-blockchain-system/
│
├── blockchain_app.py      # Main blockchain application
├── run_network.py         # Network simulation script
├── README.md              # This file
├── Blockchain_system_report.pdf    # report
└── requirements.txt       # Python dependencies (optional)
```

---

## Technical Details

### Technologies Used
- Python 3: Core programming language  
- Flask: Web framework for REST API  
- hashlib: SHA-256 cryptographic hashing  
- requests: HTTP library for node communication  
- threading: Background synchronization tasks  
- uuid: Unique node identification  

---

### Classes and Methods

#### Blockchain Class
- `create_block()`: Creates a new block  
- `hash()`: Computes SHA-256 hash  
- `proof_of_work()`: Mining algorithm  
- `add_transaction()`: Adds pending transactions  
- `is_chain_valid()`: Validates blockchain integrity  
- `add_node()`: Registers peer nodes  
- `replace_chain()`: Consensus algorithm  

---

## Future Enhancements

- Digital signature verification  
- Merkle trees for transaction validation  
- Adjustable mining difficulty  
- Wallet management system  
- Smart contract capabilities  
- Byzantine fault tolerance  
- Persistent storage (database)  
- Web-based dashboard UI  
---