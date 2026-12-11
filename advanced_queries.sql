-- =============================================================================
-- Banking Transaction & Fraud Analytics System
-- Part 3: Advanced SQL Analysis (Queries 25–36)
-- Demonstrating Window Functions, CTEs, LAG, Subqueries, and Complex Aggregations
-- =============================================================================

-- -----------------------------------------------------------------------------
-- Query 25: Rank Customers by Transaction Value using DENSE_RANK() Window Function
-- Business Question: How are our top customers ranked based on cumulative spending?
-- -----------------------------------------------------------------------------
WITH customer_spending AS (
    SELECT 
        c.customer_id,
        c.first_name || ' ' || c.last_name AS customer_name,
        c.city,
        c.state,
        c.occupation,
        COUNT(t.transaction_id) AS transaction_count,
        SUM(t.transaction_amount) AS total_spent
    FROM customers c
    JOIN accounts a ON c.customer_id = a.customer_id
    JOIN transactions t ON a.account_id = t.account_id
    GROUP BY c.customer_id, c.first_name, c.last_name, c.city, c.state, c.occupation
)
SELECT 
    DENSE_RANK() OVER (ORDER BY total_spent DESC) AS spending_rank,
    customer_id,
    customer_name,
    city,
    state,
    occupation,
    transaction_count,
    ROUND(total_spent, 2) AS total_spent_inr,
    ROUND(total_spent * 100.0 / SUM(total_spent) OVER(), 4) AS pct_of_bank_total_spend
FROM customer_spending
LIMIT 20;


-- -----------------------------------------------------------------------------
-- Query 26: Rank Merchants by Transaction Volume using RANK()
-- Business Question: What are the top merchant partners by transaction frequency in each category?
-- -----------------------------------------------------------------------------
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
LIMIT 30;


-- -----------------------------------------------------------------------------
-- Query 27: Find Customers Whose Spending is Above the Overall Portfolio Average
-- Business Question: Which customers belong to the above-average spending cohort?
-- -----------------------------------------------------------------------------
WITH customer_totals AS (
    SELECT 
        c.customer_id,
        c.first_name || ' ' || c.last_name AS customer_name,
        c.city,
        c.state,
        c.income,
        SUM(t.transaction_amount) AS total_spend
    FROM customers c
    JOIN accounts a ON c.customer_id = a.customer_id
    JOIN transactions t ON a.account_id = t.account_id
    GROUP BY c.customer_id, c.first_name, c.last_name, c.city, c.state, c.income
),
portfolio_avg AS (
    SELECT AVG(total_spend) AS avg_portfolio_customer_spend FROM customer_totals
)
SELECT 
    ct.customer_id,
    ct.customer_name,
    ct.city,
    ct.state,
    ct.income,
    ROUND(ct.total_spend, 2) AS customer_total_spend_inr,
    ROUND(pa.avg_portfolio_customer_spend, 2) AS benchmark_avg_spend_inr,
    ROUND(ct.total_spend - pa.avg_portfolio_customer_spend, 2) AS excess_above_average_inr
FROM customer_totals ct
CROSS JOIN portfolio_avg pa
WHERE ct.total_spend > pa.avg_portfolio_customer_spend
ORDER BY ct.total_spend DESC
LIMIT 25;


-- -----------------------------------------------------------------------------
-- Query 28: Find Transactions Significantly Above Customer's Own Historical Average
-- Business Question: Which individual transactions exceed 3.5x the customer's average ticket size?
-- -----------------------------------------------------------------------------
WITH customer_tx_benchmarks AS (
    SELECT 
        t.transaction_id,
        c.customer_id,
        c.first_name || ' ' || c.last_name AS customer_name,
        t.transaction_date,
        t.transaction_amount,
        t.payment_method,
        t.location,
        AVG(t.transaction_amount) OVER (PARTITION BY c.customer_id) AS cust_avg_tx_amount,
        COUNT(t.transaction_id) OVER (PARTITION BY c.customer_id) AS cust_total_tx_count
    FROM customers c
    JOIN accounts a ON c.customer_id = a.customer_id
    JOIN transactions t ON a.account_id = t.account_id
)
SELECT 
    transaction_id,
    customer_id,
    customer_name,
    transaction_date,
    payment_method,
    location,
    ROUND(transaction_amount, 2) AS transaction_amount_inr,
    ROUND(cust_avg_tx_amount, 2) AS customer_historical_avg_inr,
    ROUND(transaction_amount / NULLIF(cust_avg_tx_amount, 0), 2) AS multiple_of_avg
FROM customer_tx_benchmarks
WHERE transaction_amount > 3.5 * cust_avg_tx_amount
  AND cust_total_tx_count >= 5
ORDER BY multiple_of_avg DESC
LIMIT 25;


-- -----------------------------------------------------------------------------
-- Query 29: Detect Rapid Consecutive Transactions using LAG()
-- Business Question: Identify transactions occurring within 180 seconds of the previous transaction on the same account.
-- -----------------------------------------------------------------------------
WITH tx_with_lag AS (
    SELECT 
        transaction_id,
        account_id,
        transaction_date,
        transaction_amount,
        payment_method,
        location,
        LAG(transaction_date) OVER (PARTITION BY account_id ORDER BY transaction_date) AS prev_tx_date,
        LAG(transaction_amount) OVER (PARTITION BY account_id ORDER BY transaction_date) AS prev_tx_amount,
        LAG(location) OVER (PARTITION BY account_id ORDER BY transaction_date) AS prev_location
    FROM transactions
)
SELECT 
    transaction_id,
    account_id,
    transaction_date,
    prev_tx_date,
    ROUND(transaction_amount, 2) AS current_amount_inr,
    ROUND(prev_tx_amount, 2) AS previous_amount_inr,
    location AS current_location,
    prev_location AS previous_location
FROM tx_with_lag
WHERE prev_tx_date IS NOT NULL
  -- Compatible SQLite/ANSI timestamp difference filter
  AND (strftime('%s', transaction_date) - strftime('%s', prev_tx_date)) <= 180
  AND (strftime('%s', transaction_date) - strftime('%s', prev_tx_date)) >= 0
ORDER BY transaction_date DESC
LIMIT 25;


-- -----------------------------------------------------------------------------
-- Query 30: Identify Customers with Multiple Failed Transactions
-- Business Question: Which customers have 3 or more failed transactions indicating potential card testing or attack?
-- -----------------------------------------------------------------------------
WITH customer_failed_tx AS (
    SELECT 
        c.customer_id,
        c.first_name || ' ' || c.last_name AS customer_name,
        c.city,
        c.state,
        COUNT(CASE WHEN t.transaction_status = 'FAILED' THEN 1 END) AS failed_tx_count,
        COUNT(t.transaction_id) AS total_tx_count,
        ROUND(COUNT(CASE WHEN t.transaction_status = 'FAILED' THEN 1 END) * 100.0 / COUNT(t.transaction_id), 2) AS failure_rate_pct,
        SUM(CASE WHEN t.transaction_status = 'FAILED' THEN t.transaction_amount ELSE 0 END) AS failed_value_inr
    FROM customers c
    JOIN accounts a ON c.customer_id = a.customer_id
    JOIN transactions t ON a.account_id = t.account_id
    GROUP BY c.customer_id, c.first_name, c.last_name, c.city, c.state
    HAVING COUNT(CASE WHEN t.transaction_status = 'FAILED' THEN 1 END) >= 3
)
SELECT 
    customer_id,
    customer_name,
    city,
    state,
    failed_tx_count,
    total_tx_count,
    failure_rate_pct,
    ROUND(failed_value_inr, 2) AS total_failed_value_inr
FROM customer_failed_tx
ORDER BY failed_tx_count DESC, failure_rate_pct DESC
LIMIT 20;


-- -----------------------------------------------------------------------------
-- Query 31: Calculate Month-over-Month (MoM) Transaction Growth
-- Business Question: What is the monthly growth rate of transaction volume and total transacted amount?
-- -----------------------------------------------------------------------------
WITH monthly_agg AS (
    SELECT 
        SUBSTR(transaction_date, 1, 7) AS tx_month,
        COUNT(transaction_id) AS monthly_tx_count,
        SUM(transaction_amount) AS monthly_tx_value
    FROM transactions
    GROUP BY SUBSTR(transaction_date, 1, 7)
),
mom_growth AS (
    SELECT 
        tx_month,
        monthly_tx_count,
        monthly_tx_value,
        LAG(monthly_tx_count) OVER (ORDER BY tx_month) AS prev_month_tx_count,
        LAG(monthly_tx_value) OVER (ORDER BY tx_month) AS prev_month_tx_value
    FROM monthly_agg
)
SELECT 
    tx_month,
    monthly_tx_count,
    ROUND(monthly_tx_value, 2) AS monthly_tx_value_inr,
    ROUND((monthly_tx_count - prev_month_tx_count) * 100.0 / NULLIF(prev_month_tx_count, 0), 2) AS volume_mom_growth_pct,
    ROUND((monthly_tx_value - prev_month_tx_value) * 100.0 / NULLIF(prev_month_tx_value, 0), 2) AS value_mom_growth_pct
FROM mom_growth
ORDER BY tx_month ASC;


-- -----------------------------------------------------------------------------
-- Query 32: Calculate Rolling 7-Day Transaction Volume
-- Business Question: What is the daily moving aggregate of transactions over a 7-day rolling window?
-- -----------------------------------------------------------------------------
WITH daily_tx AS (
    SELECT 
        DATE(transaction_date) AS tx_date,
        COUNT(transaction_id) AS daily_count,
        SUM(transaction_amount) AS daily_value
    FROM transactions
    GROUP BY DATE(transaction_date)
)
SELECT 
    tx_date,
    daily_count,
    ROUND(daily_value, 2) AS daily_value_inr,
    SUM(daily_count) OVER (ORDER BY tx_date ROWS BETWEEN 6 PRECEDING AND CURRENT ROW) AS rolling_7day_tx_count,
    ROUND(AVG(daily_value) OVER (ORDER BY tx_date ROWS BETWEEN 6 PRECEDING AND CURRENT ROW), 2) AS rolling_7day_avg_daily_value_inr
FROM daily_tx
ORDER BY tx_date DESC
LIMIT 30;


-- -----------------------------------------------------------------------------
-- Query 33: Identify High-Risk Merchants with Elevated Fraud Rates
-- Business Question: Which merchants present critical fraud risk to the bank's clearing network?
-- -----------------------------------------------------------------------------
SELECT 
    m.merchant_id,
    m.merchant_name,
    m.merchant_category,
    m.city,
    m.risk_level,
    COUNT(t.transaction_id) AS total_transactions,
    ROUND(SUM(t.transaction_amount), 2) AS total_sales_inr,
    COUNT(fa.fraud_id) AS fraud_alerts_count,
    ROUND(COUNT(fa.fraud_id) * 100.0 / NULLIF(COUNT(t.transaction_id), 0), 2) AS fraud_rate_pct,
    COUNT(CASE WHEN fa.risk_level = 'CRITICAL' THEN 1 END) AS critical_fraud_count
FROM merchants m
JOIN transactions t ON m.merchant_id = t.merchant_id
LEFT JOIN fraud_alerts fa ON t.transaction_id = fa.transaction_id
WHERE m.risk_level IN ('HIGH', 'CRITICAL')
GROUP BY m.merchant_id, m.merchant_name, m.merchant_category, m.city, m.risk_level
HAVING COUNT(t.transaction_id) >= 15
ORDER BY fraud_rate_pct DESC, total_sales_inr DESC
LIMIT 20;


-- -----------------------------------------------------------------------------
-- Query 34: Identify Customers with Multiple Fraud Alerts
-- Business Question: Which accounts exhibit repeated suspicious activity warranting enhanced monitoring?
-- -----------------------------------------------------------------------------
SELECT 
    c.customer_id,
    c.first_name || ' ' || c.last_name AS customer_name,
    c.city,
    c.state,
    c.occupation,
    COUNT(fa.fraud_id) AS total_fraud_alerts,
    COUNT(CASE WHEN fa.risk_level = 'CRITICAL' THEN 1 END) AS critical_alerts,
    COUNT(CASE WHEN fa.risk_level = 'HIGH' THEN 1 END) AS high_alerts,
    MAX(fa.fraud_score) AS max_fraud_score,
    ROUND(SUM(t.transaction_amount), 2) AS total_suspicious_amount_inr
FROM customers c
JOIN accounts a ON c.customer_id = a.customer_id
JOIN transactions t ON a.account_id = t.account_id
JOIN fraud_alerts fa ON t.transaction_id = fa.transaction_id
GROUP BY c.customer_id, c.first_name, c.last_name, c.city, c.state, c.occupation
HAVING COUNT(fa.fraud_id) >= 2
ORDER BY total_fraud_alerts DESC, max_fraud_score DESC
LIMIT 25;


-- -----------------------------------------------------------------------------
-- Query 35: Find Highest-Value Suspicious Transactions
-- Business Question: What are the top 20 highest exposure transactions flagged as HIGH or CRITICAL fraud?
-- -----------------------------------------------------------------------------
SELECT 
    t.transaction_id,
    c.customer_id,
    c.first_name || ' ' || c.last_name AS customer_name,
    t.transaction_date,
    t.payment_method,
    COALESCE(m.merchant_name, 'Direct / P2P') AS merchant_name,
    t.location,
    ROUND(t.transaction_amount, 2) AS transaction_amount_inr,
    fa.fraud_type,
    fa.fraud_score,
    fa.risk_level,
    fa.detection_reason
FROM transactions t
JOIN fraud_alerts fa ON t.transaction_id = fa.transaction_id
JOIN accounts a ON t.account_id = a.account_id
JOIN customers c ON a.customer_id = c.customer_id
LEFT JOIN merchants m ON t.merchant_id = m.merchant_id
WHERE fa.risk_level IN ('HIGH', 'CRITICAL')
ORDER BY t.transaction_amount DESC
LIMIT 20;


-- -----------------------------------------------------------------------------
-- Query 36: Calculate Customer Lifetime Transaction Value (CLV Profile)
-- Business Question: What is each customer's lifetime value, tenure, and average transaction cadence?
-- -----------------------------------------------------------------------------
WITH cust_metrics AS (
    SELECT 
        c.customer_id,
        c.first_name || ' ' || c.last_name AS customer_name,
        c.city,
        c.state,
        c.income,
        c.customer_since,
        COUNT(t.transaction_id) AS total_transactions,
        SUM(t.transaction_amount) AS lifetime_value_inr,
        AVG(t.transaction_amount) AS avg_transaction_size_inr,
        MIN(t.transaction_date) AS first_tx,
        MAX(t.transaction_date) AS last_tx
    FROM customers c
    JOIN accounts a ON c.customer_id = a.customer_id
    JOIN transactions t ON a.account_id = t.account_id
    GROUP BY c.customer_id, c.first_name, c.last_name, c.city, c.state, c.income, c.customer_since
)
SELECT 
    customer_id,
    customer_name,
    city,
    state,
    income,
    customer_since,
    total_transactions,
    ROUND(lifetime_value_inr, 2) AS lifetime_value_inr,
    ROUND(avg_transaction_size_inr, 2) AS avg_transaction_size_inr,
    CASE 
        WHEN lifetime_value_inr >= 250000 THEN 'VIP'
        WHEN lifetime_value_inr >= 100000 THEN 'HIGH VALUE'
        WHEN lifetime_value_inr >= 35000 THEN 'MEDIUM VALUE'
        ELSE 'LOW VALUE'
    END AS customer_tier
FROM cust_metrics
ORDER BY lifetime_value_inr DESC
LIMIT 25;
