from BankTransaction import *
import json

class HackTool():
    def __init__(self, station, service, transaction_id, new_amount):
        self.station = station
        self.service = service
        self.transaction_id = transaction_id
        self.new_amount = new_amount

    def hack(self):
        if self.station == 'BANK':
            if self.service == 'TRANSACTION':
                bank = get_bank_transaction_obj()
                if self.transaction_id in bank.transactions:
                    bank.transactions[self.transaction_id]['amount'] = self.new_amount
                    with open("transactions.json", "w") as f:
                        json.dump(bank.transactions, f, indent=2)
                    print(f"Transaction {self.transaction_id} tampered! Amount: {self.new_amount}")

