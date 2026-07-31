from database import create_tables
from products import  add_product,get_products
from customers import add_customer, get_customers
from orders import create_order, get_orders, add_order_item, get_order_details

create_tables()

while True:
    print("\n------OLINE INVENTORY STORE-------")
    print("1: Add Product")
    print("2: View Products")
    print("3: Add customer")
    print("4: Create Order")
    print("5: View Orders")
    print("6: View Order details")
    print("7: Exit")

    choice= input("Enter your choice: ")
    if choice== "1":
        product_name = input("Enter product name: ")
        price = float(input("Enter product price: "))
        stock_quantity = int(input("Enter stock quantity: "))

        add_product(product_name, price, stock_quantity)
        print("Product added successfully!")


    elif choice== "2":
       
        products = get_products()

        if not products:
            print("No products found.")

        else:
            print("\n----- PRODUCT LIST -----")
            print(f"{'ID':<5}{'Name':<20}{'Price':<15}{'Stock'}")
            print("-" * 50)

            for product in products:
                print(f"{product[0]:<5}{product[1]:<20}{product[2]:<15}{product[3]}")



    elif choice== "3":
        first_name = input("Enter first name: ")
        last_name = input("Enter last name: ")
        email = input("Enter email: ")
        phone_number = input("Enter phone number: ")

        add_customer(first_name, last_name, email, phone_number)

        print("Customer added successfully!")

    elif choice== "4":
        customer_id = int(input("Enter customer ID: "))
        status = input("Enter order status (Pending/Completed): ")

        order_id = create_order(customer_id, status)

        print(f"Order {order_id} created successfully!")

        while True:
            product_id = int(input("Enter product ID: "))
            quantity = int(input("Enter quantity: "))
            price = float(input("Enter product price: "))

            add_order_item(order_id, product_id, quantity, price)

            another = input("Add another product? (y/n): ").lower()

            if another != "y":
                break
    
    elif choice== "5":
        orders = get_orders()

        if not orders:
            print("No orders found.")

        else:
            print("\n----- ORDERS -----")
            print(f"{'Order ID':<10}{'Customer':<12}{'Date':<25}{'Status'}")
            print("-" * 60)

            for order in orders:
                print(f"{order[0]:<10}{order[1]:<12}{order[2]!s:<25}{order[3]}")
    

    elif choice== "6":
        orders= get_order_details()

        if not orders:
            print("No order details found.")
        else:
             print("\n----- ORDER DETAILS -----")
        print(f"{'Order':<8}{'Customer':<20}{'Product':<20}{'Qty':<8}{'Price':<10}{'Status'}")
        print("-" * 80)

        for order in orders:
            customer = f"{order[1]} {order[2]}"

            print(
                f"{order[0]:<8}"
                f"{customer:<20}"
                f"{order[3]:<20}"
                f"{order[4]:<8}"
                f"{order[5]:<10}"
                f"{order[6]}"
            )
    
    elif choice == "7":
        print("Goodbye!")
        break
    
    else:
        print("Invalid choice. Please try again.")
        
