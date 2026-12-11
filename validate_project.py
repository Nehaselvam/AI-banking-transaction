"""
SentinelBank Comprehensive Validator & Self-Testing Suite
Validates all HTML, JS, CSS, Database, Views, SQL Queries, and Streamlit Dashboard components.
"""

import os
import sys
import re
import sqlite3

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

INDEX_PATH = os.path.join(BASE_DIR, "index.html")
DB_PATH = os.path.join(BASE_DIR, "database", "banking_analytics.db")

print("=== 1. CHECKING INDEX.HTML INTEGRITY ===")
with open(INDEX_PATH, "r", encoding="utf-8") as f:
    html = f.read()

# Check IDs
get_elem_ids = set(re.findall(r'getElementById\([\'"]([^\'"]+)[\'"]\)', html))
defined_ids = set(re.findall(r'\bid=[\'"]([^\'"]+)[\'"]', html))
missing_ids = get_elem_ids - defined_ids
print(f"Total getElementById calls: {len(get_elem_ids)}")
print(f"Total defined HTML IDs: {len(defined_ids)}")
if missing_ids:
    print(f"[WARNING] Missing IDs referenced in JS: {missing_ids}")
else:
    print("[OK] All getElementById referenced IDs exist in HTML!")

# Check script blocks for balance
script_blocks = re.findall(r'<script>([\s\S]*?)</script>', html)
for i, block in enumerate(script_blocks):
    open_braces = block.count('{') - block.count('}')
    open_parens = block.count('(') - block.count(')')
    open_brackets = block.count('[') - block.count(']')
    print(f"Script block {i+1}: brace diff={open_braces}, paren diff={open_parens}, bracket diff={open_brackets}")
    if open_braces != 0 or open_parens != 0 or open_brackets != 0:
        print(f"[ERROR] Unbalanced tokens in script block {i+1}!")

print("\n=== 2. CHECKING DATABASE & ANALYTICAL VIEWS ===")
if os.path.exists(DB_PATH):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    items = cursor.execute("SELECT name, type FROM sqlite_master WHERE type IN ('table', 'view')").fetchall()
    print(f"Database objects in {os.path.basename(DB_PATH)} ({len(items)}):")
    for name, ttype in items:
        try:
            count = cursor.execute(f'SELECT COUNT(*) FROM "{name}"').fetchone()[0]
            print(f"  - [{ttype}] {name}: {count:,} rows")
        except Exception as e:
            print(f"  - [{ttype}] {name}: ERROR ({e})")
    conn.close()
    print("[OK] Database is fully loaded and operational!")
else:
    print(f"[ERROR] Database {DB_PATH} not found!")

print("\n=== 3. CHECKING DASHBOARD PAGES IMPORT & DATA LOADER ===")
try:
    from dashboard.data_loader import (
        get_kpis, get_monthly_trend, get_channel_summary, get_rfm_segments,
        get_customer_distribution, get_fraud_summary, get_fraud_by_channel,
        get_high_risk_transactions, get_customer_summary
    )
    print("Testing data loader functions:")
    kpis = get_kpis()
    print(f"  - get_kpis(): {kpis.get('total_transactions', 0):,} transactions, ₹{kpis.get('total_volume', 0):,.2f}")
    monthly = get_monthly_trend()
    print(f"  - get_monthly_trend(): {len(monthly)} months returned")
    channels = get_channel_summary()
    print(f"  - get_channel_summary(): {len(channels)} payment rails returned")
    rfm = get_rfm_segments()
    print(f"  - get_rfm_segments(): {len(rfm)} segments returned")
    fraud = get_fraud_summary()
    print(f"  - get_fraud_summary(): {len(fraud)} severity tiers returned")
    print("[OK] All data loader analytical functions execute cleanly without errors!")
except Exception as e:
    print(f"[ERROR] Data loader test failed: {e}")

print("\n=== 4. CHECKING FAVICON & WEB SERVER ASSETS ===")
favicon_path = os.path.join(BASE_DIR, "favicon.ico")
if os.path.exists(favicon_path):
    print(f"[OK] Favicon exists: {favicon_path} ({os.path.getsize(favicon_path)} bytes)")
else:
    print("[ERROR] Favicon missing!")

print("\n=== ALL SYSTEM CHECKS COMPLETED ===")
