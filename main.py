import mysql.connector
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Harsha_333",
    database="customer_db"
)
cursor = connection.cursor()
cursor.execute("SELECT * FROM customers")
rows = cursor.fetchall()
# print(rows)
name = input("Enter Customer Name: ")
email = input("Enter Email: ")
phone = input("Enter Phone Number: ")
city = input("Enter City: ")
query = """
INSERT INTO customers (customer_name, email, phone, city)
VALUES (%s, %s, %s, %s)
"""
values = (name, email, phone, city)
cursor.execute(query, values)
connection.commit()
print("Customer Added Successfully")
cursor.execute(query, values)
connection.commit()
print("Customer Added Successfully")
def view_customers():

    cursor.execute("SELECT * FROM customers")

    rows = cursor.fetchall()

    print("\n========== CUSTOMER LIST ==========\n")

    for row in rows:
        print(f"""
Customer ID : {row[0]}
Name        : {row[1]}
Email       : {row[2]}
Phone       : {row[3]}
City        : {row[4]}
-----------------------------------
""")
def search_customer():

    customer_id = input("Enter Customer ID: ")

    query = "SELECT * FROM customers WHERE customer_id=%s"

    cursor.execute(query, (customer_id,))

    row = cursor.fetchone()

    if row:

        print(f"""
Customer Found

Customer ID : {row[0]}
Name        : {row[1]}
Email       : {row[2]}
Phone       : {row[3]}
City        : {row[4]}
""")

    else:

        print("Customer Not Found")


# ------------------ UPDATE CUSTOMER ------------------

def update_customer():

    customer_id = input("Enter Customer ID: ")

    new_city = input("Enter New City: ")

    query = """
    UPDATE customers
    SET city=%s
    WHERE customer_id=%s
    """

    cursor.execute(query, (new_city, customer_id))

    connection.commit()

    print("Customer Updated Successfully")


# ------------------ DELETE CUSTOMER ------------------

def delete_customer():

    customer_id = input("Enter Customer ID: ")

    query = "DELETE FROM customers WHERE customer_id=%s"

    cursor.execute(query, (customer_id,))

    connection.commit()

    print("Customer Deleted Successfully")


# ------------------ MAIN MENU ------------------

while True:

    print("""
=================================
 Customer Management System
=================================

1. Add Customer
2. View Customers
3. Search Customer
4. Update Customer
5. Delete Customer
6. Exit

""")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        add_customer()

    elif choice == "2":
        view_customers()

    elif choice == "3":
        search_customer()

    elif choice == "4":
        update_customer()

    elif choice == "5":
        delete_customer()

    elif choice == "6":
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")

cursor.close()
connection.close()
    
