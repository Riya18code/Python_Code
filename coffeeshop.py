
print("===== WELCOME TO RIYA'S COFFEE SHOP =====")

print("\n----- MENU -----")
print("1. Coffee       - Rs. 50")
print("2. Cappuccino   - Rs. 80")
print("3. Cold Coffee  - Rs. 100")
print("4. Tea          - Rs. 30")

choice = int(input("\nEnter your choice (1-4): "))
quantity = int(input("Enter quantity: "))

if choice == 1:
    item = "Coffee"
    price = 50

elif choice == 2:
    item = "Cappuccino"
    price = 80

elif choice == 3:
    item = "Cold Coffee"
    price = 100

elif choice == 4:
    item = "Tea"
    price = 30

else:
    item = "Invalid Item"
    price = 0

total = price * quantity

print("\n===== YOUR BILL =====")
print("Item:", item)
print("Quantity:", quantity)
print("Total Amount: Rs.", total)

print("\nThank you for visiting!")
