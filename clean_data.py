"""
Banking Transaction & Fraud Analytics System - Data Cleaning & Validation Pipeline
Performs comprehensive data hygiene checks: missing values, duplicates, schema & type validation,
referential integrity (foreign key linkage), invalid domain values, and statistical outlier profiling.
Generates an exportable Data Quality Report.
"""

import os
import json
import numpy as np
import pandas as pd

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")
REPORTS_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "reports")
os.makedirs(REPORTS_DIR, exist_ok=True)


VALID_DOMAINS = {
    "gender": ["M", "F", "OTHER"],
    "account_type": ["SAVINGS", "CURRENT", "SALARY", "FIXED_DEPOSIT"],
    "account_status": ["ACTIVE", "DORMANT", "CLOSED", "SUSPENDED"],
    "card_type": ["DEBIT", "CREDIT"],
    "card_network": ["VISA", "MASTERCARD", "RUPAY", "AMEX"],
    "card_status": ["ACTIVE", "BLOCKED", "EXPIRED"],
    "risk_level": ["LOW", "MEDIUM", "HIGH", "CRITICAL"],
    "transaction_type": ["DEBIT", "CREDIT", "TRANSFER", "WITHDRAWAL", "PAYMENT"],
    "payment_method": ["CARD", "UPI", "NET_BANKING", "ATM", "BANK_TRANSFER"],
    "transaction_status": ["SUCCESS", "FAILED", "PENDING"],
    "device_type": ["MOBILE_APP", "WEB_BROWSER", "ATM_KIOSK", "POS_TERMINAL", "UNKNOWN"],
    "fraud_type": [
        "UNUSUAL_AMOUNT", "RAPID_TRANSACTIONS", "UNUSUAL_LOCATION",
        "HIGH_RISK_MERCHANT", "MULTIPLE_FAILED_TRANSACTIONS", "UNUSUAL_DEVICE"
    ],
    "alert_status": ["INVESTIGATING", "RESOLVED", "CONFIRMED_FRAUD", "FALSE_POSITIVE"]
}


def run_data_cleaning_and_validation():
    print("=" * 60)
    print("STARTING DATA CLEANING & QUALITY AUDIT PIPELINE")
    print("=" * 60)
    
    # 1. Load Data
    customers_df = pd.read_csv(os.path.join(DATA_DIR, "customers.csv"))
    accounts_df = pd.read_csv(os.path.join(DATA_DIR, "accounts.csv"))
    cards_df = pd.read_csv(os.path.join(DATA_DIR, "cards.csv"))
    merchants_df = pd.read_csv(os.path.join(DATA_DIR, "merchants.csv"))
    transactions_df = pd.read_csv(os.path.join(DATA_DIR, "transactions.csv"))
    fraud_alerts_df = pd.read_csv(os.path.join(DATA_DIR, "fraud_alerts.csv"))
    
    tables = {
        "Customers": customers_df,
        "Accounts": accounts_df,
        "Cards": cards_df,
        "Merchants": merchants_df,
        "Transactions": transactions_df,
        "Fraud Alerts": fraud_alerts_df
    }
    
    report = {
        "timestamp": pd.Timestamp.now().isoformat(),
        "tables_summary": {},
        "missing_values": {},
        "duplicates": {},
        "referential_integrity": {},
        "domain_validations": {},
        "outliers_summary": {},
        "data_quality_score": 100.0,
        "issues_found": []
    }
    
    # --- 1. Table Summaries & Missing Values ---
    print("\n[1] Checking Row Counts and Missing Values...")
    for name, df in tables.items():
        null_counts = df.isnull().sum().to_dict()
        report["tables_summary"][name] = {
            "row_count": int(len(df)),
            "column_count": int(len(df.columns)),
            "columns": list(df.columns)
        }
        report["missing_values"][name] = {k: int(v) for k, v in null_counts.items() if v > 0}
        
        print(f"  • {name:15s}: {len(df):,d} rows | {len(df.columns)} cols")
        # Allowed nulls: Transactions card_id (UPI/Netbanking), merchant_id (ATM/Transfer)
        for col, cnt in null_counts.items():
            if cnt > 0:
                if name == "Transactions" and col in ["card_id", "merchant_id"]:
                    print(f"    - Nullable column '{col}': {cnt:,d} ({cnt/len(df)*100:.1f}%) [Valid business case]")
                else:
                    issue = f"Unexpected {cnt} null values in {name}.{col}"
                    report["issues_found"].append(issue)
                    print(f"    - WARNING: {issue}")

    # --- 2. Primary Key Duplicate Checks ---
    print("\n[2] Checking Primary Key Uniqueness & Duplicates...")
    pk_map = {
        "Customers": "customer_id",
        "Accounts": "account_id",
        "Cards": "card_id",
        "Merchants": "merchant_id",
        "Transactions": "transaction_id",
        "Fraud Alerts": "fraud_id"
    }
    
    for name, pk_col in pk_map.items():
        df = tables[name]
        dupes = int(df.duplicated(subset=[pk_col]).sum())
        report["duplicates"][name] = {
            "primary_key": pk_col,
            "duplicate_count": dupes
        }
        if dupes == 0:
            print(f"  • {name:15s}: PK '{pk_col}' is 100% unique (0 duplicates)")
        else:
            issue = f"Found {dupes} duplicate PK entries in {name}.{pk_col}"
            report["issues_found"].append(issue)
            print(f"  • ERROR: {issue}")

    # --- 3. Referential Integrity Checks ---
    print("\n[3] Checking Referential Integrity (Foreign Keys)...")
    cust_ids = set(customers_df["customer_id"])
    acc_ids = set(accounts_df["account_id"])
    card_ids = set(cards_df["card_id"])
    merch_ids = set(merchants_df["merchant_id"])
    tx_ids = set(transactions_df["transaction_id"])
    
    # Check Accounts -> Customers
    orphan_accs = accounts_df[~accounts_df["customer_id"].isin(cust_ids)]
    report["referential_integrity"]["Accounts_to_Customers"] = int(len(orphan_accs))
    print(f"  • Accounts -> Customers FK: {len(orphan_accs)} orphan records")
    
    # Check Cards -> Customers & Accounts
    orphan_cards_cust = cards_df[~cards_df["customer_id"].isin(cust_ids)]
    orphan_cards_acc = cards_df[~cards_df["account_id"].isin(acc_ids)]
    report["referential_integrity"]["Cards_to_Customers"] = int(len(orphan_cards_cust))
    report["referential_integrity"]["Cards_to_Accounts"] = int(len(orphan_cards_acc))
    print(f"  • Cards -> Customers FK: {len(orphan_cards_cust)} orphan records")
    print(f"  • Cards -> Accounts FK   : {len(orphan_cards_acc)} orphan records")
    
    # Check Transactions -> Accounts, Cards, Merchants
    orphan_tx_acc = transactions_df[~transactions_df["account_id"].isin(acc_ids)]
    orphan_tx_card = transactions_df[transactions_df["card_id"].notna() & (~transactions_df["card_id"].isin(card_ids))]
    orphan_tx_merch = transactions_df[transactions_df["merchant_id"].notna() & (~transactions_df["merchant_id"].isin(merch_ids))]
    report["referential_integrity"]["Transactions_to_Accounts"] = int(len(orphan_tx_acc))
    report["referential_integrity"]["Transactions_to_Cards"] = int(len(orphan_tx_card))
    report["referential_integrity"]["Transactions_to_Merchants"] = int(len(orphan_tx_merch))
    print(f"  • Transactions -> Accounts FK : {len(orphan_tx_acc)} orphan records")
    print(f"  • Transactions -> Cards FK    : {len(orphan_tx_card)} orphan records")
    print(f"  • Transactions -> Merchants FK: {len(orphan_tx_merch)} orphan records")
    
    # Check Fraud Alerts -> Transactions
    orphan_alerts = fraud_alerts_df[~fraud_alerts_df["transaction_id"].isin(tx_ids)]
    report["referential_integrity"]["FraudAlerts_to_Transactions"] = int(len(orphan_alerts))
    print(f"  • Fraud Alerts -> Transactions FK: {len(orphan_alerts)} orphan records")

    # --- 4. Domain & Range Validation ---
    print("\n[4] Validating Categorical Enums & Numerical Ranges...")
    
    # Check Negative Transaction Amounts
    neg_amounts = int((transactions_df["transaction_amount"] <= 0).sum())
    print(f"  • Negative/Zero Transaction Amounts: {neg_amounts}")
    if neg_amounts > 0:
        report["issues_found"].append(f"{neg_amounts} transactions with amount <= 0")
        
    # Check Negative Account Balances
    neg_balances = int((accounts_df["current_balance"] < 0).sum())
    print(f"  • Negative Account Balances: {neg_balances}")
    
    # Check Valid Enum Values
    for field, valid_values in VALID_DOMAINS.items():
        found_invalid = 0
        if field in customers_df.columns:
            invalid_s = customers_df[~customers_df[field].isin(valid_values)]
            found_invalid += len(invalid_s)
        if field in accounts_df.columns:
            invalid_s = accounts_df[~accounts_df[field].isin(valid_values)]
            found_invalid += len(invalid_s)
        if field in cards_df.columns:
            invalid_s = cards_df[~cards_df[field].isin(valid_values)]
            found_invalid += len(invalid_s)
        if field in merchants_df.columns:
            invalid_s = merchants_df[~merchants_df[field].isin(valid_values)]
            found_invalid += len(invalid_s)
        if field in transactions_df.columns:
            invalid_s = transactions_df[~transactions_df[field].isin(valid_values)]
            found_invalid += len(invalid_s)
        if field in fraud_alerts_df.columns:
            invalid_s = fraud_alerts_df[~fraud_alerts_df[field].isin(valid_values)]
            found_invalid += len(invalid_s)
            
        report["domain_validations"][field] = {
            "invalid_count": int(found_invalid),
            "status": "PASS" if found_invalid == 0 else "FAIL"
        }
        
        if found_invalid > 0:
            issue = f"Found {found_invalid} invalid values for categorical domain '{field}'"
            report["issues_found"].append(issue)
            print(f"  • WARNING: {issue}")
        else:
            print(f"  • Domain '{field}': 100% valid ({', '.join(valid_values[:3])}...)")

    # --- 5. Outlier Detection ---
    print("\n[5] Statistical Outlier Profiling on Transaction Amounts (IQR Method)...")
    q1 = transactions_df["transaction_amount"].quantile(0.25)
    q3 = transactions_df["transaction_amount"].quantile(0.75)
    iqr = q3 - q1
    upper_bound = q3 + 3.0 * iqr # Extreme outlier threshold
    outliers = transactions_df[transactions_df["transaction_amount"] > upper_bound]
    
    report["outliers_summary"] = {
        "Q1_25th_percentile": float(round(q1, 2)),
        "Median_50th_percentile": float(round(transactions_df["transaction_amount"].median(), 2)),
        "Q3_75th_percentile": float(round(q3, 2)),
        "IQR": float(round(iqr, 2)),
        "Upper_Outlier_Threshold": float(round(upper_bound, 2)),
        "Outliers_Count": int(len(outliers)),
        "Outliers_Percentage": float(round(len(outliers) / len(transactions_df) * 100, 2))
    }
    
    print(f"  • Q1 (25%): INR {q1:,.2f} | Median: INR {transactions_df['transaction_amount'].median():,.2f} | Q3 (75%): INR {q3:,.2f}")
    print(f"  • Extreme High-Value Outliers (> INR {upper_bound:,.2f}): {len(outliers):,d} ({len(outliers)/len(transactions_df)*100:.2f}%)")
    print("    (Note: These high-value transactions are vital signatures for High-Risk & Fraud detection)")

    # Calculate overall data quality score
    deductions = len(report["issues_found"]) * 10
    report["data_quality_score"] = max(0.0, 100.0 - deductions)
    
    # Save report
    report_file = os.path.join(REPORTS_DIR, "data_quality_report.json")
    with open(report_file, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=4)
        
    print("\n" + "=" * 60)
    print(f"DATA QUALITY AUDIT COMPLETE — OVERALL SCORE: {report['data_quality_score']}/100")
    print(f"Report saved to: reports/data_quality_report.json")
    print("=" * 60)
    
    return report


if __name__ == "__main__":
    run_data_cleaning_and_validation()
