WITH first_order AS (
    SELECT
        user_id,
        MIN(order_date) AS cohort_date
    FROM orders
    GROUP BY user_id
),
cohort_orders AS (
    SELECT
        f.user_id,
        DATE_TRUNC('month', f.cohort_date) AS cohort_month,
        DATE_TRUNC('month', o.order_date) AS order_month,
        EXTRACT(YEAR FROM AGE(
            DATE_TRUNC('month', o.order_date),
            DATE_TRUNC('month', f.cohort_date)
        )) * 12 +
        EXTRACT(MONTH FROM AGE(
            DATE_TRUNC('month', o.order_date),
            DATE_TRUNC('month', f.cohort_date)
        )) AS months_since_first
    FROM first_order f
    JOIN orders o ON f.user_id = o.user_id
),
cohort_sizes AS (
    SELECT
        cohort_month,
        COUNT(DISTINCT user_id) AS cohort_size
    FROM cohort_orders
    WHERE months_since_first = 0
    GROUP BY cohort_month
),
retention AS (
    SELECT
        co.cohort_month,
        co.months_since_first,
        COUNT(DISTINCT co.user_id) AS retained_users
    FROM cohort_orders co
    GROUP BY co.cohort_month, co.months_since_first
)
SELECT
    r.cohort_month,
    r.months_since_first,
    r.retained_users,
    cs.cohort_size,
    ROUND(r.retained_users * 100.0 / NULLIF(cs.cohort_size, 0), 2) AS retention_rate
FROM retention r
JOIN cohort_sizes cs ON r.cohort_month = cs.cohort_month
ORDER BY r.cohort_month, r.months_since_first;