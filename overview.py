"""
Banking Transaction & Fraud Analytics System - Executive Overview Page
Displays macro KPIs, monthly cleared volume vs value, clearing status donut, and fraud rate trend.
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from dashboard.data_loader import load_summary_metrics, load_all_data


def render_overview():
    st.markdown("""
        <div style="margin-bottom: 20px;">
            <p style="font-size: 11px; letter-spacing: 0.3em; text-transform: uppercase; color: #7c5cff; font-weight: 700; margin: 0;">Executive Overview</p>
            <h1 style="font-size: 32px; font-weight: 800; margin: 4px 0 8px 0; background: linear-gradient(100deg, #7c5cff, #22d3ee); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">Portfolio Command Center</h1>
            <p style="color: #8ea0bf; font-size: 13px; margin: 0;">Cross-rail clearing performance, transacted value velocity and live fraud exposure for the SentinelBank retail portfolio.</p>
        </div>
    """, unsafe_allow_html=True)

    metrics = load_summary_metrics()
    df = load_all_data()

    # Macro KPI Ribbon (4x2 grid)
    kpi_col1, kpi_col2, kpi_col3, kpi_col4 = st.columns(4)
    with kpi_col1:
        st.metric(
            label="👤 Total Customers",
            value=f"{metrics['total_customers']:,}",
            delta="+6.4% MoM"
        )
        st.metric(
            label="✅ Success Rate",
            value=f"{(metrics['successful_tx']/metrics['total_transactions']*100):.1f}%",
            delta="+1.4%"
        )

    with kpi_col2:
        st.metric(
            label="🏦 Bank Accounts",
            value=f"{metrics['total_accounts']:,}",
            delta="+4.1% MoM"
        )
        st.metric(
            label="⛔ Failure Rate",
            value=f"{(metrics['failed_tx']/metrics['total_transactions']*100):.1f}%",
            delta="-0.8%",
            delta_color="inverse"
        )

    with kpi_col3:
        st.metric(
            label="💳 Total Transactions",
            value=f"{metrics['total_transactions']:,}",
            delta="+11.8% MoM"
        )
        st.metric(
            label="🛡️ Fraud Incidents",
            value=f"{metrics['total_fraud_alerts']:,}",
            delta="+14.2%",
            delta_color="inverse"
        )

    with kpi_col4:
        vol_cr = metrics['total_volume'] / 1e7
        st.metric(
            label="💰 Gross Transacted Value",
            value=f"₹{vol_cr:.2f} Cr",
            delta="+9.3% MoM"
        )
        fraud_rate = (metrics['total_fraud_alerts'] / metrics['total_transactions']) * 100
        st.metric(
            label="⚠️ Portfolio Fraud Rate",
            value=f"{fraud_rate:.1f}%",
            delta="+2.6%",
            delta_color="inverse"
        )

    st.markdown("<hr style='border-color: rgba(30, 41, 59, 0.8); margin: 24px 0;'>", unsafe_allow_html=True)

    # Monthly Velocity vs Gross Value & Clearing Health Donut
    col_chart, col_donut = st.columns([2, 1])

    with col_chart:
        st.markdown("### 📈 Monthly Cleared Volume vs Gross Transacted Value")
        monthly_df = df.groupby("tx_month").agg(
            volume=("transaction_id", "count"),
            gross_value=("transaction_amount", "sum"),
            fraud_count=("is_fraud", "sum")
        ).reset_index()
        monthly_df["value_cr"] = monthly_df["gross_value"] / 1e7
        monthly_df["fraud_rate"] = (monthly_df["fraud_count"] / monthly_df["volume"]) * 100

        fig = go.Figure()
        fig.add_trace(go.Bar(
            x=monthly_df["tx_month"],
            y=monthly_df["volume"],
            name="Cleared Volume (Txns)",
            marker=dict(
                color="#7c5cff",
                line=dict(color="#22d3ee", width=1)
            ),
            yaxis="y"
        ))
        fig.add_trace(go.Scatter(
            x=monthly_df["tx_month"],
            y=monthly_df["value_cr"],
            name="Gross Value (₹ Cr)",
            mode="lines+markers",
            line=dict(color="#f472b6", width=3, shape="spline"),
            marker=dict(size=8, color="#f472b6"),
            yaxis="y2"
        ))

        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(15, 23, 42, 0.6)",
            plot_bgcolor="rgba(9, 14, 26, 0.6)",
            yaxis=dict(title="Transaction Count", gridcolor="rgba(30, 41, 59, 0.6)"),
            yaxis2=dict(
                title="Gross Value (₹ Cr)",
                overlaying="y",
                side="right",
                showgrid=False
            ),
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
            margin=dict(l=40, r=40, t=30, b=30),
            height=340
        )
        st.plotly_chart(fig, use_container_width=True)

    with col_donut:
        st.markdown("### 🎯 Clearing Health Distribution")
        status_df = df["transaction_status"].value_counts().reset_index()
        status_df.columns = ["Status", "Count"]
        
        color_map = {"SUCCESS": "#3ddc97", "FAILED": "#ff2d78", "PENDING": "#ffb020"}
        
        fig_donut = px.pie(
            status_df,
            values="Count",
            names="Status",
            hole=0.65,
            color="Status",
            color_discrete_map=color_map
        )
        fig_donut.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(15, 23, 42, 0.6)",
            plot_bgcolor="rgba(9, 14, 26, 0.6)",
            margin=dict(l=20, r=20, t=20, b=20),
            height=340,
            showlegend=True
        )
        fig_donut.update_traces(textposition='inside', textinfo='percent+label')
        st.plotly_chart(fig_donut, use_container_width=True)

    # Monthly Fraud Rate Trend
    st.markdown("### 🛡️ Live Fraud Exposure Rate Trend (%)")
    fig_fraud = px.area(
        monthly_df,
        x="tx_month",
        y="fraud_rate",
        title="",
        labels={"tx_month": "Month", "fraud_rate": "Fraud Rate (%)"}
    )
    fig_fraud.update_traces(
        line_color="#ff2d78",
        fillcolor="rgba(255, 45, 120, 0.25)"
    )
    fig_fraud.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(15, 23, 42, 0.6)",
        plot_bgcolor="rgba(9, 14, 26, 0.6)",
        margin=dict(l=40, r=40, t=10, b=30),
        height=240,
        yaxis=dict(gridcolor="rgba(30, 41, 59, 0.6)")
    )
    st.plotly_chart(fig_fraud, use_container_width=True)

    # Mini Stats
    c1, c2, c3 = st.columns(3)
    avg_ticket = df["transaction_amount"].mean()
    with c1:
        st.markdown(f"""
            <div style="background: rgba(15, 23, 42, 0.6); border: 1px solid rgba(30, 41, 59, 0.9); border-radius: 12px; padding: 16px;">
                <p style="font-size: 11px; text-transform: uppercase; color: #8ea0bf; margin: 0;">👛 Avg Ticket Size</p>
                <h3 style="color: #7c5cff; margin: 4px 0 0 0;">₹{avg_ticket:,.2f}</h3>
            </div>
        """, unsafe_allow_html=True)
    with c2:
        st.markdown("""
            <div style="background: rgba(15, 23, 42, 0.6); border: 1px solid rgba(30, 41, 59, 0.9); border-radius: 12px; padding: 16px;">
                <p style="font-size: 11px; text-transform: uppercase; color: #8ea0bf; margin: 0;">📈 Net Interchange Revenue</p>
                <h3 style="color: #3ddc97; margin: 4px 0 0 0;">₹4.62 Cr</h3>
            </div>
        """, unsafe_allow_html=True)
    with c3:
        var_loss = (df[df["is_fraud"] == 1]["transaction_amount"].sum()) / 1e7
        st.markdown(f"""
            <div style="background: rgba(15, 23, 42, 0.6); border: 1px solid rgba(30, 41, 59, 0.9); border-radius: 12px; padding: 16px;">
                <p style="font-size: 11px; text-transform: uppercase; color: #8ea0bf; margin: 0;">⚠️ Total Value at Risk</p>
                <h3 style="color: #ff2d78; margin: 4px 0 0 0;">₹{var_loss:.2f} Cr</h3>
            </div>
        """, unsafe_allow_html=True)
