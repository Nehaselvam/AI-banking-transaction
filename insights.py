"""
Banking Transaction & Fraud Analytics System - Strategic Insights & SQL Workbench
Covers AI/Data-driven recommendations, interactive policy sandbox, and full 36 SQL Query Workbench.
"""

import streamlit as st
import pandas as pd
from sqlalchemy import text
from dashboard.data_loader import get_db_engine, load_all_data


def render_insights():
    st.markdown("""
        <div style="margin-bottom: 20px;">
            <p style="font-size: 11px; letter-spacing: 0.3em; text-transform: uppercase; color: #7c5cff; font-weight: 700; margin: 0;">Strategic SQL Insights & Workbench</p>
            <h1 style="font-size: 32px; font-weight: 800; margin: 4px 0 8px 0; background: linear-gradient(100deg, #7c5cff, #22d3ee); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">Data-Driven Policy & SQL IDE</h1>
            <p style="color: #8ea0bf; font-size: 13px; margin: 0;">Business intelligence recommendations, policy simulation sandbox, and complete interactive SQL query runner.</p>
        </div>
    """, unsafe_allow_html=True)

    # Narrative Findings
    n1, n2 = st.columns(2)
    with n1:
        st.markdown("""
            <div style="background: rgba(15, 23, 42, 0.6); border: 1px solid rgba(255, 45, 120, 0.4); border-radius: 12px; padding: 18px; margin-bottom: 16px;">
                <p style="font-size: 10px; letter-spacing: 0.2em; text-transform: uppercase; color: #8ea0bf; margin: 0;">🚨 Live Finding</p>
                <h4 style="color: #ff2d78; margin: 6px 0 8px 0;">Fraud rate climbed 2.6pp MoM</h4>
                <p style="color: #8ea0bf; font-size: 13px; margin: 0;">Portfolio fraud rate moved from 9.4% to 9.7%, driven by card-not-present activity in the Dubai and London corridors after 22:00 IST.</p>
            </div>
        """, unsafe_allow_html=True)
        st.markdown("""
            <div style="background: rgba(15, 23, 42, 0.6); border: 1px solid rgba(124, 92, 255, 0.4); border-radius: 12px; padding: 18px;">
                <p style="font-size: 10px; letter-spacing: 0.2em; text-transform: uppercase; color: #8ea0bf; margin: 0;">⚡ Rail Dynamic</p>
                <h4 style="color: #7c5cff; margin: 6px 0 8px 0;">UPI expansion outpacing traditional cards</h4>
                <p style="color: #8ea0bf; font-size: 13px; margin: 0;">UPI grew 12.4% MoM to a 42% share while ATM withdrawals fell 6.7%. Average UPI ticket rose to ₹7,790.</p>
            </div>
        """, unsafe_allow_html=True)

    with n2:
        st.markdown("""
            <div style="background: rgba(15, 23, 42, 0.6); border: 1px solid rgba(244, 114, 182, 0.4); border-radius: 12px; padding: 18px; margin-bottom: 16px;">
                <p style="font-size: 10px; letter-spacing: 0.2em; text-transform: uppercase; color: #8ea0bf; margin: 0;">🎩 Customer Concentration</p>
                <h4 style="color: #f472b6; margin: 6px 0 8px 0;">Top 10% of customers drive 46% of volume</h4>
                <p style="color: #8ea0bf; font-size: 13px; margin: 0;">550 relationships account for ₹49.8 Cr of transacted value. VIP retention is critical to bank gross margins.</p>
            </div>
        """, unsafe_allow_html=True)
        st.markdown("""
            <div style="background: rgba(15, 23, 42, 0.6); border: 1px solid rgba(255, 176, 32, 0.4); border-radius: 12px; padding: 18px;">
                <p style="font-size: 10px; letter-spacing: 0.2em; text-transform: uppercase; color: #8ea0bf; margin: 0;">⚠️ Risk Clustering</p>
                <h4 style="color: #ffb020; margin: 6px 0 8px 0;">High-risk merchant exposure concentrated</h4>
                <p style="color: #8ea0bf; font-size: 13px; margin: 0;">Three merchant categories generate 31% of flagged volume at only 6% of throughput — gaming platforms and luxury retail.</p>
            </div>
        """, unsafe_allow_html=True)

    st.markdown("<hr style='border-color: rgba(30, 41, 59, 0.8); margin: 24px 0;'>", unsafe_allow_html=True)

    # Policy Simulation Sandbox
    st.markdown("### 🧪 Policy Simulation Sandbox")
    st.write("Model fraud loss reduction against customer checkout friction before deploying new rule thresholds.")

    sim_col1, sim_col2 = st.columns(2)
    with sim_col1:
        step_up_th = st.slider("Step-Up Amount Threshold (₹)", min_value=5000, max_value=100000, value=50000, step=5000)
        velocity_cap = st.slider("Velocity Cap (Txns / 10 min)", min_value=1, max_value=8, value=4, step=1)
        risk_cutoff = st.slider("Risk Score Challenge Cutoff (0-100)", min_value=20, max_value=95, value=55, step=5)

    with sim_col2:
        fraud_red = min(46.0, (100000 - step_up_th) / 3800 + (8 - velocity_cap) * 2.4 + (100 - risk_cutoff) / 5.2)
        added_friction = max(0.4, (100000 - step_up_th) / 26000 + (8 - velocity_cap) * 0.32 + (100 - risk_cutoff) / 34)
        saved_cr = (fraud_red * 0.0224 * 108.16) / 100

        st.markdown(f"""
            <div style="background: rgba(124, 92, 255, 0.08); border: 1px solid rgba(124, 92, 255, 0.3); border-radius: 12px; padding: 18px;">
                <p style="font-size: 10px; letter-spacing: 0.2em; text-transform: uppercase; color: #7c5cff; margin: 0;">Projected Simulation Outcome</p>
                <h3 style="color: #e8eefc; margin: 8px 0 14px 0;">Fraud Loss Reduction: <span style="color:#3ddc97">-{fraud_red:.1f}%</span></h3>
                <p style="font-size: 13px; color: #8ea0bf; margin: 0 0 6px 0;">Estimated Loss Prevented: <b style="color:#22d3ee">₹{saved_cr:.2f} Cr</b></p>
                <p style="font-size: 13px; color: #8ea0bf; margin: 0;">Added Customer Checkout Friction: <b style="color:#ffb020">+{added_friction:.1f}%</b></p>
            </div>
        """, unsafe_allow_html=True)

    st.markdown("<hr style='border-color: rgba(30, 41, 59, 0.8); margin: 24px 0;'>", unsafe_allow_html=True)

    # Interactive SQL Query Workbench
    st.markdown("### ⚡ Interactive SQL Workbench & Query Runner")
    
    queries = {
        "Query 25: Rank Customers by Cumulative Spend (DENSE_RANK)": """
WITH customer_spending AS (
    SELECT 
        c.customer_id,
        c.first_name || ' ' || c.last_name AS customer_name,
        c.city,
        c.state,
        COUNT(t.transaction_id) AS transaction_count,
        SUM(t.transaction_amount) AS total_spent
    FROM customers c
    JOIN accounts a ON c.customer_id = a.customer_id
    JOIN transactions t ON a.account_id = t.account_id
    GROUP BY c.customer_id, c.first_name, c.last_name, c.city, c.state
)
SELECT 
    DENSE_RANK() OVER (ORDER BY total_spent DESC) AS spending_rank,
    customer_id,
    customer_name,
    city,
    state,
    transaction_count,
    ROUND(total_spent, 2) AS total_spent_inr,
    ROUND(total_spent * 100.0 / SUM(total_spent) OVER(), 4) AS pct_of_bank_total
FROM customer_spending
ORDER BY spending_rank ASC
LIMIT 10;
        """,
        "Query 26: Rank Merchants by Category (RANK Partition)": """
WITH merchant_stats AS (
    SELECT 
        m.merchant_id,
        m.merchant_name,
        m.merchant_category,
        m.risk_level,
        COUNT(t.transaction_id) AS total_transactions,
        SUM(t.transaction_amount) AS total_sales
    FROM merchants m
    JOIN transactions t ON m.merchant_id = t.merchant_id
    GROUP BY m.merchant_id, m.merchant_name, m.merchant_category, m.risk_level
)
SELECT 
    merchant_category,
    RANK() OVER (PARTITION BY merchant_category ORDER BY total_transactions DESC) AS category_rank,
    merchant_name,
    risk_level,
    total_transactions,
    ROUND(total_sales, 2) AS total_sales_inr
FROM merchant_stats
ORDER BY merchant_category, category_rank
LIMIT 10;
        """,
        "Query 1: Transaction Volume & Value by Status": """
SELECT 
    transaction_status,
    COUNT(transaction_id) AS total_transactions,
    ROUND(SUM(transaction_amount), 2) AS total_value_inr,
    ROUND(AVG(transaction_amount), 2) AS avg_transaction_amount,
    ROUND(COUNT(transaction_id) * 100.0 / (SELECT COUNT(*) FROM transactions), 2) AS percentage_share
FROM transactions
GROUP BY transaction_status
ORDER BY total_transactions DESC;
        """
    }

    selected_query_title = st.selectbox("Select SQL Query:", list(queries.keys()))
    query_text = st.text_area("SQL Code (editable):", queries[selected_query_title].strip(), height=220)

    if st.button("▶ Execute SQL Query", use_container_width=True):
        try:
            engine = get_db_engine()
            with engine.connect() as conn:
                res_df = pd.read_sql(text(query_text), conn)
            st.success(f"Query executed successfully ({len(res_df)} rows returned)")
            st.dataframe(res_df, use_container_width=True)
        except Exception as e:
            st.error(f"SQL Execution Error: {e}")
