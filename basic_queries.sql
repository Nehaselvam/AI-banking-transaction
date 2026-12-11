-- =============================================================================
-- Banking Transaction & Fraud Analytics System
-- Part 1: Basic SQL Analysis (Queries 1–10)
-- =============================================================================

-- -----------------------------------------------------------------------------
-- Query 1: Total Number of Customers
-- Business Question: How many individual customers are registered in the bank?
-- -----------------------------------------------------------------------------
SELECT 
    COUNT(customer_id) AS total_customers
FROM customers;


-- -----------------------------------------------------------------------------
-- Query 2: Total Number of Bank Accounts
-- Business Question: How many active/dormant/total bank accounts exist across branches?
-- -----------------------------------------------------------------------------
SELECT 
    COUNT(account_id) AS total_accounts,
    COUNT(CASE WHEN account_status = 'ACTIVE' THEN 1 END) AS active_accounts,
    COUNT(CASE WHEN account_status = 'DORMANT' THEN 1 END) AS dormant_accounts,
    COUNT(CASE WHEN account_status = 'CLOSED' THEN 1 END) AS closed_accounts
FROM accounts;


-- -----------------------------------------------------------------------------
-- Query 3: Total Number of Issued Cards
-- Business Question: What is the total volume of payment cards distributed?
-- -----------------------------------------------------------------------------
SELECT 
    COUNT(card_id) AS total_cards,
    COUNT(CASE WHEN card_type = 'DEBIT' THEN 1 END) AS debit_cards,
    COUNT(CASE WHEN card_type = 'CREDIT' THEN 1 END) AS credit_cards
FROM cards;


-- -----------------------------------------------------------------------------
-- Query 4: Total Number of Merchants
-- Business Question: How many merchant partners are integrated into the network?
-- -----------------------------------------------------------------------------
SELECT 
    COUNT(merchant_id) AS total_merchants,
    COUNT(DISTINCT merchant_category) AS total_categories,
    COUNT(CASE WHEN risk_level IN ('HIGH', 'CRITICAL') THEN 1 END) AS high_risk_merchants
FROM merchants;


-- -----------------------------------------------------------------------------
-- Query 5: Total Number of Processed Transactions
-- Business Question: What is the total transaction volume processed by the core engine?
-- -----------------------------------------------------------------------------
SELECT 
    COUNT(transaction_id) AS total_transactions
FROM transactions;


-- -----------------------------------------------------------------------------
-- Query 6: Total Transaction Value (Gross Transacted Value)
-- Business Question: What is the total cumulative financial volume transacted?
-- -----------------------------------------------------------------------------
SELECT 
    SUM(transaction_amount) AS total_transaction_value_inr,
    ROUND(AVG(transaction_amount), 2) AS overall_avg_transaction_value_inr,
    MIN(transaction_amount) AS min_transaction_value_inr,
    MAX(transaction_amount) AS max_transaction_value_inr
FROM transactions;


-- -----------------------------------------------------------------------------
-- Query 7: Successful Transaction Count and Total Value
-- Business Question: How many transactions cleared successfully?
-- -----------------------------------------------------------------------------
SELECT 
    COUNT(transaction_id) AS successful_transactions_count,
    SUM(transaction_amount) AS successful_transactions_value_inr,
    ROUND(COUNT(transaction_id) * 100.0 / (SELECT COUNT(*) FROM transactions), 2) AS success_rate_pct
FROM transactions
WHERE transaction_status = 'SUCCESS';


-- -----------------------------------------------------------------------------
-- Query 8: Failed Transaction Count and Total Value
-- Business Question: How many transactions failed and what was the failed exposure?
-- -----------------------------------------------------------------------------
SELECT 
    COUNT(transaction_id) AS failed_transactions_count,
    SUM(transaction_amount) AS failed_transactions_value_inr,
    ROUND(COUNT(transaction_id) * 100.0 / (SELECT COUNT(*) FROM transactions), 2) AS failure_rate_pct
FROM transactions
WHERE transaction_status = 'FAILED';


-- -----------------------------------------------------------------------------
-- Query 9: Pending Transaction Count
-- Business Question: How many transactions are currently pending settlement or verification?
-- -----------------------------------------------------------------------------
SELECT 
    COUNT(transaction_id) AS pending_transactions_count,
    SUM(transaction_amount) AS pending_transactions_value_inr,
    ROUND(COUNT(transaction_id) * 100.0 / (SELECT COUNT(*) FROM transactions), 2) AS pending_rate_pct
FROM transactions
WHERE transaction_status = 'PENDING';


-- -----------------------------------------------------------------------------
-- Query 10: Fraud Transaction Count and Overall Fraud Rate
-- Business Question: How many transactions triggered fraud alerts and what is the portfolio fraud rate?
-- -----------------------------------------------------------------------------
SELECT 
    COUNT(fa.fraud_id) AS total_fraud_alerts,
    COUNT(DISTINCT fa.transaction_id) AS unique_fraudulent_transactions,
    ROUND(COUNT(DISTINCT fa.transaction_id) * 100.0 / (SELECT COUNT(*) FROM transactions), 2) AS portfolio_fraud_rate_pct,
    COUNT(CASE WHEN fa.risk_level = 'CRITICAL' THEN 1 END) AS critical_risk_cases,
    COUNT(CASE WHEN fa.risk_level = 'HIGH' THEN 1 END) AS high_risk_cases
FROM fraud_alerts fa;
