# Question 1 - Age_Access_Program
age = int(input("Enter your age: "))

if age > 18:
    print("Access granted — you receive a complimentary drink!")
elif 16 <= age <= 18:
    print("Access granted — enjoy a juice pack!")
else:
    print("Access denied — you’re too young!")


# Question 2 - Admission_Fee_Calculator
name = input("Enter your name: ")
age = int(input("Enter your age: "))

if age < 12:
    fee = 100
elif 12 <= age <= 18:
    fee = 200
else:
    fee = 300

print(f"{name} pays {fee} KES for admission.")

# Question 3 -  Even_or_Odd_Analyzer
numbers = list(range(1, 11))

for n in numbers:
    if n % 2 == 0:
        print(f"Even number: {n}")
    else:
        print(f"Odd number: {n}")

# Question 4 - Grade_Classifier
score = int(input("Enter your test score (0–100): "))

if 80 <= score <= 100:
    print("Excellent")
elif 50 <= score <= 79:
    print("Good")
elif 0 <= score < 50:
    print("Needs Improvement")
else:
    print("Invalid score entered.")

# Question 5 - Discount_Program
product = input("Enter product name: ")
price = float(input("Enter product price: "))

if price > 10000:
    discount = 0.2
elif 5000 <= price <= 10000:
    discount = 0.1
else:
    discount = 0

discounted_price = price * (1 - discount)
print(f"The {product} now costs {discounted_price:.2f} KES after discount.")

# Question 6 - Login_Simulation
stored_email = "user@example.com"
stored_password = "12345"

email = input("Enter your email: ")
password = input("Enter your password: ")

if email == stored_email and password == stored_password:
    print("Login successful!")
else:
    print("Invalid credentials!")

# Question 7 - Weekend_Detector
day = int(input("Enter a number between 1 and 7: "))

match day:
    case 1:
        print("Monday")
    case 2:
        print("Tuesday")
    case 3:
        print("Wednesday")
    case 4:
        print("Thursday")
    case 5 | 6 | 7:
        print("Looking forward to the weekend!")
    case _:
        print("Invalid day number.")

# Question 8 - Collection_Sorter
numbers = [3, 15, 8, 22, 5, 13, 18]
count = 0

for n in numbers:
    if n <= 10:
        continue
    print(n)
    count += 1

print(f"Total numbers greater than 10: {count}")

# Question 9 - Favorite_Fruits
colors = ["red", "green", "yellow"]
fruits = ["apple", "banana", "pear"]

count = 0
for color in colors:
    for fruit in fruits:
        print(f"{color} : {fruit}")
        count += 1

print(f"Total combinations printed: {count}")

# Question 10 - membership_checker
cars = ["jeep", "suv", "sedan"]
car_name = input("Enter a car name: ").lower()

if car_name in cars:
    print("We have that car type!")
else:
    print("Sorry, not available.")

# Question 11 Dictionary_Access_Validation
user_profile = {
    "name": "Jane Doe",
    "email": "jane@example.com",
    "verified": False
}

response = input("Has the user verified their account? (yes/no): ").lower()

if response == "yes":
    user_profile["verified"] = True
    print("Updated profile:", user_profile)
else:
    print("Verification pending.")

# Question 12 - Login_Attempts
password = "pass123"
attempts = 0

while attempts < 3:
    entry = input("Enter your password: ")
    if entry == password:
        print("Access granted")
        break
    else:
        print("Wrong password, try again")
        attempts += 1
else:
    print("Account locked.")

# Question 13 - Type_Identifier
value = input("Enter any value: ")

# Casting
if value.isdigit():
    value_casted = int(value)
elif value.replace('.', '', 1).isdigit():
    value_casted = float(value)
else:
    value_casted = value

print("Raw input:", value)
print("Data type:", type(value_casted))

# Question 14 - Score_List_Evaluator
scores = [65, 88, 42, 90, 73, 55]
above_70 = 0
below_or_equal_70 = 0

for score in scores:
    if score > 70:
        above_70 += 1
    else:
        below_or_equal_70 += 1

print("Scores above 70:", above_70)
print("Scores 70 or below:", below_or_equal_70)

# Question 15 - Nested_Data_Lookup
myFamily = {
    "father": {"name": "John", "year": 1985},
    "mother": {"name": "Jane", "year": 1990}
}

member = input("Enter 'father' or 'mother': ").lower()

if member in myFamily:
    info = myFamily[member]
    print(f"Name: {info['name']}, Birth Year: {info['year']}")
else:
    print("Family member not found.")
