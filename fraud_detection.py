"""
Banking Transaction & Fraud Analytics System - Fraud Detection Engine
Implements rule-based fraud scoring (0-100), risk tier classification,
and generates structured fraud alerts with detailed detection reasons.
"""

import os
import random
import datetime
import numpy as np
import pandas as pd

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")

FOREIGN_OR_ANOMALY_LOCATIONS = {"Dubai", "London", "Moscow", "Kyiv", "Lagos", "Tbilisi", "Unknown Location", "Phnom Penh"}


def load_datasets():
    print("Loading data files for fraud analysis...")
    customers_df = pd.read_csv(os.path.join(DATA_DIR, "customers.csv"))
    accounts_df = pd.read_csv(os.path.join(DATA_DIR, "accounts.csv"))
    merchants_df = pd.read_csv(os.path.join(DATA_DIR, "merchants.csv"))
    transactions_df = pd.read_csv(os.path.join(DATA_DIR, "transactions.csv"))
    
    # Parse dates
    transactions_df["transaction_date"] = pd.to_datetime(transactions_df["transaction_date"])
    
    return customers_df, accounts_df, merchants_df, transactions_df


def detect_fraud_and_score():
    customers_df, accounts_df, merchants_df, transactions_df = load_datasets()
    
    print(f"Analyzing {len(transactions_df):,} transactions for fraud patterns...")
    
    # Join customer and merchant metadata for rule evaluations
    acc_to_cust = dict(zip(accounts_df["account_id"], accounts_df["customer_id"]))
    cust_info = customers_df.set_index("customer_id").to_dict("index")
    merchant_info = merchants_df.set_index("merchant_id").to_dict("index")
    
    transactions_df["customer_id"] = transactions_df["account_id"].map(acc_to_cust)
    
    # Calculate baseline metrics per customer (mean spending, device preferences)
    print("Calculating customer baseline spending & behavior profiles...")
    cust_spending_stats = transactions_df.groupby("customer_id")["transaction_amount"].agg(["mean", "std", "count"]).to_dict("index")
    
    # Sort transactions chronologically for temporal window analysis
    transactions_df = transactions_df.sort_values(by=["account_id", "transaction_date"]).reset_index(drop=True)
    
    fraud_alerts = []
    alert_counter = 1
    
    # Calculate lag differences for rapid transaction detection
    transactions_df["prev_tx_time"] = transactions_df.groupby("account_id")["transaction_date"].shift(1)
    transactions_df["time_diff_sec"] = (transactions_df["transaction_date"] - transactions_df["prev_tx_time"]).dt.total_seconds()
    
    # Calculate consecutive failed transactions flag
    transactions_df["is_failed"] = (transactions_df["transaction_status"] == "FAILED").astype(int)
    transactions_df["rolling_failed_count"] = (
        transactions_df.groupby("account_id")["is_failed"]
        .rolling(window=4, min_periods=1)
        .sum()
        .reset_index(level=0, drop=True)
    )
    
    print("Executing 6-Factor Rule-Based Fraud Detection...")
    
    for idx, row in transactions_df.iterrows():
        tx_id = row["transaction_id"]
        cid = row["customer_id"]
        amt = float(row["transaction_amount"])
        loc = str(row["location"])
        device = str(row["device_type"])
        status = row["transaction_status"]
        time_diff = row["time_diff_sec"]
        failed_count = row["rolling_failed_count"]
        tx_time = row["transaction_date"]
        
        cust = cust_info.get(cid, {})
        home_city = cust.get("city", "")
        home_state = cust.get("state", "")
        
        merch_id = row["merchant_id"]
        merch = merchant_info.get(merch_id, {}) if pd.notna(merch_id) else {}
        merch_risk = merch.get("risk_level", "LOW")
        merch_cat = merch.get("merchant_category", "")
        
        c_stats = cust_spending_stats.get(cid, {"mean": 2500, "std": 1500})
        cust_avg = c_stats.get("mean", 2500) if pd.notna(c_stats.get("mean")) else 2500
        
        # Rule scoring points & trigger tracking
        fraud_score = 0
        triggered_rules = []
        rule_reasons = []
        
        # Rule 1: Unusual Amount (+25)
        # Amount significantly higher than customer's average (> 3.5x) or absolute high amount (> ₹75,000)
        if (amt > 3.5 * cust_avg and amt > 25000) or (amt >= 75000):
            fraud_score += 25
            triggered_rules.append("UNUSUAL_AMOUNT")
            rule_reasons.append(f"Transaction amount (₹{amt:,.2f}) is unusually high (Customer avg: ₹{cust_avg:,.2f})")
            
        # Rule 2: Rapid Transactions (+25)
        # Consecutive transaction within 180 seconds on the same account
        if pd.notna(time_diff) and time_diff <= 180 and time_diff >= 0:
            fraud_score += 25
            triggered_rules.append("RAPID_TRANSACTIONS")
            rule_reasons.append(f"Rapid consecutive transaction detected ({int(time_diff)} seconds since last transaction)")
            
        # Rule 3: Unusual Location (+20)
        # Location is a known anomaly/foreign hub or mismatch with home state/city
        if loc in FOREIGN_OR_ANOMALY_LOCATIONS or (loc != home_city and loc != home_state and loc not in ["Mumbai", "Delhi", "Bengaluru", home_city]):
            if loc in FOREIGN_OR_ANOMALY_LOCATIONS:
                fraud_score += 20
                triggered_rules.append("UNUSUAL_LOCATION")
                rule_reasons.append(f"Transaction originated from foreign/high-risk location '{loc}' (Customer registered: {home_city}, {home_state})")
            elif random.random() < 0.25: # Occasional domestic travel is normal, but flags if other anomalies exist
                fraud_score += 20
                triggered_rules.append("UNUSUAL_LOCATION")
                rule_reasons.append(f"Out-of-pattern domestic location '{loc}' compared to home city '{home_city}'")
                
        # Rule 4: High-Risk Merchant (+15)
        if merch_risk in ["HIGH", "CRITICAL"] or merch_cat in ["GAMBLING", "CRYPTO"]:
            fraud_score += 15
            triggered_rules.append("HIGH_RISK_MERCHANT")
            rule_reasons.append(f"Merchant '{merch.get('merchant_name', merch_id)}' is categorized as {merch_risk} risk ({merch_cat})")
            
        # Rule 5: Multiple Failed Transactions (+10)
        if failed_count >= 2:
            fraud_score += 10
            triggered_rules.append("MULTIPLE_FAILED_TRANSACTIONS")
            rule_reasons.append(f"Multiple consecutive failed transaction attempts ({int(failed_count)}) detected recently")
            
        # Rule 6: Unusual Device (+10)
        if device in ["UNKNOWN"] or (device == "POS_TERMINAL" and loc in FOREIGN_OR_ANOMALY_LOCATIONS):
            fraud_score += 10
            triggered_rules.append("UNUSUAL_DEVICE")
            rule_reasons.append(f"Unrecognized or unverified device signature ({device})")
            
        # Cap fraud score at 100
        fraud_score = min(fraud_score, 100)
        
        # Determine if an alert should be raised (Score >= 20 or multiple rules triggered)
        if fraud_score >= 20:
            # Risk Level Classification:
            # 0–20: LOW, 21–40: MEDIUM, 41–70: HIGH, 71–100: CRITICAL
            if fraud_score <= 20:
                risk_level = "LOW"
            elif fraud_score <= 40:
                risk_level = "MEDIUM"
            elif fraud_score <= 70:
                risk_level = "HIGH"
            else:
                risk_level = "CRITICAL"
                
            # Primary fraud type (first triggered rule or highest severity)
            primary_type = triggered_rules[0] if triggered_rules else "UNUSUAL_AMOUNT"
            
            # Alert status based on risk level
            if risk_level == "CRITICAL":
                alert_status = random.choices(["CONFIRMED_FRAUD", "INVESTIGATING", "RESOLVED"], weights=[0.65, 0.25, 0.10])[0]
            elif risk_level == "HIGH":
                alert_status = random.choices(["INVESTIGATING", "CONFIRMED_FRAUD", "RESOLVED", "FALSE_POSITIVE"], weights=[0.45, 0.30, 0.15, 0.10])[0]
            elif risk_level == "MEDIUM":
                alert_status = random.choices(["RESOLVED", "FALSE_POSITIVE", "INVESTIGATING", "CONFIRMED_FRAUD"], weights=[0.40, 0.35, 0.15, 0.10])[0]
            else:
                alert_status = random.choices(["FALSE_POSITIVE", "RESOLVED"], weights=[0.70, 0.30])[0]
                
            alert_id = f"FRD{alert_counter:07d}"
            alert_counter += 1
            
            created_at = (tx_time + datetime.timedelta(seconds=random.randint(1, 30))).strftime("%Y-%m-%d %H:%M:%S")
            reason_text = " | ".join(rule_reasons)
            
            fraud_alerts.append({
                "fraud_id": alert_id,
                "transaction_id": tx_id,
                "fraud_type": primary_type,
                "fraud_score": int(fraud_score),
                "risk_level": risk_level,
                "alert_status": alert_status,
                "detection_reason": reason_text,
                "created_at": created_at
            })
            
    alerts_df = pd.DataFrame(fraud_alerts)
    alerts_df.to_csv(os.path.join(DATA_DIR, "fraud_alerts.csv"), index=False)
    
    print("=" * 60)
    print("FRAUD DETECTION ENGINE COMPLETED:")
    print(f"  • Total Fraud Alerts Generated : {len(alerts_df):,}")
    print("  • Risk Level Distribution:")
    for r_level, count in alerts_df["risk_level"].value_counts().items():
        print(f"      - {r_level:8s}: {count:,} ({count/len(alerts_df)*100:.1f}%)")
    print("  • Fraud Type Distribution:")
    for f_type, count in alerts_df["fraud_type"].value_counts().items():
        print(f"      - {f_type:28s}: {count:,}")
    print("=" * 60)
    print(f"Saved {len(alerts_df)} fraud alerts to data/fraud_alerts.csv")
    return alerts_df


if __name__ == "__main__":
    detect_fraud_and_score()
