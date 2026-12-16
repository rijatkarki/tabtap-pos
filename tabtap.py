"""TabTap restaurant POS demo by Rijat Karki."""

import random
from tkinter import messagebox
from datetime import datetime
import json
import re

def load_customers():
    customers = {}
    try:
        with open("file1.json", "r") as file:
            data = json.load(file)
        if (isinstance(data, dict)):
            for phone, info in data.items():
                if (isinstance(phone, str) and len(phone) == 10 and phone.isdigit()):
                    if (isinstance(info, list) and len(info) >= 2):
                        if (isinstance(info[0], str) and info[0].strip() != ""):
                            if (type(info[1]) == int and info[1] >= 0):
                                if (len(info) == 2):
                                    info.append("")
                                if (len(info) >= 3 and isinstance(info[2], str)):
                                    customers[phone] = info[:3]
    except (OSError, ValueError, TypeError):
        print("No saved customers found. Starting empty.")
    return customers

def save_customers(customers):
    try:
        with open("file1.json", "w") as file:
            json.dump(customers, file, indent=4)
        print("Customers saved.")
    except OSError:
        print("Sorry, customers could not be saved.")

def get_choice(maxChoice):
    choice = -1
    while (choice < 0) or (choice > maxChoice):
        try:
            choice = int(input("Enter your choice: ").strip())
            if (choice < 0) or (choice > maxChoice):
                print(f"Please enter a number from 0 to {maxChoice}.")
        except ValueError:
            print("Please enter a whole number.")
    return choice

def get_quantity():
    quantity = 0
    while (quantity <= 0):
        try:
            quantity = int(input("Enter quantity: ").strip())
            if (quantity <= 0):
                print("Please enter a quantity greater than 0.")
        except ValueError:
            print("Please enter a whole number.")
    return quantity

def main_menu():
    print("\n=================================")
    print("         TabTap Main Menu")
    print("=================================")
    print("1 - Order Food")
    print("2 - View Food Menu")
    print("3 - View Order Total")
    print("4 - Finish Order")
    print("5 - Manage Customers")
    print("0 - Exit")
    print("---------------------------------")

def loyalty_menu():
    print("\n===== Manage Customers =====")
    print("1 - View Customers")
    print("2 - Add Customer")
    print("3 - Update Customer")
    print("4 - Delete Customer")
    print("5 - Search Customer")
    print("0 - Back")

def get_phone():
    phone = ""
    while (len(phone) != 10) or (not phone.isdigit()):
        phone = input("Enter 10-digit phone number: ").strip()
        if (len(phone) != 10) or (not phone.isdigit()):
            print("Please enter exactly 10 numbers.")
    return phone

def get_last_name():
    lastName = ""
    while (lastName == ""):
        lastName = input("Enter last name: ").strip().title()
        if (lastName == ""):
            print("Last name cannot be empty.")
    return lastName

def get_points():
    points = -1
    while (points < 0):
        try:
            points = int(input("Enter points: ").strip())
            if (points < 0):
                print("Points cannot be negative.")
        except ValueError:
            print("Please enter a whole number.")
    return points

def manage_customers(customers):
    choice = -1
    while (choice != 0):
        loyalty_menu()
        choice = get_choice(5)

        if (choice == 1):
            if (len(customers) == 0):
                print("No customers found.")
            else:
                print(f"{'Phone':<15}{'Last Name':<15}{'Points':<10}")
                for phone, info in customers.items():
                    print(f"{phone:<15}{info[0]:<15}{info[1]:<10}")

        elif (choice == 2):
            phone = get_phone()
            if (phone in customers):
                print("Customer already exists.")
            else:
                lastName = get_last_name()
                customers[phone] = [lastName, 0, ""]
                print("Customer added with 0 points.")

        elif (choice == 3):
            phone = get_phone()
            if (phone in customers):
                print("1 - Change Last Name")
                print("2 - Change Points")
                print("0 - Cancel")
                update = get_choice(2)
                if (update == 1):
                    customers[phone][0] = get_last_name()
                    print("Last name updated.")
                elif (update == 2):
                    customers[phone][1] = get_points()
                    print("Points updated.")
                else:
                    print("Update canceled.")
            else:
                print("Customer not found.")

        elif (choice == 4):
            phone = get_phone()
            if (phone in customers):
                answer = messagebox.askyesno(
                    "TabTap", "Delete this customer?"
                )
                if (answer == True):
                    del customers[phone]
                    print("Customer deleted.")
                else:
                    print("Delete canceled.")
            else:
                print("Customer not found.")

        elif (choice == 5):
            phone = get_phone()
            if (phone in customers):
                print(f"Last name: {customers[phone][0]}")
                print(f"Points: {customers[phone][1]}")
                print(f"Last visit: {customers[phone][2]}")
            else:
                print("Customer not found.")

def show_menu(ordering=False):
    print("\n=================================")
    print("          TabTap Menu")
    print("=================================")
    print("1 - Chicken Dumplings      $10.00")
    print("2 - Veggie Noodles         $12.00")
    print("3 - Butter Chicken          $9.00")
    print("4 - Samosa                  $5.00")
    print("5 - Chicken Curry          $16.00")
    print("6 - Goat Curry             $19.00")
    print("7 - Chicken Biryani        $17.00")
    print("8 - Veggie Biryani         $14.00")
    if (ordering == True):
        print("9 - Quick Pay")
        print("0 - Back to Main Menu")
    print("---------------------------------")

def calc_tax(subtotal):
    tax = subtotal * 0.10
    return tax

def show_total(subtotal):
    tax = calc_tax(subtotal)
    total = subtotal + tax
    print("\nCurrent Order Total")
    print(f"Subtotal: ${subtotal:.2f}")
    print(f"Tax:      ${tax:.2f}")
    print(f"Total:    ${total:.2f}")

def order_food(foodNames, orderItems, subtotal):
    userIn = -1
    itemName = ""
    itemPrice = 0.0
    quantity = 0
    itemTotal = 0.0
    quickPay = False

    while (userIn != 0) and (userIn != 9):
        show_menu(True)
        userIn = get_choice(9)
        itemPrice = 0.0

        if (userIn == 1):
            itemName = "Chicken Dumplings"
            itemPrice = 10.00
        elif (userIn == 2):
            itemName = "Veggie Noodles"
            itemPrice = 12.00
        elif (userIn == 3):
            itemName = "Butter Chicken"
            itemPrice = 9.00
        elif (userIn == 4):
            itemName = "Samosa"
            itemPrice = 5.00
        elif (userIn == 5):
            itemName = "Chicken Curry"
            itemPrice = 16.00
        elif (userIn == 6):
            itemName = "Goat Curry"
            itemPrice = 19.00
        elif (userIn == 7):
            itemName = "Chicken Biryani"
            itemPrice = 17.00
        elif (userIn == 8):
            itemName = "Veggie Biryani"
            itemPrice = 14.00
        elif (userIn == 9):
            quickPay = True
        elif (userIn == 0):
            print("Returning to Main Menu.")

        if (itemPrice > 0):
            quantity = get_quantity()
            itemTotal = itemPrice * quantity
            subtotal += itemTotal
            if (itemName in foodNames):
                orderItems.append(
                    f"{quantity} x {itemName} - ${itemTotal:.2f}"
                )
            print(f"Added: {quantity} x {itemName}")
            print(f"Subtotal: ${subtotal:.2f}")

    return subtotal, quickPay

def save_receipt(receipt):
    try:
        with open("TabTap_receipts.txt", "a", encoding="utf-8") as receiptFile:
            receiptFile.write(receipt + "\n")
        print("Receipt saved in TabTap_receipts.txt")
    except OSError:
        print("Sorry, the receipt could not be saved.")

def days_since_visit(lastVisit):
    if (lastVisit == ""):
        return -1
    try:
        oldDate = datetime.strptime(lastVisit, "%Y-%m-%d").date()
        days = (datetime.now().date() - oldDate).days
        if (days < 0):
            return -1
        return days
    except ValueError:
        return -1

def find_member(customers):
    phone = get_phone()
    lastName = get_last_name()
    newCustomer = False

    if (phone in customers):
        if (customers[phone][0].lower() == lastName.lower()):
            return phone, newCustomer
        else:
            print("Phone and last name do not match.")
            return "", newCustomer
    else:
        customers[phone] = [lastName, 0, ""]
        newCustomer = True
        return phone, newCustomer

def check_coupon(foodTotal, customers, phone):
    coupon = 0.0
    if (phone != "" and customers[phone][2] == "" and foodTotal >= 5):
        print("\nWelcome Coupon: TAPTAB2026 ($5 off)")
        code = input("Enter coupon code (Enter to skip): ").strip().upper()
        if (re.search(r"^TAPTAB2026$", code)):
            coupon = 5.00
            print("Coupon accepted!")
        elif (code != ""):
            print("Invalid coupon code.")
    return coupon

def checkout(subtotal, customers):
    phone = ""
    newCustomer = False
    pointsUsed = 0
    reward = 0.0
    earned = 0
    pointsLeft = 0

    answer = messagebox.askyesno(
        "TabTap 🎁", "Would you like to join or use TabTap Loyalty Rewards?"
    )
    if (answer == True):
        phone, newCustomer = find_member(customers)

    if (phone != ""):
        points = customers[phone][1]
        print("\n====================================")
        print("        TabTap Loyalty Rewards")
        print("====================================")

        if (newCustomer == True):
            print("Welcome! Your rewards account is ready.")
            print("Earn 1 point for each $1 spent.")
            print("100 points = $10 off.")
        else:
            print(f"Welcome back, {customers[phone][0]}!")
            print(f"Available points: {points}")
            days = days_since_visit(customers[phone][2])
            if (days == -1):
                print("Welcome to TabTap Loyalty Rewards!")
            else:
                print(f"Last visit: {days} days ago")

        # Use reward points at checkout
        pointsUsed = (points // 100) * 100
        if (pointsUsed > 400):
            pointsUsed = 400
        while (pointsUsed > 0) and (pointsUsed / 10 > subtotal):
            pointsUsed -= 100
        reward = pointsUsed / 10

        if (reward > 0):
            print("Eligible points are used automatically.")
            print(f"Reward: {pointsUsed} points = ${reward:.2f} off")
        elif (newCustomer == False):
            print("No reward discount available yet.")
        print("------------------------------------")

    foodTotal = subtotal - reward
    coupon = check_coupon(foodTotal, customers, phone)
    foodTotal = foodTotal - coupon
    tax = calc_tax(foodTotal)
    total = foodTotal + tax

    # Give 1 point for each full dollar paid
    if (phone != ""):
        earned = int(foodTotal)
        customers[phone][1] = customers[phone][1] - pointsUsed + earned
        customers[phone][2] = datetime.now().strftime("%Y-%m-%d")
        pointsLeft = customers[phone][1]

    return reward, coupon, tax, total, pointsUsed, earned, pointsLeft

def finish_order(subtotal, orderItems, orderType, customers):
    if (subtotal > 0):
        reward, coupon, tax, total, used, earned, balance = checkout(
            subtotal, customers
        )

        orderNumber = random.randint(1000, 9999)
        orderDate = datetime.now().strftime("%m/%d/%Y %I:%M %p")
        receipt = "=================================\n"
        receipt += "             TabTap\n"
        receipt += "=================================\n"
        receipt += f"Order number:   {orderNumber}\n"
        receipt += f"Date and time:  {orderDate}\n"
        receipt += f"Order type:     {orderType}\n"
        receipt += "---------------------------------\n"

        for item in orderItems:
            receipt += item + "\n"

        receipt += "---------------------------------\n"
        receipt += f"{'Subtotal:':<19}${subtotal:.2f}\n"
        receipt += f"{'Loyalty off:':<19}-${reward:.2f}\n"
        receipt += f"{'Coupon off:':<19}-${coupon:.2f}\n"
        receipt += f"{'Tax:':<19}${tax:.2f}\n"
        receipt += f"{'Total:':<19}${total:.2f}\n"
        receipt += f"{'Points used:':<19}{used}\n"
        receipt += f"{'Points earned:':<19}{earned}\n"
        receipt += f"{'Points balance:':<19}{balance}\n"
        receipt += "=================================\n"
        receipt += "          Thank you!\n"
        receipt += "=================================\n"

        print("\n" + receipt)
        save_receipt(receipt)
    else:
        print("No items were ordered.")

def main():
    title = "TabTap"
    userIn = -1
    subtotal = 0.0
    userYN = False
    orderType = ""
    orderItems = []
    quickPay = False

    customers = load_customers()
    foodNames = ["Chicken Dumplings", "Veggie Noodles",
                 "Butter Chicken", "Samosa",
                 "Chicken Curry", "Goat Curry",
                 "Chicken Biryani", "Veggie Biryani"]

    messagebox.showinfo(
        title, "Powered by TabTap! 🍛 Ready for customer order."
    )
    userYN = messagebox.askyesno(title, "Is this order for takeout?")
    if (userYN == True):
        orderType = "Takeout"
    else:
        orderType = "Dine-in"
    messagebox.showinfo(title, f"Order type: {orderType}")

    while (userIn != 4) and (userIn != 0):
        main_menu()
        userIn = get_choice(5)

        if (userIn == 1):
            subtotal, quickPay = order_food(foodNames, orderItems, subtotal)
            if (quickPay == True):
                if (subtotal > 0):
                    finish_order(subtotal, orderItems, orderType, customers)
                    userIn = 4
                else:
                    print("Please order food before Quick Pay.")
                    quickPay = False

        elif (userIn == 2):
            show_menu()
        elif (userIn == 3):
            show_total(subtotal)
        elif (userIn == 4):
            if (subtotal > 0):
                finish_order(subtotal, orderItems, orderType, customers)
            else:
                print("Please order food before checkout.")
                userIn = -1
        elif (userIn == 5):
            manage_customers(customers)
        elif (userIn == 0):
            print("Exiting TabTap.")

    # Save customer information
    save_customers(customers)

if __name__ == "__main__":
    main()
