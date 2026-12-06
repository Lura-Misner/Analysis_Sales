from config import DB_HOST, DB_USER, DB_PASSWORD, DB_NAME
import pandas as pd
import mysql.connector
from mysql.connector import Error

try:
    # Connect to database
    connection = mysql.connector.connect(
        host=DB_HOST,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME
    )

# ------------------------------------------------ Shipping Stats --------------------------------------
    # Orders Table, convert dates
    query = "SELECT * FROM Orders"
    orders_df = pd.read_sql(query, connection)
    orders_df['order_date'] = pd.to_datetime(orders_df['order_date'])
    orders_df['ship_date'] = pd.to_datetime(orders_df['ship_date'])

    # Add columns to help break down statistics further
    orders_df['shipping_days'] = (orders_df['ship_date'] - orders_df['order_date']).dt.days

    # Export to be used in Tableau
    orders_df.to_csv('../data/shipping_details.csv', index=False)

    shipping_analysis = orders_df.groupby('ship_mode')['shipping_days'].agg(['count', 'mean', 'min', 'max'])

    # Grab Region from OrderItems so we can Merge
    query = "SELECT order_id, region FROM OrderItems"
    order_regions = pd.read_sql(query, connection)
    orders_region = order_regions.drop_duplicates()

    # Merge the tables
    regional_shipping = orders_df.merge(
        orders_region,
        on = 'order_id',
        how = 'inner'
    )
    regional_shipping['same_day'] = (regional_shipping['shipping_days'] == 0)

    regional_shipping_analysis = regional_shipping.groupby(['region', 'ship_mode']).agg(
        order_count = ('order_id', 'count'),
        avg_shipping_days = ('shipping_days', 'mean'),
        min_shipping_days = ('shipping_days', 'min'),
        max_shipping_days = ('shipping_days', 'max'),
        same_day_percentage = ('same_day', 'mean')
    )

    # Multiply same day by 100 to convert to percentage
    regional_shipping_analysis['same_day_percentage'] *= 100


    # Profitability by Ship Mode for Tableau
    query = 'SELECT * FROM OrderItems'
    order_items_df = pd.read_sql(query, connection)

    shipmode_order_items = order_items_df.merge(
        orders_df[['order_id', 'ship_mode']],
        on = 'order_id',
        how = 'left'
    )

    shipmode_profitability_analysis = shipmode_order_items.groupby('ship_mode').agg(
        sum_sales = ('sales', 'sum'),
        sum_profit = ('profit', 'sum')
    )

    # SUM(oi.sales * oi.discount) / SUM(oi.sales) * 100 AS weighted_discount
    shipmode_profitability_analysis['weighted_profit_margin'] = (shipmode_profitability_analysis['sum_profit']
                                                                 / shipmode_profitability_analysis['sum_sales']) * 100

# ------------------------------------------------ Customer Stats ------------------------------
    # Set up and merge the tables we need
    query = 'SELECT * FROM Customer'
    customer_df = pd.read_sql(query, connection)

    customer_orders = orders_df.merge(
        customer_df,
        on = 'customer_id',
        how = 'left'
    )


    customer_oi = order_items_df.merge(
        customer_orders,
        on = 'order_id',
        how = 'left'
    )

    # Calculate total spending per customer
    customer_spending_analysis = customer_oi.groupby(['customer_id', 'customer_name']).agg(
        total_spent = ('sales', 'sum'),
        order_count = ('order_id', 'nunique')
    )

    # Average order cost per customer
    customer_spending_analysis['avg_order_value']= (customer_spending_analysis['total_spent'] / customer_spending_analysis['order_count'])

    # Rank customers by total spending
    customer_ranked = customer_spending_analysis.sort_values(
        by = 'total_spent',
        ascending = False
    ).reset_index(drop = True)

    # Calculate cumulative revenue
    total_revenue = customer_ranked['total_spent'].sum()

    customer_ranked['customer_rank'] = range(1, len(customer_ranked) + 1)
    customer_ranked['cumulative_revenue'] = (customer_ranked['total_spent'].cumsum())
    customer_ranked['cumulative_revenue_pct'] = (customer_ranked['cumulative_revenue'] / total_revenue) * 100
    customer_ranked['customer_pct'] = (customer_ranked['customer_rank'] / len(customer_ranked)) * 100

    # ------------------------------------------------ Sales & Products -------------------------------

    # Merging tables and exporting to csv to use in Tableau
    query = 'SELECT * FROM Products'
    products_df = pd.read_sql(query, connection)

    sales_analysis = order_items_df.merge(
        orders_df,
        on = 'order_id',
        how = 'left'
    )

    sales_analysis = sales_analysis.merge(
        products_df,
        on = 'product_key',
        how = 'left'
    )

    sales_analysis = sales_analysis.merge(
        customer_df,
        on = 'customer_id',
        how = 'left'
    )

    # Margins by Discount for each category
    discount_margin_query = """
    SELECT p.category, ROUND(oi.discount * 100, 0) AS discount,
        COUNT(*) AS line_items, SUM(oi.quantity) AS units_sold, ROUND(SUM(oi.sales), 2) AS sales,
        ROUND(SUM(oi.profit), 2) AS profit, ROUND(SUM(oi.profit) / SUM(oi.sales) * 100, 2) AS profit_margin
    FROM OrderItems oi
    JOIN Products p
    ON oi.product_key = p.product_key
    GROUP BY p.category, oi.discount
    ORDER BY p.category, oi.discount;
    """

    discount_margin_analysis = pd.read_sql(discount_margin_query, connection)

    # ------------------------------------------------ Returns -------------------------------
    # Add Returns to our Sales Analysis so we can look at return rates in comparison to other order statistics.
    query = 'SELECT * FROM Returns'
    returns_df = pd.read_sql(query, connection)

    # Prep table
    returns_df['is_returned'] = 1
    returns_df = returns_df[['order_id', 'is_returned']].drop_duplicates()

    # Merge into Sales Analysis
    sales_analysis = sales_analysis.merge(
        returns_df,
        on = 'order_id',
        how = 'left'
    )

    # Change the nulls from the join into 0s
    sales_analysis['is_returned'] = (sales_analysis['is_returned'].fillna(0).astype(int))

    # Are our highest-spending customers also our more profitable?
    customer_profitability = sales_analysis.groupby(['customer_id', 'customer_name']).agg(
        total_sales = ('sales', 'sum'),
        total_profit = ('profit', 'sum')
    ).reset_index()
    customer_profitability['profit_margin'] = (customer_profitability['total_profit'] / customer_profitability['total_sales'] * 100)


    # Export Used Tables to CSV (for Tableau)
    shipping_analysis.reset_index().to_csv('../data/shipping_analysis.csv', index=False)
    regional_shipping_analysis.reset_index().to_csv('../data/regional_shipping_analysis.csv', index=False)
    shipmode_profitability_analysis.reset_index().to_csv('../data/shipmode_profitability_analysis.csv', index=False)

    customer_spending_analysis.reset_index().to_csv('../data/customer_spending_analysis.csv', index=False)
    customer_ranked.reset_index().to_csv('../data/customer_revenue_concentration.csv', index=False)
    customer_profitability.reset_index().to_csv('../data/customer_profitability_analysis.csv', index=False)

    sales_analysis.to_csv('../data/sales_analysis.csv', index=False)
    discount_margin_analysis.to_csv('../data/discount_margin_by_category.csv', index=False)



except Error as e:
    print(f"Error connecting to MySQL: {e}")

finally:
    # Close the Connection
    if 'connection' in locals() and connection.is_connected():
        connection.close()
