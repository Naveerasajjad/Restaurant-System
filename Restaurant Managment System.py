print("""
************************************************

        🎊Restaurant Managment System🎊

************************************************
""")

print("""
🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟

      🍴 Naveera's Restaurant 🍴

🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟
""")

customers = []

tables = {
    1: 0,
    2: 0,
    3: 1,
    4: 0,
    5: 2
}

menu = {
    "Burger": 500,
    "Pizza": 1500,
    "Fries": 200,
    "Pasta": 800,
    "Wings": 400,
    "Drink": 200
}

discount_items = {
    "Pizza": 10,
    "Pasta": 5
}


def add_customer():
    name = input("Enter Customer Name: ")
    phone = input("Enter Phone Number: ")

    ee = {
        "Name": name,
        "Phone": phone
    }

    customers.append(ee)
    print("\nCustomer Added Successfully!")


def show_customers():
    print("\nCUSTOMER LIST")

    if len(customers) == 0:
        print("No customers added!")

    else:
        for i, customer in enumerate(customers, start=1):
            print(i, ".", customer["Name"],
                  "- Phone:", customer["Phone"])


def show_tables():
    print("\nTABLE STATUS")

    for table_no, status in tables.items():

        if status == 0:
            print("Table", table_no, ": Available")

        elif status == 1:
            print("Table", table_no, ": Reserved")

        else:
            print("Table", table_no, ": Booked")


def show_menu():
    print("\nMENU")

    for item, price in menu.items():

        if item in discount_items:
            discount = discount_items[item]

            print(item, "- Rs", price,
                  "(", discount, "% Off )")

        else:
            print(item, "- Rs", price)


def book_table():
    show_tables()

    table = int(input("\nEnter table number to book: "))

    if table in tables:

        if tables[table] == 0:
            tables[table] = 2
            print("Table booked successfully!")

        else:
            print("Table is not available!")

    else:
        print("Invalid table number!")


def order_food():
    show_menu()

    total_bill = 0

    while True:

        item = input("\nEnter item name (or type done): ")

        if item.lower() == "done":
            break

        if item in menu:

            price = menu[item]

            if item in discount_items:

                discount = discount_items[item]

                discount_amount = price * discount / 100

                final_price = price - discount_amount

                print(discount,
                      "% discount applied on", item)

            else:
                final_price = price

            total_bill = total_bill + final_price

            print(item, "added successfully!")
            print("Price = Rs", final_price)

        else:
            print("Item not found!")

    print("\nFINAL BILL")
    print("Total Bill = Rs", total_bill)


while True:

    print("\nRESTAURANT MANAGEMENT SYSTEM")

    print("1. Add Customer")
    print("2. Show Customer")
    print("3. Show Tables")
    print("4. Book Table")
    print("5. Show Menu")
    print("6. Order Food")
    print("7. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        add_customer()

    elif choice == "2":
        show_customers()

    elif choice == "3":
        show_tables()

    elif choice == "4":
        book_table()

    elif choice == "5":
        show_menu()

    elif choice == "6":
        order_food()

    elif choice == "7":
        print("\nThank You For Visiting!")
        break

    else:
        print("Invalid Choice!")