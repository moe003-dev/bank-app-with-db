# class Home():

#     def __init__(self):
#         self.database = []
#         print(
#             """
#         Pick an option:
#         1. Sign up
#         2. Log-in
#             """
#         )
#         option = input("Enter an option: ").strip()

#         if option == "1":
#             self.signup()
#         elif option == "2":
#             self.login()
#         else:
#             print("choose a valid option")

#     def signup(self):
#         self.data_dict = dict()
#         print("Sign up page:")

#         self.username = input("Enter a new username: ").strip().capitalize()
#         if not self.username:
#             print("username cannot be empty")
#         else:
#             self.data_dict.update({"username":f"{self.username}"})
            
#         self.surname = input("Enter your surname: ").strip().capitalize()
#         self.firstname = input("Enter your first name: ").strip().capitalize()
#         if not self.surname or not self.firstname:
#             print("Surname and firstname cannot be empty cannot be empty")
#             self.surname = input("Enter your surname: ").strip().capitalize()
#         else:
#             self.data_dict.update({"fullname":f"{self.firstname + " " + self.surname}"})

        
#         self.email = input("Enter your email: ").strip().capitalize() #check for valid email
#         if not self.email:
#             print("email cannot be empty")
#         else:
#             self.data_dict.update({"email":f"{self.email}"})


#         self.password = input("Enter your password: ").strip() #password must be 8 characters long at least, must contain letters, numbers and symbols
#         if not self.password:
#             print("password cannot be empty")
#         else:
#             self.data_dict.update({"password":f"{self.password}"})

#         self.confirm_password = input("Confirm your password: ") #confirm password must match password
#         if self.confirm_password != self.password:
#             print("passwords must match")


#     def login(self):
#         name = input("Enter your username or email: ")
#         password = input("Enter your password: ") #check for match with database






db = []

def signup():
    data_dict = dict()
    print("Sign up page:")

    username = input("Enter a new username: ").strip()
    if not username:
        print("username cannot be empty")
    else:
        data_dict.update({"username":f"{username}"})
        
    surname = input("Enter your surname: ").strip().capitalize()
    firstname = input("Enter your first name: ").strip().capitalize()
    while not surname or not firstname:
        print("Surname and firstname cannot be empty cannot be empty")
        surname = input("Enter your surname: ").strip().capitalize()
        firstname = input("Enter your first name: ").strip().capitalize()
        
    data_dict.update({"fullname":f"{firstname} {surname}"})

    
    email = input("Enter your email: ").strip().lower() #check for valid email
    if not email:
        print("email cannot be empty")
    else:
        data_dict.update({"email":f"{email}"})


    password = input("Enter your password: ") #password must be 8 characters long at least, must contain letters, numbers and symbols
    if not password:
        print("password cannot be empty")
    else:
        data_dict.update({"password":f"{password}"})

    confirm_password = input("Confirm your password: ") #confirm password must match password
    while confirm_password != password:
        print("passwords must match")
        confirm_password = input("Confirm your password: ")

    db.append(data_dict)



def login():
    identifier = input("Enter your username or email: ").strip()
    password = input("Enter your password: ") #check for match with database

    for user in db:
        id_match = user["username"] == identifier or user["email"] == identifier.lower()
        password_match = user["password"] == password

        if id_match and password_match:
            print(f"Access granted! Welcome {user['username']}")
            return user

    print("Access Denied")
    return None




# signup()
# signup()

login()

# print(db)
