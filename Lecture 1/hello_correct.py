# This is a comment - it won't run
# Say hello
print("Hello, world!")

# Variables (like Scratch's set block)
name = "Alice"
age = 10

# Output variables
print("My name is", name)
print("I am", age, "years old")

# Input from the user (like "ask" block)
user_name = input("What is your name? ")
print("Nice to meet you,", user_name)
# If statements (like Scratch's "if then")

if age < 18:
    print("You are a child.")
# Loops (like Scratch's repeat or forever)
for i in range(5):
    print("Loop count:", i)

# Define and call a function (like "make a block" in Scratch)
def greet(person):
    print("Hi", person)
    
greet("Bob")