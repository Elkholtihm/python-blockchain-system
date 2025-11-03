import hashlib
import json
from time import time
from flask import Flask, jsonify, request
from uuid import uuid4
from urllib.parse import urlparse
import requests
import sys
import threading

class Blockchain:
    def __init__(self):
        self.chain = []
        self.transactions = []
        self.nodes = set()
        self.create_block(proof=1, previous_hash='0')


    def create_block(self, proof, previous_hash):
        block = {
            'index': len(self.chain) + 1,
            'timestamp': time(),
            'transactions': self.transactions,
            'proof': proof,
            'previous_hash': previous_hash
        }
        self.transactions = []
        self.chain.append(block)
        return block

    def get_previous_block(self):
        return self.chain[-1]

    def hash(self, block):
        encoded_block = json.dumps(block, sort_keys=True).encode()
        return hashlib.sha256(encoded_block).hexdigest()

    def proof_of_work(self, previous_proof):
        new_proof = 1
        while True:
            hash_op = hashlib.sha256(str(new_proof**2 - previous_proof**2).encode()).hexdigest()
            if hash_op[:4] == '0000':
                return new_proof
            new_proof += 1

    def add_transaction(self, sender, receiver, amount):
        self.transactions.append({
            'sender': sender,
            'receiver': receiver,
            'amount': amount
        })
        return self.get_previous_block()['index'] + 1

    def is_chain_valid(self, chain):
        previous_block = chain[0]
        for block in chain[1:]:
            if block['previous_hash'] != self.hash(previous_block):
                return False
            previous_proof = previous_block['proof']
            proof = block['proof']
            hash_op = hashlib.sha256(str(proof**2 - previous_proof**2).encode()).hexdigest()
            if hash_op[:4] != '0000':
                return False
            previous_block = block
        return True

    def add_node(self, address):
        parsed_url = urlparse(address)
        if parsed_url.netloc:
            self.nodes.add(parsed_url.netloc)
        elif parsed_url.path:
            self.nodes.add(parsed_url.path)

    def replace_chain(self):
        network = self.nodes
        longest_chain = None
        max_length = len(self.chain)

        for node in network:
            try:
                response = requests.get(f'http://{node}/get_chain', timeout=2)
                if response.status_code == 200:
                    length = response.json()['length']
                    chain = response.json()['chain']
                    if length > max_length and self.is_chain_valid(chain):
                        max_length = length
                        longest_chain = chain
            except:
                pass

        if longest_chain:
            self.chain = longest_chain
            return True
        return False


# ------------------- Flask Setup -------------------
app = Flask(__name__)
node_address = str(uuid4()).replace('-', '')
blockchain = Blockchain()

@app.route('/mine_block', methods=['GET'])
def mine_block():
    previous_block = blockchain.get_previous_block()
    previous_proof = previous_block['proof']
    proof = blockchain.proof_of_work(previous_proof)
    previous_hash = blockchain.hash(previous_block)
    blockchain.add_transaction(sender='System', receiver=node_address, amount=1)
    block = blockchain.create_block(proof, previous_hash)
    return jsonify({
        'message': 'Block mined successfully',
        'index': block['index'],
        'transactions': block['transactions'],
        'proof': block['proof'],
        'previous_hash': block['previous_hash']
    }), 200

@app.route('/add_transaction', methods=['POST'])
def add_transaction():
    json_data = request.get_json()
    required_fields = ['sender', 'receiver', 'amount']
    if not all(field in json_data for field in required_fields):
        return 'Missing fields', 400
    index = blockchain.add_transaction(json_data['sender'], json_data['receiver'], json_data['amount'])
    return jsonify({'message': f'Transaction will be added to Block {index}'}), 201

@app.route('/get_chain', methods=['GET'])
def get_chain():
    return jsonify({'chain': blockchain.chain, 'length': len(blockchain.chain)}), 200

@app.route('/connect_node', methods=['POST'])
def connect_node():
    json_data = request.get_json()
    nodes = json_data.get('nodes')
    if nodes is None:
        return "No node", 400
    for node in nodes:
        blockchain.add_node(node)
    return jsonify({'message': 'All nodes connected', 'total_nodes': list(blockchain.nodes)}), 201

@app.route('/replace_chain', methods=['GET'])
def replace_chain():
    replaced = blockchain.replace_chain()
    msg = 'Chain replaced' if replaced else 'Current chain is already valid'
    return jsonify({'message': msg, 'chain': blockchain.chain}), 200

# ------------------- Auto connection -------------------
def auto_connect(base_port, node_port, total_nodes):
    # Wait 2 seconds to ensure all nodes are up
    import time
    time.sleep(2)
    other_nodes = [f"http://127.0.0.1:{p}" for p in range(base_port, base_port + total_nodes) if p != node_port]
    try:
        requests.post(f"http://127.0.0.1:{node_port}/connect_node", json={"nodes": other_nodes})
        requests.get(f"http://127.0.0.1:{node_port}/replace_chain")
        print(f"[Node {node_port}] Connected to network and synchronized.")
    except Exception as e:
        print(f"[Node {node_port}] Connection failed: {e}")

# ------------------- Auto synchronization -------------------
def auto_sync(node_port, interval=5):
    """Automatically synchronize chain every `interval` seconds."""
    import time
    while True:
        try:
            requests.get(f"http://127.0.0.1:{node_port}/replace_chain", timeout=2)
            print(f"[Node {node_port}] Chain synchronized.")
        except Exception as e:
            print(f"[Node {node_port}] Sync error: {e}")
        time.sleep(interval)


if __name__ == '__main__':
    port = int(sys.argv[1])
    total_nodes = 3
    # Start auto-connect thread
    threading.Thread(target=auto_connect, args=(5000, port, total_nodes), daemon=True).start()
    # Start auto-sync thread (every 5 seconds)
    threading.Thread(target=auto_sync, args=(port,), daemon=True).start()
    app.run(host='127.0.0.1', port=port)
