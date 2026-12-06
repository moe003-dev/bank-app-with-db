import random
import mysql.connector as sql

conn = sql.connect(
    host = "localhost",
    user = "root",
    password = "",
    port = 3306,
    database = "customers"
)

cursor = conn.cursor()


class Bank():

    
    def __init__(self):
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


    def signup(self):
        self.name = input("Enter your name: ")
        self.email = input("Enter your email: ")
        self.password = input("Enter your password: ")
        self.account_no =   random.randint(1000000000, 9999999999)
        self.balance = 0
        # write the collected data into my database
        cursor.execute("INSERT INTO customers (name, email, password, account_no, balance) VALUES (%s, %s, %s, %s, %s)", (self.name, self.email, self.password, self.account_no, self.balance))
        conn.commit()


    def signin(self):
        self.identifier = input("Enter your email: ")
        self.password = input("Enter your password: ")
        

    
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
    