"""
Banking Transaction & Fraud Analytics System - Transaction Velocity Page
Covers Payment rail throughput, temporal heatmap, Top 10 customers/merchants, and interactive ledger.
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from dashboard.data_loader import load_all_data


def render_transactions():
    st.markdown("""
        <div style="margin-bottom: 20px;">
            <p style="font-size: 11px; letter-spacing: 0.3em; text-transform: uppercase; color: #7c5cff; font-weight: 700; margin: 0;">Transaction Velocity Hub</p>
            <h1 style="font-size: 32px; font-weight: 800; margin: 4px 0 8px 0; background: linear-gradient(100deg, #7c5cff, #22d3ee); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">Rail Throughput & Live Ledger</h1>
            <p style="color: #8ea0bf; font-size: 13px; margin: 0;">Channel performance, temporal velocity patterns and a high-performance transaction ledger.</p>
        </div>
    """, unsafe_allow_html=True)

    df = load_all_data()

    # Rail throughput metrics (5 rails)
    rails_summary = df.groupby("payment_method").agg(
        volume=("transaction_id", "count"),
        total_val=("transaction_amount", "sum"),
        avg_ticket=("transaction_amount", "mean"),
        success_count=("transaction_status", lambda s: (s == "SUCCESS").sum())
    ).reset_index()
    rails_summary["share"] = (rails_summary["volume"] / len(df)) * 100
    rails_summary["success_rate"] = (rails_summary["success_count"] / rails_summary["volume"]) * 100

    cols = st.columns(len(rails_summary))
    color_palette = ["#7c5cff", "#22d3ee", "#f472b6", "#ffb020", "#3ddc97"]

    for idx, (_, row) in enumerate(rails_summary.iterrows()):
        with cols[idx % len(cols)]:
            col_code = color_palette[idx % len(color_palette)]
            val_cr = row["total_val"] / 1e7
            st.markdown(f"""
                <div style="background: rgba(15, 23, 42, 0.6); border: 1px solid rgba(30, 41, 59, 0.9); border-radius: 12px; padding: 14px;">
                    <div style="display: flex; justify-content: space-between; align-items: center;">
                        <b style="font-size: 13px; color: #e8eefc;">{row['payment_method']}</b>
                        <span style="background: rgba(124, 92, 255, 0.2); color: {col_code}; font-size: 11px; padding: 2px 6px; border-radius: 99px; font-weight: 700;">{row['share']:.1f}%</span>
                    </div>
                    <h3 style="color: {col_code}; margin: 8px 0 2px 0;">₹{val_cr:.2f} Cr</h3>
                    <p style="font-size: 11px; color: #8ea0bf; margin: 0;">{row['volume']:,} txns · avg ₹{row['avg_ticket']:,.0f}</p>
                    <p style="font-size: 11px; color: #3ddc97; margin: 4px 0 0 0;">Success: {row['success_rate']:.1f}%</p>
                </div>
            """, unsafe_allow_html=True)

    st.markdown("<hr style='border-color: rgba(30, 41, 59, 0.8); margin: 24px 0;'>", unsafe_allow_html=True)

    # Hourly x Day of Week Heatmap
    st.markdown("### 🗓️ Hourly × Day-of-Week Velocity Heatmap")
    heatmap_data = df.pivot_table(
        index="tx_day_name",
        columns="tx_hour",
        values="transaction_id",
        aggfunc="count",
        fill_value=0
    )
    days_order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    heatmap_data = heatmap_data.reindex([d for d in days_order if d in heatmap_data.index])

    fig_heat = px.imshow(
        heatmap_data,
        labels=dict(x="Hour of Day (24h)", y="Day of Week", color="Transactions"),
        x=[f"{h}:00" for h in heatmap_data.columns],
        y=heatmap_data.index,
        color_continuous_scale="Purples",
        aspect="auto"
    )
    fig_heat.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(15, 23, 42, 0.6)",
        plot_bgcolor="rgba(9, 14, 26, 0.6)",
        margin=dict(l=40, r=40, t=10, b=30),
        height=260
    )
    st.plotly_chart(fig_heat, use_container_width=True)

    # Top 10 Customers (Query 25 DENSE_RANK) & Top 10 Merchants (Query 26 RANK)
    col_cust, col_merch = st.columns(2)

    with col_cust:
        st.markdown("### 🏆 Top 10 Customers (SQL DENSE_RANK)")
        top_cust = df.groupby(["customer_id", "customer_name", "customer_city"]).agg(
            total_spent=("transaction_amount", "sum"),
            tx_count=("transaction_id", "count")
        ).reset_index().sort_values("total_spent", ascending=False).head(10)
        top_cust["spending_rank"] = range(1, len(top_cust) + 1)

        fig_cust = px.bar(
            top_cust,
            x="total_spent",
            y="customer_name",
            orientation="h",
            labels={"total_spent": "Total Lifetime Spend (INR)", "customer_name": "Customer"},
            color="total_spent",
            color_continuous_scale="Viridis"
        )
        fig_cust.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(15, 23, 42, 0.6)",
            plot_bgcolor="rgba(9, 14, 26, 0.6)",
            yaxis=dict(autorange="reversed"),
            height=320,
            margin=dict(l=20, r=20, t=10, b=20)
        )
        st.plotly_chart(fig_cust, use_container_width=True)

    with col_merch:
        st.markdown("### 🏬 Top 10 Merchants (SQL RANK Partition)")
        top_merch = df.groupby(["merchant_name", "merchant_category"]).agg(
            total_sales=("transaction_amount", "sum"),
            tx_count=("transaction_id", "count")
        ).reset_index().sort_values("total_sales", ascending=False).head(10)

        fig_merch = px.bar(
            top_merch,
            x="total_sales",
            y="merchant_name",
            orientation="h",
            labels={"total_sales": "Gross Sales (INR)", "merchant_name": "Merchant"},
            color="total_sales",
            color_continuous_scale="Cividis"
        )
        fig_merch.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(15, 23, 42, 0.6)",
            plot_bgcolor="rgba(9, 14, 26, 0.6)",
            yaxis=dict(autorange="reversed"),
            height=320,
            margin=dict(l=20, r=20, t=10, b=20)
        )
        st.plotly_chart(fig_merch, use_container_width=True)

    # Interactive Transaction Explorer & Ledger
    st.markdown("### 🔍 Interactive Transaction Ledger")
    search_q = st.text_input("Search transactions by ID, customer name, merchant, or location:", "")
    
    filtered_df = df
    if search_q:
        q_lower = search_q.lower()
        filtered_df = df[
            df["transaction_id"].str.lower().str.contains(q_lower, na=False) |
            df["customer_name"].str.lower().str.contains(q_lower, na=False) |
            df["merchant_name"].str.lower().str.contains(q_lower, na=False) |
            df["tx_location"].str.lower().str.contains(q_lower, na=False)
        ]

    display_cols = [
        "transaction_id", "customer_name", "merchant_name", "payment_method",
        "tx_location", "transaction_amount", "transaction_status", "is_fraud"
    ]
    st.dataframe(
        filtered_df[display_cols].head(50),
        use_container_width=True,
        hide_index=True
    )

    csv_data = filtered_df[display_cols].head(1000).to_csv(index=False)
    st.download_button(
        label="⬇ Download Filtered Ledger as CSV",
        data=csv_data,
        file_name="sentinelbank_ledger_export.csv",
        mime="text/csv"
    )
