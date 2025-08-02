# 1. Define the two variables for default password and user email
password = "p@assW0rD"
email = "user@xyz.com"

# 2. Ask the user two input for email and password
user_email = input("Enter your email address : ")
user_password = input("Enter your password : ")

# 3. Write a selection / condition statement that examine if the user entered values are same or 
# not.
# if condition :
#     line1
#     line2
#     line3 

if user_email == email : 
    if user_password == password : 
        print("Email and Password are correct ! Welcome")
    else : 
        print("Password is not correct")
else : 
    print("Email not found") 
