-- =============================================================================
-- Banking Transaction & Fraud Analytics System
-- Part 2: Intermediate SQL Analysis (Queries 11–24)
-- =============================================================================

-- -----------------------------------------------------------------------------
-- Query 11: Monthly Transaction Volume
-- Business Question: How has transaction volume evolved on a monthly basis?
-- -----------------------------------------------------------------------------
SELECT 
    SUBSTR(transaction_date, 1, 7) AS transaction_month,
    COUNT(transaction_id) AS total_transactions_count
FROM transactions
GROUP BY SUBSTR(transaction_date, 1, 7)
ORDER BY transaction_month ASC;


-- -----------------------------------------------------------------------------
-- Query 12: Monthly Transaction Value (INR)
-- Business Question: What is the total financial inflow/outflow per calendar month?
-- -----------------------------------------------------------------------------
SELECT 
    SUBSTR(transaction_date, 1, 7) AS transaction_month,
    SUM(transaction_amount) AS total_value_inr,
    ROUND(AVG(transaction_amount), 2) AS monthly_avg_ticket_size_inr
FROM transactions
GROUP BY SUBSTR(transaction_date, 1, 7)
ORDER BY transaction_month ASC;


-- -----------------------------------------------------------------------------
-- Query 13: Average Transaction Amount by Type and Payment Method
-- Business Question: Which payment channels and transaction types carry higher average ticket sizes?
-- -----------------------------------------------------------------------------
SELECT 
    payment_method,
    transaction_type,
    COUNT(transaction_id) AS transaction_count,
    ROUND(AVG(transaction_amount), 2) AS avg_amount_inr,
    ROUND(SUM(transaction_amount), 2) AS total_amount_inr
FROM transactions
GROUP BY payment_method, transaction_type
ORDER BY total_amount_inr DESC;


-- -----------------------------------------------------------------------------
-- Query 14: Top 10 Customers by Total Transaction Value
-- Business Question: Who are the bank's highest spending tier customers?
-- -----------------------------------------------------------------------------
SELECT 
    c.customer_id,
    c.first_name || ' ' || c.last_name AS customer_name,
    c.city,
    c.state,
    c.occupation,
    COUNT(t.transaction_id) AS total_transactions,
    ROUND(SUM(t.transaction_amount), 2) AS total_transaction_value_inr,
    ROUND(AVG(t.transaction_amount), 2) AS avg_transaction_amount_inr
FROM customers c
JOIN accounts a ON c.customer_id = a.customer_id
JOIN transactions t ON a.account_id = t.account_id
GROUP BY c.customer_id, c.first_name, c.last_name, c.city, c.state, c.occupation
ORDER BY total_transaction_value_inr DESC
LIMIT 10;


-- -----------------------------------------------------------------------------
-- Query 15: Top 10 Merchants by Total Transaction Value
-- Business Question: Which merchant partners capture the greatest share of transaction value?
-- -----------------------------------------------------------------------------
SELECT 
    m.merchant_id,
    m.merchant_name,
    m.merchant_category,
    m.city,
    m.risk_level,
    COUNT(t.transaction_id) AS transaction_count,
    ROUND(SUM(t.transaction_amount), 2) AS total_sales_volume_inr,
    ROUND(AVG(t.transaction_amount), 2) AS avg_ticket_size_inr
FROM merchants m
JOIN transactions t ON m.merchant_id = t.merchant_id
GROUP BY m.merchant_id, m.merchant_name, m.merchant_category, m.city, m.risk_level
ORDER BY total_sales_volume_inr DESC
LIMIT 10;


-- -----------------------------------------------------------------------------
-- Query 16: Transaction Breakdown by Payment Method
-- Business Question: What is the distribution of transactions across Card, UPI, NetBanking, ATM?
-- -----------------------------------------------------------------------------
SELECT 
    payment_method,
    COUNT(transaction_id) AS transaction_count,
    ROUND(COUNT(transaction_id) * 100.0 / (SELECT COUNT(*) FROM transactions), 2) AS volume_share_pct,
    ROUND(SUM(transaction_amount), 2) AS total_value_inr,
    ROUND(SUM(transaction_amount) * 100.0 / (SELECT SUM(transaction_amount) FROM transactions), 2) AS value_share_pct
FROM transactions
GROUP BY payment_method
ORDER BY transaction_count DESC;


-- -----------------------------------------------------------------------------
-- Query 17: Transaction Breakdown by Transaction Type
-- Business Question: How are transaction volumes distributed by operational type?
-- -----------------------------------------------------------------------------
SELECT 
    transaction_type,
    COUNT(transaction_id) AS transaction_count,
    ROUND(COUNT(transaction_id) * 100.0 / (SELECT COUNT(*) FROM transactions), 2) AS percentage_share,
    ROUND(SUM(transaction_amount), 2) AS total_amount_inr
FROM transactions
GROUP BY transaction_type
ORDER BY transaction_count DESC;


-- -----------------------------------------------------------------------------
-- Query 18: Transaction Volume and Value by Customer State
-- Business Question: Which Indian states generate the most banking transaction traffic?
-- -----------------------------------------------------------------------------
SELECT 
    c.state,
    COUNT(t.transaction_id) AS total_transactions,
    ROUND(SUM(t.transaction_amount), 2) AS total_transacted_value_inr,
    ROUND(AVG(t.transaction_amount), 2) AS avg_transaction_amount_inr
FROM customers c
JOIN accounts a ON c.customer_id = a.customer_id
JOIN transactions t ON a.account_id = t.account_id
GROUP BY c.state
ORDER BY total_transactions DESC;


-- -----------------------------------------------------------------------------
-- Query 19: Fraud Alert Density by Customer State
-- Business Question: Which states experience the highest concentration of fraud alerts?
-- -----------------------------------------------------------------------------
SELECT 
    c.state,
    COUNT(fa.fraud_id) AS total_fraud_alerts,
    COUNT(CASE WHEN fa.risk_level = 'CRITICAL' THEN 1 END) AS critical_fraud_count,
    COUNT(CASE WHEN fa.risk_level = 'HIGH' THEN 1 END) AS high_fraud_count,
    ROUND(COUNT(fa.fraud_id) * 100.0 / NULLIF(COUNT(t.transaction_id), 0), 2) AS fraud_incident_rate_pct
FROM customers c
JOIN accounts a ON c.customer_id = a.customer_id
JOIN transactions t ON a.account_id = t.account_id
LEFT JOIN fraud_alerts fa ON t.transaction_id = fa.transaction_id
GROUP BY c.state
ORDER BY total_fraud_alerts DESC;


-- -----------------------------------------------------------------------------
-- Query 20: Customer-wise Spending Behavior Analysis
-- Business Question: How does customer income correlate with average spend and transaction frequency?
-- -----------------------------------------------------------------------------
SELECT 
    c.occupation,
    COUNT(DISTINCT c.customer_id) AS customer_count,
    ROUND(AVG(c.income), 2) AS avg_annual_income,
    ROUND(AVG(t.transaction_amount), 2) AS avg_transaction_amount,
    COUNT(t.transaction_id) AS total_transactions_made,
    ROUND(SUM(t.transaction_amount) / COUNT(DISTINCT c.customer_id), 2) AS avg_spend_per_customer
FROM customers c
JOIN accounts a ON c.customer_id = a.customer_id
JOIN transactions t ON a.account_id = t.account_id
GROUP BY c.occupation
ORDER BY avg_spend_per_customer DESC;


-- -----------------------------------------------------------------------------
-- Query 21: Merchant-wise Category and Risk Profile Analysis
-- Business Question: What is the risk distribution and sales performance across merchant categories?
-- -----------------------------------------------------------------------------
SELECT 
    m.merchant_category,
    COUNT(DISTINCT m.merchant_id) AS active_merchants_count,
    COUNT(t.transaction_id) AS total_transactions,
    ROUND(SUM(t.transaction_amount), 2) AS total_revenue_inr,
    COUNT(fa.fraud_id) AS total_fraud_incidents,
    ROUND(COUNT(fa.fraud_id) * 100.0 / NULLIF(COUNT(t.transaction_id), 0), 2) AS category_fraud_rate_pct
FROM merchants m
LEFT JOIN transactions t ON m.merchant_id = t.merchant_id
LEFT JOIN fraud_alerts fa ON t.transaction_id = fa.transaction_id
GROUP BY m.merchant_category
ORDER BY total_fraud_incidents DESC;


-- -----------------------------------------------------------------------------
-- Query 22: Failed Transaction Root-Cause Analysis
-- Business Question: What channels and transaction types suffer from the highest failure rates?
-- -----------------------------------------------------------------------------
SELECT 
    payment_method,
    transaction_type,
    COUNT(CASE WHEN transaction_status = 'FAILED' THEN 1 END) AS failed_count,
    COUNT(transaction_id) AS total_attempts,
    ROUND(COUNT(CASE WHEN transaction_status = 'FAILED' THEN 1 END) * 100.0 / COUNT(transaction_id), 2) AS failure_rate_pct,
    ROUND(SUM(CASE WHEN transaction_status = 'FAILED' THEN transaction_amount ELSE 0 END), 2) AS failed_amount_exposure_inr
FROM transactions
GROUP BY payment_method, transaction_type
ORDER BY failure_rate_pct DESC;


-- -----------------------------------------------------------------------------
-- Query 23: Monthly Fraud Rate Trend
-- Business Question: Is the proportion of fraudulent transactions growing or declining month-over-month?
-- -----------------------------------------------------------------------------
SELECT 
    SUBSTR(t.transaction_date, 1, 7) AS transaction_month,
    COUNT(t.transaction_id) AS total_transactions,
    COUNT(fa.fraud_id) AS fraud_cases,
    ROUND(COUNT(fa.fraud_id) * 100.0 / COUNT(t.transaction_id), 2) AS fraud_rate_pct,
    ROUND(SUM(CASE WHEN fa.fraud_id IS NOT NULL THEN t.transaction_amount ELSE 0 END), 2) AS total_fraud_amount_inr
FROM transactions t
LEFT JOIN fraud_alerts fa ON t.transaction_id = fa.transaction_id
GROUP BY SUBSTR(t.transaction_date, 1, 7)
ORDER BY transaction_month ASC;


-- -----------------------------------------------------------------------------
-- Query 24: Fraud Rate Breakdown by Payment Method
-- Business Question: Which payment rail carries the greatest systemic fraud vulnerability?
-- -----------------------------------------------------------------------------
SELECT 
    t.payment_method,
    COUNT(t.transaction_id) AS total_transactions,
    COUNT(fa.fraud_id) AS fraud_alerts_count,
    ROUND(COUNT(fa.fraud_id) * 100.0 / COUNT(t.transaction_id), 2) AS fraud_rate_pct,
    COUNT(CASE WHEN fa.risk_level = 'CRITICAL' THEN 1 END) AS critical_risk_cases,
    ROUND(AVG(fa.fraud_score), 1) AS avg_fraud_score
FROM transactions t
LEFT JOIN fraud_alerts fa ON t.transaction_id = fa.transaction_id
GROUP BY t.payment_method
ORDER BY fraud_rate_pct DESC;
