from database import get_connection

def add_customer(first_name, last_name, email,phone_number):
    conn= get_connection()
    cursor= conn.cursor()
    cursor.execute("""
            INSERT INTO customers(first_name, last_name, email, phone_number)
                   VALUES(%s,%s,%s, %s)
""", (first_name, last_name, email, phone_number))
    conn.commit()
    cursor.close()
    conn.close()
    print("Customer added successfully!")

def get_customers():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM customers
        ORDER BY customer_id;
    """)

    customers = cursor.fetchall()

    cursor.close()
    conn.close()

    return customers


