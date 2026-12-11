"""
Banking Transaction & Fraud Analytics System - Web Dashboard Data Exporter
Extracts aggregated analytics from database tables and views to hydrate index.html
with accurate, real-world metrics from the 104,559 transaction dataset.
"""

import os
import sys
import json
import numpy as np
import pandas as pd

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if BASE_DIR not in sys.path:
    sys.path.append(BASE_DIR)

from database.db_manager import get_engine, execute_query
DATA_DIR = os.path.join(BASE_DIR, "data")


def generate_web_payload():
    print("Exporting database metrics for index.html UI...")
    
    # 1. Macro KPIs
    kpi_df = execute_query("""
    SELECT 
        COUNT(t.transaction_id) AS total_transactions,
        SUM(t.transaction_amount) AS total_volume,
        ROUND(AVG(t.transaction_amount), 2) AS avg_ticket,
        COUNT(CASE WHEN t.transaction_status = 'SUCCESS' THEN 1 END) AS success_count,
        COUNT(CASE WHEN t.transaction_status = 'FAILED' THEN 1 END) AS failed_count,
        COUNT(CASE WHEN t.transaction_status = 'PENDING' THEN 1 END) AS pending_count
    FROM transactions t;
    """)
    
    cust_count = execute_query("SELECT COUNT(*) AS c FROM customers;").iloc[0]["c"]
    acc_count = execute_query("SELECT COUNT(*) AS c FROM accounts;").iloc[0]["c"]
    card_count = execute_query("SELECT COUNT(*) AS c FROM cards;").iloc[0]["c"]
    merch_count = execute_query("SELECT COUNT(*) AS c FROM merchants;").iloc[0]["c"]
    fraud_count = execute_query("SELECT COUNT(*) AS c FROM fraud_alerts;").iloc[0]["c"]
    
    total_tx = int(kpi_df.iloc[0]["total_transactions"])
    total_vol = float(kpi_df.iloc[0]["total_volume"])
    success_count = int(kpi_df.iloc[0]["success_count"])
    failed_count = int(kpi_df.iloc[0]["failed_count"])
    pending_count = int(kpi_df.iloc[0]["pending_count"])
    
    # 2. Monthly Trend
    monthly_df = execute_query("""
    SELECT 
        SUBSTR(t.transaction_date, 1, 7) AS month,
        COUNT(t.transaction_id) AS volume,
        ROUND(SUM(t.transaction_amount) / 10000000.0, 2) AS cr,
        ROUND(COUNT(fa.fraud_id) * 100.0 / COUNT(t.transaction_id), 1) AS fraud_rate
    FROM transactions t
    LEFT JOIN fraud_alerts fa ON t.transaction_id = fa.transaction_id
    GROUP BY SUBSTR(t.transaction_date, 1, 7)
    ORDER BY month ASC;
    """)
    
    # 3. Payment Rails Breakdown
    rails_df = execute_query("""
    SELECT 
        t.payment_method AS rail,
        COUNT(t.transaction_id) AS vol,
        ROUND(SUM(t.transaction_amount), 2) AS val,
        ROUND(AVG(t.transaction_amount), 2) AS avg_amt,
        ROUND(COUNT(CASE WHEN t.transaction_status = 'SUCCESS' THEN 1 END) * 100.0 / COUNT(t.transaction_id), 1) AS sr,
        ROUND(COUNT(t.transaction_id) * 100.0 / (SELECT COUNT(*) FROM transactions), 1) AS share
    FROM transactions t
    GROUP BY t.payment_method
    ORDER BY vol DESC;
    """)
    
    # 4. Top 10 Customers
    top_cust_df = execute_query("""
    SELECT 
        c.customer_id AS id,
        c.first_name || ' ' || c.last_name AS name,
        c.city,
        c.state,
        c.income,
        ROUND(SUM(t.transaction_amount), 2) AS spend,
        COUNT(t.transaction_id) AS txns,
        COALESCE(MAX(fa.fraud_score), 0) AS risk,
        ROUND(AVG(a.current_balance), 2) AS bal
    FROM customers c
    JOIN accounts a ON c.customer_id = a.customer_id
    JOIN transactions t ON a.account_id = t.account_id
    LEFT JOIN fraud_alerts fa ON t.transaction_id = fa.transaction_id
    GROUP BY c.customer_id, c.first_name, c.last_name, c.city, c.state, c.income
    ORDER BY spend DESC
    LIMIT 60;
    """)
    
    # 5. Top 10 Merchants
    top_merch_df = execute_query("""
    SELECT 
        m.merchant_id AS id,
        m.merchant_name AS n,
        m.merchant_category AS cat,
        m.city,
        m.risk_level AS meta,
        ROUND(SUM(t.transaction_amount), 2) AS v,
        COUNT(t.transaction_id) AS count
    FROM merchants m
    JOIN transactions t ON m.merchant_id = t.merchant_id
    GROUP BY m.merchant_id, m.merchant_name, m.merchant_category, m.city, m.risk_level
    ORDER BY v DESC
    LIMIT 10;
    """)
    
    # 6. Fraud Rule Breakdown
    rules_df = execute_query("""
    SELECT 
        fa.fraud_type AS r,
        COUNT(fa.fraud_id) AS hits,
        ROUND(AVG(fa.fraud_score), 0) AS w
    FROM fraud_alerts fa
    GROUP BY fa.fraud_type
    ORDER BY hits DESC;
    """)
    
    # 7. Geographic Fraud Hotspots
    hotspots_df = execute_query("""
    SELECT 
        t.location AS city,
        COUNT(fa.fraud_id) AS cases,
        ROUND(SUM(t.transaction_amount), 2) AS amt,
        CASE 
            WHEN COUNT(fa.fraud_id) >= 1000 THEN 'Critical'
            WHEN COUNT(fa.fraud_id) >= 500 THEN 'High'
            ELSE 'Medium'
        END AS t
    FROM transactions t
    JOIN fraud_alerts fa ON t.transaction_id = fa.transaction_id
    GROUP BY t.location
    ORDER BY cases DESC
    LIMIT 10;
    """)
    
    # 8. Sample Transactions for Live Feed & Queue
    sample_tx_df = execute_query("""
    SELECT 
        t.transaction_id AS id,
        c.first_name || ' ' || c.last_name AS cust,
        COALESCE(m.merchant_name, 'Direct Transfer') AS merch,
        t.location AS city,
        t.payment_method AS rail,
        t.transaction_amount AS amt,
        t.transaction_status AS status,
        COALESCE(fa.fraud_score, 12) AS score,
        SUBSTR(t.transaction_date, 12, 5) AS time,
        COALESCE(fa.detection_reason, 'Normal behavioural baseline match (0)') AS reasons
    FROM transactions t
    JOIN accounts a ON t.account_id = a.account_id
    JOIN customers c ON a.customer_id = c.customer_id
    LEFT JOIN merchants m ON t.merchant_id = m.merchant_id
    LEFT JOIN fraud_alerts fa ON t.transaction_id = fa.transaction_id
    ORDER BY t.transaction_date DESC
    LIMIT 200;
    """)
    
    payload = {
        "kpis": {
            "total_customers": cust_count,
            "total_accounts": acc_count,
            "total_cards": card_count,
            "total_merchants": merch_count,
            "total_transactions": total_tx,
            "gross_volume_inr": total_vol,
            "success_rate": round(success_count / total_tx * 100, 1),
            "failure_rate": round(failed_count / total_tx * 100, 1),
            "fraud_incidents": fraud_count,
            "fraud_rate": round(fraud_count / total_tx * 100, 1)
        },
        "months": monthly_df.to_dict("records"),
        "rails": rails_df.to_dict("records"),
        "customers": top_cust_df.to_dict("records"),
        "merchants": top_merch_df.to_dict("records"),
        "rules": rules_df.to_dict("records"),
        "hotspots": hotspots_df.to_dict("records"),
        "transactions": sample_tx_df.to_dict("records")
    }
    
    def np_encoder(o):
        if isinstance(o, (np.integer, int)):
            return int(o)
        elif isinstance(o, (np.floating, float)):
            return float(o)
        elif isinstance(o, np.ndarray):
            return o.tolist()
        return str(o)

    out_file = os.path.join(DATA_DIR, "dashboard_data.json")
    with open(out_file, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2, default=np_encoder)
        
    print(f"Exported dashboard data to {out_file}")
    return payload


if __name__ == "__main__":
    generate_web_payload()
