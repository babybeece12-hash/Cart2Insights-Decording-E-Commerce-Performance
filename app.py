import streamlit as st
from database import run_query

#sets the browser tab name and shows the cart icon
st.set_page_config(
    page_title="Cart2Insights",
    page_icon="🛒",
    layout="wide"
)
#Dashboard title and subheader
st.title("🛒 Cart2Insights")
st.subheader("E-Commerce Analytics Dashboard")

st.write(
    "An interactive dashboard to analyze "
    "sales, customers, sellers, delivery and customer experience."
)


tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
    "Business Overview",
    "Sales Analysis",
    "Customer Analysis",
    "Seller & Product Analysis",
    "Delivery Analysis",
    "Customer Experience"
])




# 1. BUSINESS OVERVIEW
with tab1:

    st.header("Business Overview")

    query = """
    SELECT
        (SELECT SUM(payment_value) FROM df4_order_payments) AS revenue,
        (SELECT COUNT(DISTINCT order_id) FROM df6_orders) AS total_orders,
        (SELECT COUNT(DISTINCT customer_unique_id) FROM df1_customers) AS customers,
        (SELECT COUNT(DISTINCT seller_id) FROM df8_sellers) AS sellers,
        (SELECT AVG(review_score) FROM df5_order_reviews) AS avg_review,
        (SELECT SUM(payment_value) / COUNT(DISTINCT order_id)
         FROM df4_order_payments) AS avg_order_value
    """

    df = run_query(query)

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Revenue", f"₹{df['revenue'][0]:,.2f}")
    col2.metric("Total Orders", f"{df['total_orders'][0]:,}")
    col3.metric("Total Customers", f"{df['customers'][0]:,}")

    col4, col5, col6 = st.columns(3)

    col4.metric("Total Sellers", f"{df['sellers'][0]:,}")
    col5.metric("Average Order Value", f"₹{df['avg_order_value'][0]:,.2f}")
    col6.metric("Average Review Score", round(df['avg_review'][0], 2))



   
# 2. SALES ANALYSIS
with tab2:

    st.header("Sales Analysis")

    # Monthly Revenue Trend
    st.subheader("1. Monthly Revenue Trend")

    query = """
    SELECT
        TO_CHAR(DATE_TRUNC('month', o.order_purchase_timestamp), 'Mon YYYY') AS month,
        SUM(p.payment_value) AS monthly_revenue
    FROM df6_orders o
    JOIN df4_order_payments p ON o.order_id = p.order_id
    GROUP BY DATE_TRUNC('month', o.order_purchase_timestamp)
    ORDER BY DATE_TRUNC('month', o.order_purchase_timestamp)
    """

    data = run_query(query)
    st.line_chart(data.set_index("month")["monthly_revenue"])

    # Revenue by Category
    st.subheader("2. Revenue by Category")

    query = """
    SELECT
        COALESCE(ct.product_category_name_english,
                 p.product_category_name) AS category,
        SUM(oi.price) AS revenue
    FROM df3_order_items oi
    JOIN df7_products p ON oi.product_id = p.product_id
    LEFT JOIN df9_category_translation ct
        ON p.product_category_name = ct.product_category_name
    GROUP BY category
    ORDER BY revenue DESC
    LIMIT 10
    """

    data = run_query(query)
    st.bar_chart(data.set_index("category")["revenue"])

    # Top Selling Products
    st.subheader("3. Top Selling Products")

    query = """
    SELECT
        product_id,
        COUNT(*) AS units_sold
    FROM df3_order_items
    GROUP BY product_id
    ORDER BY units_sold DESC
    LIMIT 10
    """

    data = run_query(query)
    st.bar_chart(data.set_index("product_id")["units_sold"])

    # Sales by Location
    st.subheader("4. Sales by Location")

    query = """
    SELECT
        c.customer_state,
        SUM(oi.price) AS total_sales
    FROM df3_order_items oi
    JOIN df6_orders o ON oi.order_id = o.order_id
    JOIN df1_customers c ON o.customer_id = c.customer_id
    GROUP BY c.customer_state
    ORDER BY total_sales DESC
    LIMIT 10
    """

    data = run_query(query)
    st.bar_chart(data.set_index("customer_state")["total_sales"])



# 3. CUSTOMER ANALYSIS
with tab3:

    st.header("Customer Analysis")

    # Customer Distribution
    st.subheader("1. Customer Distribution")

    query = """
    SELECT
        customer_state,
        COUNT(DISTINCT customer_unique_id) AS total_customers
    FROM df1_customers
    GROUP BY customer_state
    ORDER BY total_customers DESC
    LIMIT 10
    """

    data = run_query(query)
    st.bar_chart(data.set_index("customer_state")["total_customers"])

    # Customer Spending
    st.subheader("2. Customer Spending")

    query = """
    SELECT
        c.customer_unique_id,
        SUM(oi.price) AS total_spending
    FROM df1_customers c
    JOIN df6_orders o ON c.customer_id = o.customer_id
    JOIN df3_order_items oi ON o.order_id = oi.order_id
    GROUP BY c.customer_unique_id
    ORDER BY total_spending DESC
    LIMIT 10
    """

    data = run_query(query)
    st.bar_chart(data.set_index("customer_unique_id")["total_spending"])

    # Repeat vs New Customers
    st.subheader("3. Repeat vs New Customers")

    query = """
    WITH customer_orders AS (
        SELECT
            c.customer_unique_id,
            COUNT(DISTINCT o.order_id) AS total_orders
        FROM df1_customers c
        JOIN df6_orders o ON c.customer_id = o.customer_id
        GROUP BY c.customer_unique_id
    )
    SELECT
        CASE
            WHEN total_orders > 1 THEN 'Repeat Customers'
            ELSE 'New Customers'
        END AS customer_type,
        COUNT(*) AS total_customers
    FROM customer_orders
    GROUP BY customer_type
    """

    data = run_query(query)
    st.bar_chart(data.set_index("customer_type")["total_customers"])

    # Top Customers
    st.subheader("4. Top Customers")

    query = """
    SELECT
        c.customer_unique_id,
        COUNT(DISTINCT o.order_id) AS total_orders,
        SUM(oi.price) AS total_spending
    FROM df1_customers c
    JOIN df6_orders o ON c.customer_id = o.customer_id
    JOIN df3_order_items oi ON o.order_id = oi.order_id
    GROUP BY c.customer_unique_id
    ORDER BY total_spending DESC
    LIMIT 10
    """

    data = run_query(query)
    st.bar_chart(data.set_index("customer_unique_id")["total_spending"])


# 4. SELLER & PRODUCT ANALYSIS
with tab4:

    st.header("Seller & Product Analysis")

    # Top Sellers
    st.subheader("1. Top Sellers")

    query = """
    SELECT
        seller_id,
        COUNT(DISTINCT order_id) AS total_orders
    FROM df3_order_items
    GROUP BY seller_id
    ORDER BY total_orders DESC
    LIMIT 10
    """

    data = run_query(query)
    st.bar_chart(data.set_index("seller_id")["total_orders"])

    # Seller Revenue
    st.subheader("2. Seller Revenue")

    query = """
    SELECT
        seller_id,
        SUM(price) AS seller_revenue
    FROM df3_order_items
    GROUP BY seller_id
    ORDER BY seller_revenue DESC
    LIMIT 10
    """

    data = run_query(query)
    st.bar_chart(data.set_index("seller_id")["seller_revenue"])

    # Product / Category Performance
    st.subheader("3. Product / Category Performance")

    query = """
    SELECT
        COALESCE(ct.product_category_name_english,
                 p.product_category_name) AS category,
        COUNT(*) AS units_sold
    FROM df3_order_items oi
    JOIN df7_products p ON oi.product_id = p.product_id
    LEFT JOIN df9_category_translation ct
        ON p.product_category_name = ct.product_category_name
    GROUP BY category
    ORDER BY units_sold DESC
    LIMIT 10
    """

    data = run_query(query)
    st.bar_chart(data.set_index("category")["units_sold"])

    # Seller Ratings
    st.subheader("4. Seller Ratings")

    query = """
    SELECT
        oi.seller_id,
        ROUND(AVG(r.review_score)::numeric, 2) AS average_rating
    FROM df3_order_items oi
    JOIN df5_order_reviews r ON oi.order_id = r.order_id
    GROUP BY oi.seller_id
    ORDER BY average_rating DESC
    LIMIT 10
    """

    data = run_query(query)
    st.bar_chart(data.set_index("seller_id")["average_rating"])

    
    

# 5. DELIVERY ANALYSIS
with tab5:

    st.header("Delivery Analysis")

    # Average Delivery Time
    st.subheader("1. Average Delivery Time")

    query = """
    SELECT
        ROUND(AVG(delivery_days)::numeric, 2) AS average_delivery_days
    FROM df6_orders
    WHERE delivery_days IS NOT NULL
    """

    data = run_query(query)
    st.metric("Average Delivery Days",
              f"{data['average_delivery_days'][0]} days")

    # On-time vs Delayed Orders
    st.subheader("2. On-time vs Delayed Orders")

    query = """
    SELECT
        CASE
            WHEN delivery_delay > 0 THEN 'Delayed'
            ELSE 'On-time'
        END AS delivery_status,
        COUNT(DISTINCT order_id) AS total_orders
    FROM df6_orders
    WHERE delivery_delay IS NOT NULL
    GROUP BY delivery_status
    """

    data = run_query(query)
    st.bar_chart(data.set_index("delivery_status")["total_orders"])

    # Delivery Performance by Location
    st.subheader("3. Delivery Performance by Location")

    query = """
    SELECT
        c.customer_state,
        ROUND(AVG(o.delivery_days)::numeric, 2) AS average_delivery_days
    FROM df6_orders o
    JOIN df1_customers c ON o.customer_id = c.customer_id
    WHERE o.delivery_days IS NOT NULL
    GROUP BY c.customer_state
    ORDER BY average_delivery_days
    """

    data = run_query(query)
    st.bar_chart(data.set_index("customer_state")["average_delivery_days"])

    # Delivery Delay vs Review Score
    st.subheader("4. Delivery Delay vs Review Score")

    query = """
    SELECT
        CASE
            WHEN o.delivery_delay > 0 THEN 'Delayed'
            ELSE 'On-time'
        END AS delivery_status,
        ROUND(AVG(r.review_score)::numeric, 2) AS average_review_score
    FROM df6_orders o
    JOIN df5_order_reviews r ON o.order_id = r.order_id
    WHERE o.delivery_delay IS NOT NULL
    GROUP BY delivery_status
    """

    data = run_query(query)
    st.bar_chart(data.set_index("delivery_status")["average_review_score"])



# 6. CUSTOMER EXPERIENCE
with tab6:

    st.header("Customer Experience")

    # Review Score Distribution
    st.subheader("1. Review Score Distribution")

    query = """
    SELECT
        review_score,
        COUNT(*) AS total_reviews
    FROM df5_order_reviews
    GROUP BY review_score
    ORDER BY review_score
    """

    data = run_query(query)
    st.bar_chart(data.set_index("review_score")["total_reviews"])

    # Reviews by Category
    st.subheader("2. Reviews by Category")

    query = """
    SELECT
        COALESCE(ct.product_category_name_english,
                 p.product_category_name) AS category,
        ROUND(AVG(r.review_score)::numeric, 2) AS average_review_score
    FROM df5_order_reviews r
    JOIN df3_order_items oi ON r.order_id = oi.order_id
    JOIN df7_products p ON oi.product_id = p.product_id
    LEFT JOIN df9_category_translation ct
        ON p.product_category_name = ct.product_category_name
    GROUP BY category
    ORDER BY average_review_score DESC
    LIMIT 10
    """

    data = run_query(query)
    st.bar_chart(data.set_index("category")["average_review_score"])

    # Rating vs Delivery Performance
    st.subheader("3. Rating vs Delivery Performance")

    query = """
    SELECT
        r.review_score,
        COUNT(*) AS total_reviews
    FROM df6_orders o
    JOIN df5_order_reviews r ON o.order_id = r.order_id
    WHERE o.delivery_delay IS NOT NULL
    GROUP BY r.review_score
    ORDER BY r.review_score
    """

    data = run_query(query)
    st.bar_chart(data.set_index("review_score")["total_reviews"])
