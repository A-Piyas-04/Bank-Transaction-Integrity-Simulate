from BankTransaction import *

if __name__ == '__main__':
    bank = get_bank_transaction_obj()
    print(bank.transactions)
    print(bank.read_hash_record())
    is_valid, message = bank.verify_integrity()
    print(message)

