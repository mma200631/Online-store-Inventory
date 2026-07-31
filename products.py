from database import get_connection

def add_product(product_name, price, stock_quantity ):
    conn= get_connection()
    cursor= conn.cursor()
    cursor.execute("""
            INSERT INTO products(product_name, price, stock_quantity)
                   VALUES(%s, %s, %s)

""", (product_name, price, stock_quantity))
    
    conn.commit()
    cursor.close()
    conn.close()
    print("Product added successfully!")


def get_products():
    conn= get_connection()
    cursor= conn.cursor()
    cursor.execute("""
        SELECT* FROM products
        ORDER BY product_id;
""")
    products = cursor.fetchall()
    cursor.close()
    conn.close()
    return products

def update_product(product_id, price, stock_quantity):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE products
        SET price = %s,
            stock_quantity = %s
        WHERE product_id = %s
    """, (price, stock_quantity, product_id))

    conn.commit()
    cursor.close()
    conn.close()

    print("Product updated successfully!")

def delete_product(product_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM products
        WHERE product_id = %s
    """, (product_id,))

    conn.commit()
    cursor.close()
    conn.close()

    print("Product deleted successfully!")




