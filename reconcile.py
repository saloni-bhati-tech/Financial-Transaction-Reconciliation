
import csv
from collections import Counter
from pathlib import Path

BASE_DIR = Path(__file__).parent
BANK_FILE = BASE_DIR / "bank_statement.csv"
LEDGER_FILE = BASE_DIR / "internal_ledger.csv"
OUTPUT_FILE = BASE_DIR / "reconciliation_report.csv"


def load_transactions(file_path):
    with open(file_path, newline="", encoding="utf-8") as file:
        transactions = list(csv.DictReader(file))

    for transaction in transactions:
        transaction["amount"] = float(transaction["amount"])

    return transactions


def reconcile_transactions(bank, ledger):
    bank_counts = Counter(t["transaction_id"] for t in bank)
    ledger_counts = Counter(t["transaction_id"] for t in ledger)

    bank_data = {t["transaction_id"]: t for t in bank}
    ledger_data = {t["transaction_id"]: t for t in ledger}

    results = []

    for transaction_id in sorted(set(bank_counts) | set(ledger_counts)):
        bank_record = bank_data.get(transaction_id)
        ledger_record = ledger_data.get(transaction_id)

        duplicate = "Yes" if bank_counts[transaction_id] > 1 else "No"

        if bank_record is None:
            status = "Missing in Bank Statement"
        elif ledger_record is None:
            status = "Missing in Internal Ledger"
        elif bank_record["amount"] != ledger_record["amount"]:
            status = "Amount Mismatch"
        else:
            status = "Matched"

        results.append({
            "transaction_id": transaction_id,
            "bank_amount": bank_record["amount"] if bank_record else "",
            "ledger_amount": ledger_record["amount"] if ledger_record else "",
            "duplicate_in_bank": duplicate,
            "status": status
        })

    return results


def generate_report(results):
    fields = [
        "transaction_id",
        "bank_amount",
        "ledger_amount",
        "duplicate_in_bank",
        "status"
    ]

    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(results)

    counts = Counter(row["status"] for row in results)
    duplicate_count = sum(
        row["duplicate_in_bank"] == "Yes" for row in results
    )

    print("\n========== RECONCILIATION SUMMARY ==========")
    print(f"Matched: {counts['Matched']}")
    print(f"Amount mismatches: {counts['Amount Mismatch']}")
    print(f"Missing in internal ledger: {counts['Missing in Internal Ledger']}")
    print(f"Missing in bank statement: {counts['Missing in Bank Statement']}")
    print(f"Duplicate transaction IDs in bank: {duplicate_count}")
    print(f"Unique transaction IDs checked: {len(results)}")
    print(f"\nReport generated: {OUTPUT_FILE.name}")


def main():
    bank = load_transactions(BANK_FILE)
    ledger = load_transactions(LEDGER_FILE)

    results = reconcile_transactions(bank, ledger)
    generate_report(results)


if __name__ == "__main__":
    main()
