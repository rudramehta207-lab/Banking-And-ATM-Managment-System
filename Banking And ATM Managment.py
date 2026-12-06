class Customer:
    def __init__(self, id, name, phone):
        self.id = id
        self.name = name
        self.phone = phone

class BankAccount:
    def __init__(self, acc_no, customer, balance):
        self.acc_no = acc_no
        self.customer = customer
        self.__balance = balance
        
    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount <= 0:
            raise InvalidAmountError("Invalid Amount")

        self.__balance += amount
        print("Deposit Successful")

    def withdraw(self, amount):
        if amount <= 0:
            raise InvalidAmountError("Invalid Amount")

        if amount > self.__balance:
            raise InsufficientBalanceError("Insufficient Balance")

        self.__balance -= amount
        print("Withdrawal Successful")

    def display(self):
        print("Account:", self.acc_no)
        print("Customer:", self.customer.name)
        print("Balance:", self.__balance)

class SavingsAccount(BankAccount):
    def withdraw(self, amount):
        print("Savings Account Withdrawal")
        super().withdraw(amount)

class CurrentAccount(BankAccount):
    def withdraw(self, amount):
        print("Current Account Withdrawal")
        super().withdraw(amount)
        
class InsufficientBalanceError(Exception):
    pass

class InvalidAmountError(Exception):
    pass

class Bank:
    def __init__(self):
        self.accounts = []
        self.file = "transactions.txt"

    def save_transaction(self, msg):
        with open(self.file, "a") as f:
            f.write(msg + "\n")
            
    def create_account(self):
        try:
            id = int(input("Customer ID: "))
            name = input("Customer Name: ")
            phone = input("Phone: ")
            acc_no = int(input("Account Number: "))

            if any(a.acc_no == acc_no for a in self.accounts):
                print("Account Already Exists")
                return

            balance = float(input("Opening Balance: "))

            if balance < 0:
                raise InvalidAmountError("Invalid Balance")

            customer = Customer(id, name, phone)

            print("1. Savings Account")
            print("2. Current Account")
            choice = input("Enter Choice: ")

            if choice == "1":
                account = SavingsAccount(acc_no, customer, balance)
            elif choice == "2":
                account = CurrentAccount(acc_no, customer, balance)
            else:
                print("Invalid Choice")
                return

            self.accounts.append(account)
            print("Account Created Successfully")

        except (ValueError, InvalidAmountError) as e:
            print(e)

    def find_account(self, acc_no):
        for a in self.accounts:
            if a.acc_no == acc_no:
                return a
        return None

    def deposit_money(self):
        try:
            acc_no = int(input("Account Number: "))
            a = self.find_account(acc_no)

            if a:
                amount = float(input("Deposit Amount: "))
                a.deposit(amount)
                self.save_transaction(f"{acc_no} Deposit: {amount}")
            else:
                print("Account Not Found")

        except (ValueError, InvalidAmountError) as e:
            print(e)

    def withdraw_money(self):
        try:
            acc_no = int(input("Account Number: "))
            a = self.find_account(acc_no)

            if a:
                amount = float(input("Withdrawal Amount: "))
                a.withdraw(amount)
                self.save_transaction(f"{acc_no} Withdrawal: {amount}")
            else:
                print("Account Not Found")

        except (ValueError, InvalidAmountError,
                InsufficientBalanceError) as e:
            print(e)
            
    def transfer_money(self):
        try:
            sender = int(input("Sender Account: "))
            receiver = int(input("Receiver Account: "))

            a1 = self.find_account(sender)
            a2 = self.find_account(receiver)

            if a1 and a2 and a1 != a2:
                amount = float(input("Transfer Amount: "))

                if amount <= 0:
                    raise InvalidAmountError("Invalid Amount")

                if amount > a1.get_balance():
                    raise InsufficientBalanceError("Insufficient Balance")

                a1.withdraw(amount)
                a2.deposit(amount)

                self.save_transaction(
                    f"Transfer: {sender} to {receiver}: {amount}"
                )

                print("Transfer Successful")

            else:
                print("Invalid Account")

        except (ValueError, InvalidAmountError,
                InsufficientBalanceError) as e:
            print(e)

    def check_balance(self):
        try:
            acc_no = int(input("Account Number: "))
            a = self.find_account(acc_no)

            if a:
                a.display()
            else:
                print("Account Not Found")

        except ValueError:
            print("Invalid Account Number")

    def transaction_history(self):
        try:
            with open(self.file, "r") as f:
                print(f.read())
        except FileNotFoundError:
            print("No Transaction History")

bank = Bank()

while True:
    print("""
    ===== BANKING & ATM SYSTEM =====
    1. Create Account
    2. Deposit Money
    3. Withdraw Money
    4. Transfer Money
    5. Check Balance
    6. Transaction History
    7. Exit
    """)

    try:
        choice = int(input("Enter Choice: "))

        if choice == 1:
            bank.create_account()   
        elif choice == 2:
            bank.deposit_money()
        elif choice == 3:
            bank.withdraw_money()
        elif choice == 4:
            bank.transfer_money()
        elif choice == 5:
            bank.check_balance()
        elif choice == 6:
            bank.transaction_history()
        elif choice == 7:
            print("Thank You!")
            break
        else:
            print("Invalid Choice")

    except ValueError:
        print("Enter Valid Number")
        
