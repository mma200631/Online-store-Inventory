import psycopg

def get_connection():
        return psycopg.connect(
            host="localhost",
            dbname="online_store",
            user="postgres",
            password="ChidinmaOkpanachi2006",
            port=5432
        )


def create_products_table():
    conn = get_connection()
    cursor= conn.cursor()
    cursor.execute("""
            CREATE TABLE IF NOT EXISTS products(
                   product_id SERIAL PRIMARY KEY,
                   product_name VARCHAR(100) NOT NULL,
                   price NUMERIC(10,2)NOT NULL,
                   stock_quantity INT NOT NULL
                   );
""")
    conn.commit()
    cursor.close()
    conn.close()
    print("Product Table created sucessfully!")

def create_customers_table():
     conn= get_connection()
     cursor= conn.cursor()
     cursor.execute("""
            CREATE TABLE IF NOT EXISTS customers(
                    customer_id SERIAL PRIMARY KEY,
                    first_name VARCHAR(50) NOT NULL,
                    last_name VARCHAR(50) NOT NULL,
                    email VARCHAR(100) NOT NULL UNIQUE,
                    phone_number VARCHAR(30) NOT NULL
                    );
""")
     conn.commit()
     cursor.close()
     conn.close()
     print("Customer Table created successfully!")

def create_orders_table():
     conn= get_connection()
     cursor= conn.cursor()
     cursor.execute("""
            CREATE TABLE IF NOT EXISTS orders(
                    order_id SERIAL PRIMARY KEY,
                    customer_id INT NOT NULL REFERENCES customers(customer_id),
                    order_date TIMESTAMP NOT NULL DEFAULT NOW(),
                    status VARCHAR(20) DEFAULT 'pending'
                    );
""")
     conn.commit()
     cursor.close()
     conn.close()
     print("Order Table created successfully!")

def create_order_items_table():
     conn= get_connection()
     cursor= conn.cursor()
     cursor.execute("""
            CREATE TABLE IF NOT EXISTS order_items(
                    order_item_id SERIAL PRIMARY KEY,
                    order_id INT NOT NULL REFERENCES orders(order_id),
                    product_id INT NOT NULL REFERENCES products(product_id),
                    quantity INT NOT NULL,
                    price NUMERIC(10,2) NOT NULL
                    );

""")
     conn.commit()
     cursor.close()
     conn.close()
     print("Order Items Table created successfully!")

def create_tables():
    create_products_table()
    create_customers_table()
    create_orders_table()
    create_order_items_table()
    
     
    