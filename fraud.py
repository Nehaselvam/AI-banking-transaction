"""
Banking Transaction & Fraud Analytics System - Fraud Sentinel Page
Covers Rule-Based Fraud Detection, 6-factor composite threat scoring, radar attribution, geographic hotspots, and forensic queue.
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from dashboard.data_loader import load_all_data


def render_fraud():
    st.markdown("""
        <div style="margin-bottom: 20px;">
            <p style="font-size: 11px; letter-spacing: 0.3em; text-transform: uppercase; color: #ff2d78; font-weight: 700; margin: 0;">Rule-Based Fraud Sentinel</p>
            <h1 style="font-size: 32px; font-weight: 800; margin: 4px 0 8px 0; background: linear-gradient(100deg, #ff2d78, #ffb020); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">Threat Containment Console</h1>
            <p style="color: #8ea0bf; font-size: 13px; margin: 0;">6-factor composite scoring (0–100 index), rule attributions, geographic clustering, and actionable forensic incident response.</p>
        </div>
    """, unsafe_allow_html=True)

    df = load_all_data()
    fraud_df = df[df["is_fraud"] == 1]

    # Threat Index Gauge & Severity Tiers
    col_gauge, col_radar, col_rules = st.columns(3)

    with col_gauge:
        st.markdown("### 🎛️ Threat Severity Index")
        fig_gauge = go.Figure(go.Indicator(
            mode="gauge+number",
            value=71.4,
            domain={'x': [0, 1], 'y': [0, 1]},
            title={'text': "PORTFOLIO THREAT INDEX", 'font': {'size': 12, 'color': '#8ea0bf'}},
            gauge={
                'axis': {'range': [0, 100], 'tickcolor': "#8ea0bf"},
                'bar': {'color': "#ff2d78"},
                'steps': [
                    {'range': [0, 40], 'color': "rgba(61, 220, 151, 0.2)"},
                    {'range': [40, 70], 'color': "rgba(255, 176, 32, 0.2)"},
                    {'range': [70, 100], 'color': "rgba(255, 45, 120, 0.2)"}
                ],
                'threshold': {
                    'line': {'color': "#ff2d78", 'width': 4},
                    'thickness': 0.75,
                    'value': 71.4
                }
            }
        ))
        fig_gauge.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(15, 23, 42, 0.6)",
            plot_bgcolor="rgba(9, 14, 26, 0.6)",
            height=280,
            margin=dict(l=20, r=20, t=30, b=10)
        )
        st.plotly_chart(fig_gauge, use_container_width=True)

    with col_radar:
        st.markdown("### 🕸️ 6-Rule Radar Trigger")
        rules = [
            "Unusual Amount (+25)",
            "Unusual Location (+20)",
            "Rapid Velocity (+25)",
            "High-Risk Merchant (+15)",
            "Failed Attempts (+10)",
            "Unusual Device (+10)"
        ]
        weights = [6222, 2042, 1729, 146, 1240, 980]

        fig_radar = go.Figure()
        fig_radar.add_trace(go.Scatterpolar(
            r=weights + [weights[0]],
            theta=rules + [rules[0]],
            fill='toself',
            fillcolor='rgba(255, 45, 120, 0.3)',
            line=dict(color='#ff2d78', width=2)
        ))
        fig_radar.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(15, 23, 42, 0.6)",
            plot_bgcolor="rgba(9, 14, 26, 0.6)",
            polar=dict(
                radialaxis=dict(visible=True, range=[0, max(weights) * 1.1], gridcolor="rgba(30, 41, 59, 0.6)")
            ),
            height=280,
            margin=dict(l=20, r=20, t=20, b=20)
        )
        st.plotly_chart(fig_radar, use_container_width=True)

    with col_rules:
        st.markdown("### ⚖️ Rule Weight Contribution")
        rule_df = pd.DataFrame({
            "Rule": ["Unusual Amount", "Rapid Velocity", "Unusual Location", "High-Risk Merchant", "Failed Attempts", "Unusual Device"],
            "Score_Weight": [25, 25, 20, 15, 10, 10]
        })
        fig_rule_bar = px.bar(
            rule_df,
            x="Score_Weight",
            y="Rule",
            orientation="h",
            color="Score_Weight",
            color_continuous_scale="Reds",
            labels={"Score_Weight": "Score Addition (+pts)", "Rule": ""}
        )
        fig_rule_bar.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(15, 23, 42, 0.6)",
            plot_bgcolor="rgba(9, 14, 26, 0.6)",
            height=280,
            yaxis=dict(autorange="reversed"),
            margin=dict(l=10, r=10, t=10, b=20)
        )
        st.plotly_chart(fig_rule_bar, use_container_width=True)

    st.markdown("<hr style='border-color: rgba(30, 41, 59, 0.8); margin: 24px 0;'>", unsafe_allow_html=True)

    # Geographic Anomaly Hotspots
    st.markdown("### 🗺️ Geographic Anomaly Hotspots (location_fraud_summary)")
    geo_summary = df[df["is_fraud"] == 1].groupby("tx_location").agg(
        fraud_cases=("transaction_id", "count"),
        total_exposed=("transaction_amount", "sum")
    ).reset_index().sort_values("fraud_cases", ascending=False).head(10)

    fig_geo = px.bar(
        geo_summary,
        x="tx_location",
        y="fraud_cases",
        color="total_exposed",
        labels={"tx_location": "Location / City", "fraud_cases": "Flagged Incidents", "total_exposed": "Exposed Amount (INR)"},
        color_continuous_scale="Plasma"
    )
    fig_geo.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(15, 23, 42, 0.6)",
        plot_bgcolor="rgba(9, 14, 26, 0.6)",
        height=320,
        margin=dict(l=40, r=40, t=10, b=30)
    )
    st.plotly_chart(fig_geo, use_container_width=True)

    # Forensic Investigation Queue
    st.markdown("### 🚨 Forensic Investigation Queue & Action Workbench")
    fraud_cases = fraud_df[[
        "transaction_id", "customer_name", "merchant_name", "tx_location",
        "payment_method", "transaction_amount", "fraud_score", "fraud_risk_level", "detection_reason"
    ]].head(25)

    st.dataframe(fraud_cases, use_container_width=True, hide_index=True)

    # Action buttons simulation
    st.markdown("#### ⚡ Incident Response Actions")
    act_col1, act_col2, act_col3, act_col4 = st.columns(4)
    with act_col1:
        if st.button("🔒 Freeze Selected Account", use_container_width=True):
            st.error("🚨 Account frozen: All clearing rails suspended. Incident logged in security ledger.")
    with act_col2:
        if st.button("💳 Block Compromised Card", use_container_width=True):
            st.warning("⚠️ Card blocked: Payment instrument disabled on card networks.")
    with act_col3:
        if st.button("📲 Trigger Step-Up KYC", use_container_width=True):
            st.info("ℹ️ Biometric KYC challenge sent via SMS and mobile app push.")
    with act_col4:
        if st.button("✅ Dismiss False Positive", use_container_width=True):
            st.success("✅ Case marked as False Positive. Feedback loop updated.")
