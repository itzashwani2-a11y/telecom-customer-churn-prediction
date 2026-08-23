-- ============================================================================
-- analysis.sql — telecom subscriber churn
-- ============================================================================

-- Q1. Portfolio headline
SELECT
    COUNT(*)                                          AS subscribers,
    SUM(churned)                                      AS churned,
    ROUND(100.0*SUM(churned)/COUNT(*),1)              AS churn_rate_pct,
    ROUND(AVG(monthly_charges),2)                     AS avg_monthly_charges
FROM subscribers;

-- Q2. Churn rate by contract type
SELECT
    contract_type,
    COUNT(*)                                          AS subscribers,
    SUM(churned)                                      AS churned,
    ROUND(100.0*SUM(churned)/COUNT(*),1)              AS churn_rate_pct
FROM subscribers
GROUP BY contract_type
ORDER BY churn_rate_pct DESC;

-- Q3. Churn rate by tenure band
SELECT
    CASE
        WHEN tenure_months < 6  THEN '0-5 months'
        WHEN tenure_months < 12 THEN '6-11 months'
        WHEN tenure_months < 24 THEN '12-23 months'
        ELSE '24+ months'
    END                                                AS tenure_band,
    COUNT(*)                                          AS subscribers,
    ROUND(100.0*SUM(churned)/COUNT(*),1)              AS churn_rate_pct
FROM subscribers
GROUP BY tenure_band
ORDER BY churn_rate_pct DESC;

-- Q4. Churn rate by complaint bucket
SELECT
    CASE WHEN num_complaints = 0 THEN '0 complaints'
         WHEN num_complaints = 1 THEN '1 complaint'
         WHEN num_complaints >= 2 THEN '2+ complaints' END AS complaint_bucket,
    COUNT(*)                                          AS subscribers,
    ROUND(100.0*SUM(churned)/COUNT(*),1)              AS churn_rate_pct
FROM subscribers
GROUP BY complaint_bucket
ORDER BY churn_rate_pct DESC;

-- Q5. Highest-risk segment: month-to-month AND 2+ complaints
SELECT
    contract_type,
    CASE WHEN num_complaints >= 2 THEN '2+ complaints' ELSE '0-1 complaints' END AS complaint_group,
    COUNT(*)                                          AS subscribers,
    ROUND(100.0*SUM(churned)/COUNT(*),1)              AS churn_rate_pct
FROM subscribers
GROUP BY contract_type, complaint_group
HAVING COUNT(*) > 100
ORDER BY churn_rate_pct DESC;
