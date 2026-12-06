class Bank():

    
    def __init__(self):
        self.balance = 0
        print("""
        Welcome to AFBank! How may we be of service:
        1. Signup
        2. Signin
        3. Quit
        """)
        while True:
            option = input("Pick an option (1, 2, or 3): ").strip()
            if option == "1":
                self.signup()
            elif option == "2":
                self.signin()
                if self.signin():
                    print
            elif option == "3":
                print("Thank you for banking with us: ")
                break
            else:
                print("Please pick a valid option")
                continue


    def deposit(self):
        self.amount = float(input("Enter the amount you wish to deposit: "))
        if self.amount <= 0:
            print("You cannot deposit an amount less than or equal to $0")
        else:
            self.balance += self.amount

    def withdraw(self):
        self.amount = float(input("Enter the amount you wish to withdraw: "))
        if self.amount <= 0:
            print("You cannot withdraw an amount less than or equal to $0")
        else:
            self.balance -= self.amount


    def check_balance(self):
        print(f"current balance: {self.balance}")
    