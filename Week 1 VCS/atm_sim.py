balance = 50000
correct_pin = "1234"
print("========== WELCOME TO ATM ==========")
insert = input("Insert ATM Card? (yes/no): ")
if insert == "yes" or insert == "YES":
    card = input("Is this a valid ATM card? (yes/no): ")
    if card == "yes" or card == "YES":
        pin = input("Enter your 4-digit PIN: ")
        if pin == correct_pin:
            print("\nPIN Verified Successfully!")
            while True:
                print("\n===== ATM MENU =====")
                print("1. Balance Inquiry")
                print("2. Withdraw Cash")
                print("3. Deposit Money")
                print("4. Exit")
                choice = input("Enter your choice (1-4): ")
                if choice == "1":
                    print(f"Your current balance is: Rs. {balance}")
                elif choice == "2":
                    amount = float(input("Enter withdrawal amount: Rs. "))
                    if amount <= 0:
                        print("Invalid amount.")
                    elif amount > balance:
                        print("Insufficient balance.")
                    else:
                        balance = balance - amount
                        print("Please collect your cash.")
                        print(f"Remaining balance: Rs. {balance}")
                elif choice == "3":
                    amount = float(input("Enter deposit amount: Rs. "))
                    if amount <= 0:
                        print("Invalid amount.")
                    else:
                        balance = balance + amount
                        print("Deposit successful.")
                        print(f"Updated balance: Rs. {balance}")
                elif choice == "4":
                    print("\nThank you for using our ATM.")
                    print("Please collect your card.")
                    break
                else:
                    print("Invalid choice. Please try again.")
        else:
            print("Incorrect PIN!")
            print("Card removed.")  
    else:
        print("Invalid card!")
        print("Card removed.")      
else:
    print("No card inserted. Transaction cancelled.")