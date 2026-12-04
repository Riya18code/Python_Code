
balance = 5000

print("===== WELCOME TO ATM =====")
print("1. Check Balance")
print("2. Deposit Money")
print("3. Withdraw Money")

choice = int(input("Enter your choice: "))

if choice == 1:
    print("Your balance is Rs.", balance)

elif choice == 2:
    amount = int(input("Enter deposit amount: "))
    balance = balance + amount
    print("New balance:", balance)

elif choice == 3:
    amount = int(input("Enter withdrawal amount: "))

    if amount <= balance:
        balance = balance - amount
        print("Please collect your cash.")
        print("Remaining balance:", balance)
    else:
        print("Insufficient balance!")

else:
    print("Invalid choice!")
