import argparse
from hack_tool import HackTool
from BankTransaction import get_bank_transaction_obj

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description="Bank Transaction Integrity Check")
    parser.add_argument("--create_transaction", action="store_true")
    parser.add_argument("--account", type=str)
    parser.add_argument("--amount", type=float)
    parser.add_argument("--verify", action="store_true")
    parser.add_argument("--station_to_hack", type=str, default="BANK")
    parser.add_argument("--service_to_hack", type=str)
    parser.add_argument("--transaction_id", type=str)
    parser.add_argument("--new_amount", type=float)

    args = parser.parse_args()

    if args.create_transaction:
        if args.account and args.amount:
            bank = get_bank_transaction_obj()
            bank.create_transaction(args.account, args.amount)
            print("Transaction created. Hash saved.")
    elif args.verify:
        bank = get_bank_transaction_obj()
        is_valid, message = bank.verify_integrity()
        print(message)
    elif args.service_to_hack:
        hh = HackTool(args.station_to_hack, args.service_to_hack, args.transaction_id, args.new_amount)
        hh.hack()

