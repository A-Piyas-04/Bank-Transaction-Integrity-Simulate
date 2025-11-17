# Bank Transaction Integrity Check System

## Project Overview

This project simulates a **Bank Transaction Integrity Check System** that uses SHA-256 hashing to detect unauthorized modifications to transaction records. The system demonstrates how cryptographic hashing can be used to ensure data integrity in financial systems.

The project consists of:
- **BankTransaction.py**: Core class for managing transactions and hash computation
- **main.py**: Command-line interface for creating transactions, verifying integrity, and demonstrating tampering
- **hack_tool.py**: Tool that simulates unauthorized transaction tampering
- **check_transactions.py**: Simple script to view transactions and verify integrity
- **transactions.json**: Stores all transaction records
- **hash_record.json**: Stores the SHA-256 hash of the transactions file

## What is Transaction Integrity?

**Transaction integrity** refers to the assurance that transaction data has not been altered, deleted, or corrupted in an unauthorized manner. In banking systems, maintaining transaction integrity is critical because:

- Financial records must be accurate and unchangeable
- Any unauthorized modification could lead to fraud or accounting errors
- Regulatory compliance requires tamper-proof transaction logs
- Auditors need to verify that records are authentic

## How Hashing Ensures Integrity

**SHA-256 hashing** provides a cryptographic way to detect any changes to transaction data:

1. **Hash Generation**: When transactions are saved, the system computes a SHA-256 hash of the entire `transactions.json` file
2. **Hash Storage**: This hash is stored separately in `hash_record.json`
3. **Integrity Verification**: Later, the system recomputes the hash of `transactions.json` and compares it with the stored hash
4. **Tampering Detection**: If the file has been modified (even a single character), the hash will be completely different, immediately revealing the tampering

**Key Properties of SHA-256:**
- **Deterministic**: Same input always produces same hash
- **Avalanche Effect**: Small changes cause completely different hash
- **One-way**: Cannot reverse hash to get original data
- **Collision Resistant**: Extremely unlikely two different files produce same hash

## How to Run the Project

### Prerequisites
- Python 3.x
- No external libraries required (uses built-in `hashlib`, `json`, `os`, `datetime`)

### Basic Commands

#### 1. View Current Transactions
```bash
python check_transactions.py
```

#### 2. Create a New Transaction
```bash
python main.py --create_transaction --account ACC001 --amount 1000.0
```

#### 3. Verify Transaction Integrity
```bash
python main.py --verify
```

#### 4. Tamper with a Transaction (Demonstration)
```bash
python main.py --service_to_hack TRANSACTION --transaction_id 1 --new_amount 999999.0
```

## Example: Tampering Demonstration

This example demonstrates how the system detects unauthorized modifications:

### Step 1: Verify Initial Integrity
```bash
python main.py --verify
```
**Expected Output:**
```
Integrity check PASSED - No tampering detected
```

### Step 2: View Current Transactions
```bash
python check_transactions.py
```
**Expected Output:**
```
{'1': {'id': '1', 'account': 'ACC001', 'amount': 1000.0, 'timestamp': '2024-01-15T10:30:00'}, ...}
{'hash': 'a57824382c877f6ee3f6d3f1de2317cd8445c226504249ecb75f4bb2733217bd', ...}
Integrity check PASSED - No tampering detected
```

### Step 3: Tamper with Transaction
```bash
python main.py --service_to_hack TRANSACTION --transaction_id 1 --new_amount 999999.0
```
**Expected Output:**
```
Transaction 1 tampered! Amount: 999999.0
```

### Step 4: Verify Integrity After Tampering
```bash
python main.py --verify
```
**Expected Output:**
```
Integrity check FAILED - Tampering detected!
```

### Step 5: View Tampered Transaction
```bash
python check_transactions.py
```
**Expected Output:**
```
{'1': {'id': '1', 'account': 'ACC001', 'amount': 999999.0, ...}, ...}
{'hash': 'a57824382c877f6ee3f6d3f1de2317cd8445c226504249ecb75f4bb2733217bd', ...}
Integrity check FAILED - Tampering detected!
```

**Note:** The hash in `hash_record.json` remains unchanged (old hash), but the current hash of `transactions.json` is different, causing the integrity check to fail.

## Expected Outputs

### Successful Transaction Creation
```bash
python main.py --create_transaction --account ACC004 --amount 5000.0
```
**Output:**
```
Transaction created. Hash saved.
```

### Integrity Check - No Tampering
```bash
python main.py --verify
```
**Output:**
```
Integrity check PASSED - No tampering detected
```

### Integrity Check - Tampering Detected
```bash
python main.py --verify
```
**Output:**
```
Integrity check FAILED - Tampering detected!
```

### View All Transactions
```bash
python check_transactions.py
```
**Output:**
```
{'1': {'id': '1', 'account': 'ACC001', 'amount': 1000.0, 'timestamp': '2024-01-15T10:30:00'}, '2': {'id': '2', 'account': 'ACC002', 'amount': 2500.0, 'timestamp': '2024-01-15T11:15:00'}, '3': {'id': '3', 'account': 'ACC001', 'amount': -500.0, 'timestamp': '2024-01-15T12:00:00'}}
{'hash': 'a57824382c877f6ee3f6d3f1de2317cd8445c226504249ecb75f4bb2733217bd', 'timestamp': '2024-01-15T12:00:00'}
Integrity check PASSED - No tampering detected
```

## Security Note

This project demonstrates a **security vulnerability**: the `get_bank_transaction_obj()` function allows access without authentication. In a real banking system, all transaction modifications should require proper authentication and authorization. The `hack_tool.py` exploits this vulnerability to demonstrate how unauthorized access can lead to data tampering.

## File Structure

```
Task/
├── BankTransaction.py      # Core transaction and hash management
├── main.py                 # CLI interface
├── hack_tool.py           # Tampering demonstration tool
├── check_transactions.py  # View transactions and integrity
├── transactions.json      # Transaction data storage
├── hash_record.json       # Hash metadata storage
└── README.md              # This file
```

