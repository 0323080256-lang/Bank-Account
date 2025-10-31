# using OOP basic (classes, objects)
# Build: Bank account class (deposit, withdraw, balance).
# print("Invalid option, please try again!!")
class Bank_Account :
    def display_menu():
        print(" Bank Services :" \
        " \n1. Deposit \n2. Withdraw \n3. Balance \n0. Exit \n")
    while True:
        display_menu()
        choice = input("Choose to proceed !!\n").strip()
        if choice == "0" : # 0 to exit
            print("GoodBye, See you another time !! \n")
            break
# Start of Deposit :                   
        if choice == "1" : # proceed with Deposit
            deposit = input("\nPlease select the Bank :" \
        " \n1. GCB \n2. ZENITH \n3. ECOBANK \n0. Back \n").strip()
            if deposit == "0" : # 0 to go back to display_menu
                print(display_menu())
        # GCB Deposit        
            if deposit == "1" : # 1 to input GCB Bank Account Number 
                accountNo = input("\nWelcome to GCB , Please Enter your " \
                                   "Accout Number :\n").strip()
                if accountNo :
                    Amount = input("\nEnter Amount to Deposit : \n").strip() # Amount to Deposit
                    if Amount :
                        Comfirm = input("\nComfirm Deposit : \n1. Procceed \n2. Exit \n").strip() # Comfirm Deposit
                        if Comfirm == "2" :
                            print("GoodBye, See you another time !!")
                            break
                        if Comfirm == "1" :
                            print(f"Deposit Successful to GCB Bank {accountNo} !!\n Amount Deposited GHS : {Amount} \n\n")
                            break
        # End of GCB Deposit
                    # ZENITH Deposit        
            if deposit == "2" : # 1 to input ZENITH Bank Account Number 
                accountNo = input("\nWelcome to ZENITH , Please Enter your " \
                                   "Accout Number :\n").strip()
                if accountNo :
                    Amount = input("\nEnter Amount to Deposit : \n").strip() # Amount to Deposit
                    if Amount :
                        Comfirm = input("\nComfirm Deposit : \n1. Procceed \n2. Exit").strip() # Comfirm Deposit
                        if Comfirm == "2" :
                            print("GoodBye, See you another time !!")
                            break
                        if Comfirm == "1" :
                            print(f"Deposit Successful to ZENITH Bank {accountNo} !!\n Amount Deposited GHS : {Amount}")
                            break
        # End of ZENITH Deposit
                  # ECOBANK Deposit        
            if deposit == "3" : # 1 to input ECOBANK Bank Account Number 
                accountNo = input("\nWelcome to ECOBANK , Please Enter your " \
                                   "Accout Number :\n").strip()
                if accountNo :
                    Amount = input("\nEnter Amount to Deposit : \n").strip() # Amount to Deposit
                    if Amount :
                        Comfirm = input("\nComfirm Deposit : \n1. Procceed \n2. Exit").strip() # Comfirm Deposit
                        if Comfirm == "2" :
                            print("GoodBye, See you another time !!")
                            break
                        if Comfirm == "1" :
                            print(f"Deposit Successful to ECOBANK {accountNo} !!\n Amount Deposited GHS : {Amount}")
                            break
               # End of ECOBANK Deposit
# Start of Deposit :

# Start of Withdraw :
        if choice == "2" : # Withdraw
            Withdraw =  input("\nPlease select the Bank  to Withdraw from:" \
        " \n1. GCB \n2. ZENITH \n3. ECOBANK \n0. Back \n").strip()
            if Withdraw == "0" : # 0 to go back to display_menu
                print(display_menu())
            if Withdraw == "1" : # GCB withdraw
                Pin = input("Enter Bank PIN: \n").strip()
                if Pin:
                    Amount = input("Enter Amount to Withdraw: \n").strip()
                    print("Withdraw Successful !!")
                    break
            if Withdraw == "2" : # ZENITH withdraw
                Pin = input("Enter Bank PIN: \n").strip()
                if Pin:
                    Amount = input("Enter Amount to Withdraw: \n").strip()
                    print("Withdraw Successful !!")
                    break 
            if Withdraw == "2" : # ECOBANK withdraw
                Pin = input("Enter Bank PIN: \n").strip()
                if Pin:
                    Amount = input("Enter Amount to Withdraw: \n").strip()
                    print("Withdraw Successful !!")
                    break         
# End of Withdraw :

# Start of Balance :
        if choice == "3" : # Balance
            Balance =  input("\nPlease select the Bank to Check Balance from:" \
        " \n1. GCB \n2. ZENITH \n3. ECOBANK \n0. Back \n").strip()
            if Balance == "0" : # 0 to go back to display_menu
                print(display_menu())
            if Balance == "1" : # GCB Balance
                Pin = input("Enter Bank PIN: \n").strip()
                print("Balance GHS: 0.00")
                break 
            if Balance == "2" : # ZENITH withdraw
                Pin = input("Enter Bank PIN: \n").strip()
                print("Balance GHS: 0.00")
                break  
            if Balance == "3" : # ECOBANK withdraw 
                Pin = input("Enter Bank PIN: \n").strip()
                print("Balance GHS: 0.00")
                break       
# End of Balance :
