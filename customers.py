"""
Banking Transaction & Fraud Analytics System - Customer Analytics Page
Covers RFM customer segmentation, income-to-spend elasticity, and 360-degree customer dossier lookup.
"""

import streamlit as st
import pandas as pd
import plotly.express as px
from dashboard.data_loader import load_all_data


def render_customers():
    st.markdown("""
        <div style="margin-bottom: 20px;">
            <p style="font-size: 11px; letter-spacing: 0.3em; text-transform: uppercase; color: #7c5cff; font-weight: 700; margin: 0;">Customer Value Matrix</p>
            <h1 style="font-size: 32px; font-weight: 800; margin: 4px 0 8px 0; background: linear-gradient(100deg, #7c5cff, #22d3ee); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">Lifetime Value Intelligence</h1>
            <p style="color: #8ea0bf; font-size: 13px; margin: 0;">Segment concentration, income-to-spend elasticity and VIP forensics across the retail book.</p>
        </div>
    """, unsafe_allow_html=True)

    df = load_all_data()

    # Customer level aggregates
    cust_agg = df.groupby(["customer_id", "customer_name", "customer_city", "customer_state", "customer_segment"]).agg(
        income=("income", "first"),
        total_spend=("transaction_amount", "sum"),
        tx_count=("transaction_id", "count"),
        fraud_count=("is_fraud", "sum"),
        current_balance=("current_balance", "first")
    ).reset_index()

    # Segment Cards
    seg_summary = cust_agg.groupby("customer_segment").agg(
        cust_count=("customer_id", "count"),
        total_spend=("total_spend", "sum"),
        avg_spend=("total_spend", "mean")
    ).reset_index()

    seg_order = ["VIP", "High Value", "Medium Value", "Low Value"]
    seg_colors = {"VIP": "#f472b6", "High Value": "#7c5cff", "Medium Value": "#22d3ee", "Low Value": "#64748b"}

    c1, c2, c3, c4 = st.columns(4)
    cols = [c1, c2, c3, c4]

    for idx, s_name in enumerate(seg_order):
        match = seg_summary[seg_summary["customer_segment"] == s_name]
        with cols[idx]:
            if not match.empty:
                c_cnt = match["cust_count"].values[0]
                s_tot = match["total_spend"].values[0] / 1e7
                crit_col = seg_colors.get(s_name, "#7c5cff")
                st.markdown(f"""
                    <div style="background: rgba(15, 23, 42, 0.6); border: 1px solid rgba(30, 41, 59, 0.9); border-radius: 12px; padding: 14px;">
                        <span style="color: {crit_col}; font-weight: 700; font-size: 13px;">● {s_name}</span>
                        <h3 style="color: {crit_col}; margin: 8px 0 2px 0;">{c_cnt:,}</h3>
                        <p style="font-size: 11px; color: #8ea0bf; margin: 0;">customers · ₹{s_tot:.2f} Cr spend</p>
                    </div>
                """, unsafe_allow_html=True)

    st.markdown("<hr style='border-color: rgba(30, 41, 59, 0.8); margin: 24px 0;'>", unsafe_allow_html=True)

    # Segment Donut & Value Bars
    col_donut, col_bars = st.columns([1, 1])
    with col_donut:
        st.markdown("### 🍩 Customer Segment Mix")
        fig_seg_pie = px.pie(
            seg_summary,
            values="cust_count",
            names="customer_segment",
            hole=0.6,
            color="customer_segment",
            color_discrete_map=seg_colors
        )
        fig_seg_pie.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(15, 23, 42, 0.6)",
            plot_bgcolor="rgba(9, 14, 26, 0.6)",
            height=300,
            margin=dict(l=10, r=10, t=10, b=10)
        )
        st.plotly_chart(fig_seg_pie, use_container_width=True)

    with col_bars:
        st.markdown("### 📊 Value Contribution by Segment")
        fig_seg_bar = px.bar(
            seg_summary,
            x="customer_segment",
            y="total_spend",
            labels={"customer_segment": "Segment", "total_spend": "Total Spend (INR)"},
            color="customer_segment",
            color_discrete_map=seg_colors
        )
        fig_seg_bar.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(15, 23, 42, 0.6)",
            plot_bgcolor="rgba(9, 14, 26, 0.6)",
            height=300,
            margin=dict(l=20, r=20, t=10, b=20)
        )
        st.plotly_chart(fig_seg_bar, use_container_width=True)

    # Income vs Spend Elasticity Scatter Plot
    st.markdown("### 🔵 Income vs Lifetime Spend Elasticity")
    sample_cust = cust_agg.sample(min(800, len(cust_agg)), random_state=42)
    fig_scatter = px.scatter(
        sample_cust,
        x="income",
        y="total_spend",
        size="tx_count",
        color="customer_segment",
        hover_data=["customer_name", "customer_city", "current_balance"],
        labels={"income": "Annual Income (INR)", "total_spend": "Lifetime Spend (INR)", "customer_segment": "Segment"},
        color_discrete_map=seg_colors
    )
    fig_scatter.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(15, 23, 42, 0.6)",
        plot_bgcolor="rgba(9, 14, 26, 0.6)",
        height=380,
        margin=dict(l=40, r=40, t=10, b=30)
    )
    st.plotly_chart(fig_scatter, use_container_width=True)

    # Customer 360 Lookup Dossier
    st.markdown("### 👤 Customer 360° Profile Lookup")
    cust_options = cust_agg["customer_id"] + " - " + cust_agg["customer_name"]
    selected_option = st.selectbox("Select Customer to inspect:", cust_options.head(100))

    if selected_option:
        sel_id = selected_option.split(" - ")[0]
        c_record = cust_agg[cust_agg["customer_id"] == sel_id].iloc[0]
        
        d1, d2, d3, d4 = st.columns(4)
        d1.metric("Customer ID", c_record["customer_id"])
        d2.metric("Segment", c_record["customer_segment"])
        d3.metric("Lifetime Spend", f"₹{c_record['total_spend']:,.2f}")
        d4.metric("Annual Income", f"₹{c_record['income']:,.2f}")

        # Linked recent transactions
        c_txns = df[df["customer_id"] == sel_id].sort_values("transaction_date", ascending=False)
        st.markdown("#### Recent Transactions for " + c_record["customer_name"])
        st.dataframe(
            c_txns[["transaction_id", "merchant_name", "payment_method", "transaction_amount", "transaction_status", "is_fraud"]].head(10),
            use_container_width=True,
            hide_index=True
        )
