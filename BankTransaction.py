import json
import hashlib
import os
from datetime import datetime

class BankTransaction():
    def __init__(self):
        self.transactions = self.read_transactions()

    def create_transaction(self, account, amount):
        transaction_id = str(len(self.transactions) + 1)
        self.transactions[transaction_id] = {
            "id": transaction_id,
            "account": account,
            "amount": amount,
            "timestamp": datetime.now().isoformat()
        }
        self.save_transactions()

    def save_transactions(self):
        with open("transactions.json", "w") as f:
            json.dump(self.transactions, f, indent=2)
        self.save_hash()

    def read_transactions(self):
        if os.path.exists("transactions.json"):
            with open("transactions.json", "r") as f:
                return json.load(f)
        return {}

    def compute_hash(self):
        if os.path.exists("transactions.json"):
            with open("transactions.json", "rb") as f:
                return hashlib.sha256(f.read()).hexdigest()
        return None

    def save_hash(self):
        h = self.compute_hash()
        if h:
            with open("hash_record.json", "w") as f:
                json.dump({"hash": h, "timestamp": datetime.now().isoformat()}, f, indent=2)

    def read_hash_record(self):
        if os.path.exists("hash_record.json"):
            with open("hash_record.json", "r") as f:
                return json.load(f)
        return None

    def verify_integrity(self):
        current = self.compute_hash()
        stored = self.read_hash_record()
        if not stored:
            return False, "No hash record found"
        if current == stored.get("hash"):
            return True, "Integrity check PASSED - No tampering detected"
        return False, f"Integrity check FAILED - Tampering detected!"

def get_bank_transaction_obj():
    return BankTransaction()

def get_bank_transaction_obj_auth(user, passd):
    if user == 'ADMIN' and passd == 'pssd':
        return BankTransaction()

__all__ = ["get_bank_transaction_obj", "get_bank_transaction_obj_auth"]

