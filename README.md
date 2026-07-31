# Overview

As a software developer, I am learning how to build applications that use relational databases to store and manage data efficiently. This project helped me understand how Python communicates with a PostgreSQL database using SQL to perform common database operations.

The software is an **Online Store Inventory System** built with Python and PostgreSQL. It allows users to add and view products, add customers, create orders, and view detailed order information. The program connects to a PostgreSQL database using the `psycopg` library and uses SQL queries to insert, retrieve, update, and delete data. It also demonstrates SQL JOINs to combine information from multiple related tables.

To use the program, run `main.py` and choose an option from the menu to manage products, customers, and orders.

I wrote this software to improve my understanding of relational databases, SQL queries, and how to integrate a PostgreSQL database with a Python application.

**Software Demo Video:**  
[Software Demo Video](https://youtu.be/PVsyNCV_UUc)

# Relational Database

This project uses **PostgreSQL**, a relational database management system, to store and organize the application's data.

The database contains four related tables:

- **Products** – Stores product information such as name, price, and stock quantity.
- **Customers** – Stores customer details including name, email, and phone number.
- **Orders** – Stores customer orders, order dates, and order status.
- **Order_Items** – Connects orders and products, storing the quantity and price of each product in an order.

The tables are related using **primary keys** and **foreign keys**, allowing SQL JOIN queries to retrieve complete order information.

# Development Environment

## Tools
- Visual Studio Code
- PostgreSQL 18
- pgAdmin 4
- Git and GitHub
- Windows 11

## Programming Language and Libraries
- Python 3
- PostgreSQL
- psycopg

# Useful Websites

- https://www.postgresql.org/docs/
- https://www.psycopg.org/psycopg3/docs/
- https://docs.python.org/3/
- https://www.w3schools.com/sql/
- https://stackoverflow.com/

# Future Work

- Add options to update and delete customers and orders.
- Automatically calculate the total cost of an order instead of entering the price manually.
- Build a graphical user interface (GUI) or web interface for a better user experience.