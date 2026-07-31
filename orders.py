from database import get_connection

def create_order(customer_id, status):
    conn= get_connection()
    cursor= conn.cursor()
    cursor.execute("""
            INSERT INTO orders(customer_id, status)
                   VALUES(%s, %s)
                   RETURNING order_id;
""", (customer_id, status))
    order_id = cursor.fetchone()[0]

    conn.commit()
    cursor.close()
    conn.close()
    print("Order created successfully!")
    return order_id

def get_orders():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM orders
        ORDER BY order_id;
    """)

    orders = cursor.fetchall()

    cursor.close()
    conn.close()

    return orders

def add_order_item(order_id, product_id, quantity, price):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO order_items(order_id, product_id, quantity, price)
        VALUES(%s, %s, %s, %s)
    """, (order_id, product_id, quantity, price))

    conn.commit()
    cursor.close()
    conn.close()

    print("Order item added successfully!")


def get_order_details():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            o.order_id,
            c.first_name,
            c.last_name,
            p.product_name,
            oi.quantity,
            oi.price,
            o.status,
            o.order_date
        FROM orders o
        JOIN customers c
            ON o.customer_id = c.customer_id
        JOIN order_items oi
            ON o.order_id = oi.order_id
        JOIN products p
            ON oi.product_id = p.product_id
        ORDER BY o.order_id;
    """)

    orders = cursor.fetchall()

    cursor.close()
    conn.close()

    return orders
    