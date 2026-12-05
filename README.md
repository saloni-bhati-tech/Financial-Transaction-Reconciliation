# Financial Transaction Reconciliation and Reporting Automation

## Project Overview
A Python-based financial transaction reconciliation tool that compares bank statement records with internal ledger records to identify discrepancies and generate a structured reconciliation report.

## Features
- Compares transaction records using unique transaction IDs.
- Identifies matched transactions.
- Detects transaction amount mismatches.
- Identifies transactions missing from either data source.
- Flags duplicate transaction IDs in bank statements.
- Generates an automated CSV reconciliation report.
- Displays a summary of reconciliation results.

## Technologies Used
- Python 3
- CSV module
- Collections module
- File handling and data processing

## Project Structure
- `reconcile.py` – Main reconciliation program.
- `bank_statement.csv` – Sample bank transaction data.
- `internal_ledger.csv` – Sample internal ledger data.
- `reconciliation_report.csv` – Generated reconciliation output.

## How to Run
1. Ensure Python is installed.
2. Open the project folder in the terminal.
3. Run:

   `python reconcile.py`

4. View the generated `reconciliation_report.csv`.

## Learning Outcomes
- Understanding financial transaction reconciliation.
- Working with structured financial data.
- Detecting discrepancies and duplicate records.
- Automating repetitive reporting tasks using Python.

## Disclaimer
This project uses sample transaction data for educational and demonstration purposes. It is not connected to any real banking system.
