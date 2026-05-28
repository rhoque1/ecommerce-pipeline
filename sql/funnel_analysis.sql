WITH user_funnel AS (
    SELECT
        user_id,
        MAX(CASE WHEN event_type = 'page_view' THEN 1 ELSE 0 END) AS reached_page_view,
        MAX(CASE WHEN event_type = 'product_view' THEN 1 ELSE 0 END) AS reached_product_view,
        MAX(CASE WHEN event_type = 'add_to_cart' THEN 1 ELSE 0 END) AS reached_cart,
        MAX(CASE WHEN event_type = 'begin_checkout' THEN 1 ELSE 0 END) AS reached_checkout,
        MAX(CASE WHEN event_type = 'add_payment_info' THEN 1 ELSE 0 END) AS reached_payment,
        MAX(CASE WHEN event_type = 'purchase' THEN 1 ELSE 0 END) AS purchased
    FROM events
    GROUP BY user_id
),
funnel_counts AS (
    SELECT
        SUM(reached_page_view) AS page_view_users,
        SUM(reached_product_view) AS product_view_users,
        SUM(reached_cart) AS cart_users,
        SUM(reached_checkout) AS checkout_users,
        SUM(reached_payment) AS payment_users,
        SUM(purchased) AS purchased_users
    FROM user_funnel
)
SELECT
    'page_view' AS funnel_stage,
    page_view_users AS users,
    100.0 AS conversion_rate
FROM funnel_counts

UNION ALL

SELECT
    'product_view',
    product_view_users,
    ROUND(product_view_users * 100.0 / NULLIF(page_view_users, 0), 2)
FROM funnel_counts

UNION ALL

SELECT
    'add_to_cart',
    cart_users,
    ROUND(cart_users * 100.0 / NULLIF(page_view_users, 0), 2)
FROM funnel_counts

UNION ALL

SELECT
    'begin_checkout',
    checkout_users,
    ROUND(checkout_users * 100.0 / NULLIF(page_view_users, 0), 2)
FROM funnel_counts

UNION ALL

SELECT
    'add_payment_info',
    payment_users,
    ROUND(payment_users * 100.0 / NULLIF(page_view_users, 0), 2)
FROM funnel_counts

UNION ALL

SELECT
    'purchase',
    purchased_users,
    ROUND(purchased_users * 100.0 / NULLIF(page_view_users, 0), 2)
FROM funnel_counts

ORDER BY conversion_rate DESC;