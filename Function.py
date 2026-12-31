'''
""" Function Basic code """
def Function_name():
    print('Example says I am learning')                               # Function Basic code

Function_name()
'''
'''
""" Function use according to function call """
def Function_name_2(name):
    print(f"{name } Says keep it up")                                # Function use name according to function call

Function_name_2('Solution')
'''
'''
""" Function use and take user input to call in output """
def Example(name):
    print("Today", name ,"Learn New codes in python")
    print("Today", name_1 ,"Don't lear new codes in python")
print()
name = input("Enter a name who learn code: ")
name_1 = input("Enter a name who don't learn code: ")

print()

Example(name)

print()
'''
'''
"""Create calculator for using of Function"""
def calculator():                                                             # Create calculator for using of Function
    num_1 = int(input("Enter first number: "))
    option = input("Enter + or - or * or /: ")
    num_2 = int(input("Enter second number: "))
    if option == "+":
        return num_1 + num_2
    elif option == "-":
        return num_1 - num_2
    elif option == "*":
        return num_1 *  num_2
    elif option == "/":
        return  num_2 / num_1


print(calculator())

'''
'''
def odd_even_checker(user_input):
    if user_input % 2 == 0:
        return f"The {user_input} number is Even. "
    else:
        return f"The {user_input} number is Odd. "

user_input = int(input("Enter a number: "))

print(odd_even_checker(user_input))

'''
'''
def data_type_checker(list):
    list = ['Hello', 1, 2, 3 ,3 , 'yes', 'no', 'yeah', 'ohh',] 
    if list == str:
        return f" List all items data type is same. "
    elif list == int:
        return f" List all items data type is same. "
    elif list == float:
        return f" List all items data type is same. "

print(data_type_checker(list))

'''
'''
def data_type_checker(list):
    first_type = type(list[0])
    for item in list:
        if first_type != type(item):
            return f" List all items data type are not same. "
        
        return f" List all items data types are same. "


print(data_type_checker(['Hello', 'yes', 1, 2, 3 ,3, 'no', 'yeah', 'ohh']))
'''
'''
def data_type_checker(list):
    return all(type(item)) == type(list[0]) for item in list

print(data_type_checker([1,2,3,4,5,'yes', 'no','BASIC']))
'''
'''
def greet():
    name = "Example"                  # from this to down
    return f"My name is {name}. "   

# from Function import greet
# print(greet())                      # for import function use        
'''
'''
def func1(*args):
    print("Printing values:")
    for value in args:
        print(value)

func1(20, 40, 60)
func1(80, 100)
'''
'''
def calculation(a, b):
    sum = a + b
    difference = a - b
    return sum, difference

result = calculation(40, 10)
print(result[0], result[1])
'''
'''
def show_employee(name, salary=9000):
    print("Name:", name, "salary:", salary)


show_employee("Ben", 12000)
show_employee("Jessa")
'''
'''
def outer_function(a, b):
    def inner_function():
        return a + b

    result = inner_function()
    result = result + 5

    return result

print(outer_function(5, 10))
'''
'''
def addition(num):
    if num == 0:
        return 0
    else:
        return num + addition(num - 1)

print(addition(10))
'''
'''
def display_student(name, age):
    print(name, age)

# Assign another name to the function
show_student = display_student

# Call the function using the new name
show_student("Emma", 26)
'''
'''
def even_numbers():
    return list(range(4, 30, 2))


print(even_numbers())
'''
'''
def largest_number(x):
    largest = x[0]

    for num in x:
        if num > largest:
            largest = num

    return largest

x = [4, 6, 8, 24, 12, 2]
print(largest_number(x))
'''
'''
def describe_pet(animal_type, pet_name):
    print("I have a", animal_type + ".")
    print("My", animal_type + "'s name is", pet_name + ".")


# Calling with positional arguments
describe_pet("hamster", "Harry")

# Calling with keyword arguments
describe_pet(animal_type="dog", pet_name="Willie")
'''
'''
def print_info(**kwargs):
    for key, value in kwargs.items():
        print(key + ":", value)


print_info(name="Alice", age=30, city="New York")
'''
'''
def print_info(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}", end=" ")


print_info(name="Alice", age=30, city="New York")
'''
'''
global_var = 10

def modify_global():
    global global_var
    global_var = 20


print("Initial:", global_var)

modify_global()

print("Modified:", global_var)
'''
'''
def factorial(number):
    if number == 0 or number == 1:
        return 1
    else:
        return number * factorial(number - 1)


number = 5
print("The factorial of", number, "is", factorial(number))
'''
'''
# Create a lambda function to calculate square
square = lambda number: number * number

# Given input
number = 5

# Print the result
print(square(number))
'''
'''
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Filter even numbers using lambda
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))

print(even_numbers)
'''
'''
numbers = [1, 2, 3, 4, 5]

# Double each number using lambda and map()
double_numbers = list(map(lambda x: x * 2, numbers))

print(double_numbers)
'''
'''
students = [("Alice", 88), ("Bob", 75), ("Charlie", 92)]

# Sort students by grade (lowest to highest)
sorted_students = sorted(students, key=lambda x: x[1])

print(sorted_students)
'''
'''
# Addition function
def add(a, b):
    return a + b

# Multiplication function
def multiply(a, b):
    return a * b

# Higher-order function
def apply_operation(func, x, y):
    return func(x, y)


# Calling apply_operation with addition
print("Addition Result:", apply_operation(add, 5, 3))

# Calling apply_operation with multiplication
print("Multiplication Result:", apply_operation(multiply, 5, 3))
'''
'''
# Web Request
import requests
web_url = "https://aimicrodegree.org/"
response = requests.get(web_url)
response.headers
print(response)
'''
'''
import requests
from bs4 import BeautifulSoup

def scrape_example ():
    url = "https://claude.com/"
    response = requests.get(url)

    if response.status_code == 200:
        soup = BeautifulSoup(response.text, 'html.parser')
        title = soup.title.get_text()
        print(f"Title of this page : {title}")

    else:
        print(f"Failed to retrieve the page. Status code : {response.status_code}")

if __name__ == "__main__":
    scrape_example()
'''
'''
import requests
from bs4 import BeautifulSoup
url = "https://books.toscrape.com/"
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

h3 = (soup.find('h3'))
print(h3.a["title"])
'''
'''
import requests
from bs4 import BeautifulSoup

url = "https://en.wikipedia.org/wiki/Claude_(AI)"
response = requests.get(url)
soup = BeautifulSoup(response.text, 'html.parser')

section = (soup.find('h3', id= "Application_programming_interface"))
# div = (soup.find('div', class_ = 'mw-heading mw-heading3'))
print(section)
'''
'''
import requests
from bs4 import BeautifulSoup

url = 'https://books.toscrape.com/'
response = requests.get(url)
soup = BeautifulSoup(response.text, 'html.parser')

div = (soup.find('div', class_= 'product_price'))
print(div.p.text)
'''
"""
import requests
from bs4 import BeautifulSoup

url = 'https://books.toscrape.com/'
response = requests.get(url)
soup = BeautifulSoup(response.text, 'html.parser')

# Find all product price divs
divs = soup.find_all('div', class_='product_price')

# Loop through all books
for div in divs:
    print(div.p.text)
"""
'''
import requests
from bs4 import BeautifulSoup

url = 'https://books.toscrape.com/'
response = requests.get(url)
soup = BeautifulSoup(response.text, 'html.parser')

h3a = soup.find_all('h3')

for h3 in h3a:
    print(h3.a['title'])
'''
'''
def divide_finally(a,b):
    try:
        print(a/b)
    except ZeroDivisionError:
        print("Error: Division by zero is not allowed.")
    finally:
        print("All exceptions finished.")

divide_finally(1, 2)
divide_finally(10, 0)
'''
'''
import mysql.connector
from mysql.connector import Error

try:
    connection = mysql.connector.connect (
        host = 'localhost',
        username='root',
        password = 'root',
        database='vansh'

    )
    if connection.is_connected():
        print("Database Connected")

except Error as e:
    print(e)

cursor = connection.cursor()
database_create = "CREATE DATABASE IF NOT EXISTS Project"
# database_remove = ("DROP DATABASE Project")
cursor.execute(database_create)
# cursor.execute(database_remove)

table_creation = """
CREATE TABLE IF NOT EXISTS Student(
    id  INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    salary DECIMAL(10,2),
    addmission_date DATE
)
"""
cursor.execute(table_creation)

insert_querry = """
INSERT INTO Student (name, salary, addmission_date,city)
VALUES
    ('Anuj', 149000.00,'2026-12-07','Dehradun'),
    ('Vansh', 112000.00, '2026-07-07','Grugram')

"""
# table_drop = "DROP TABLE Student"

# cursor.execute("SELECT * FROM Student")
# for row in cursor.fetchall():
#     print(row)

cursor.execute(insert_querry)
# cursor.execute("ALTER TABLE Student add column city varchar(50)")                       # for alter function use for change column and table upper change
connection.commit()
print("Done")

update_value = """
UPDATE Student
SET name = 'Charlie Chaipleen'
WHERE ID = 2
"""
cursor.execute(update_value)
connection.commit()

update_salary_value = """
UPDATE Student 
SET 
"""
cursor.execute(update_value)
connection.commit()
'''
"""
# Function to check Prime Number
def is_prime(n):
    if n <= 1:
        return False

    for i in range(2, n):
        if n % i == 0:
            return False

    return True


# Function to check Palindrome Number
def is_palindrome(n):
    if n < 0:
        return False

    if str(n) == str(n)[::-1]:
        return True
    else:
        return False


# Function to find Factorial using Recursion
def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)


# Function to find Sum of Digits
def sum_digits(n):
    total = 0

    while n > 0:
        digit = n % 10
        total = total + digit
        n = n // 10

    return total


# Function to check Armstrong Number
def is_armstrong(n):
    digits = str(n)
    power = len(digits)
    total = 0

    for digit in digits:
        total = total + int(digit) ** power

    return total == n


# Main Program
num = int(input("Enter a number: "))

if is_prime(num):
    print("Prime Number")
else:
    print("Not a Prime Number")

if is_palindrome(num):
    print("Palindrome Number")
else:
    print("Not a Palindrome Number")

if num >= 0:
    print("Factorial:", factorial(num))
else:
    print("Factorial is not defined for negative numbers")

print("Sum of Digits:", sum_digits(abs(num)))

if is_armstrong(num):
    print("Armstrong Number")
else:
    print("Not an Armstrong Number")
"""
"""
import numpy as np
a = np.array([1,2,3]) # single list 1D
print(a.ndim) #dimention of array
print(a.size) # total elements
print(a.shape) # (row,column)

b = np.array([[1,2,3],[4,5,6]]) # list of list 2D
print(b.ndim)
print(b.size)
print(b.shape)

c = np.array([[[1,4,7,],[2,5,8],[3,6,9]]]) # list of list of list 3D
print(c.ndim)
print(c.size)
print(c.shape)
"""

import os
from threading import Timer

TIMEOUT = 30


def deposite(balance, amount) -> float:
    if amount <= 0:
        print("Negative amount and Zero amount is not allowed")
    else:
        balance += amount
        print(f"The current balance is {balance}")
    return balance

def withdraw(balance, amount) -> float:
    if amount <= 0:
        print("Withdrwal is not possible due to negative or zero amount")
    elif amount %  100 != 0:
        print('Amount must the multiple of 100')
    elif balance - amount <= 500:
        print("The remaining amount cannot be lesser than 500")
    else:
        balance -= amount
        print( f'The remaining balance is {balance}')
    return balance

def on_timeout():
    print("\nSession timed out due to inactivity", flush=True)
    os._exit(0)

def time_out(prompt):
    timer = Timer(TIMEOUT, on_timeout)
    timer.start()
    try:
        return input(prompt)
    finally:
        timer.cancel()


balance = 5000
invalid_choice = 0
while True:
    print("\n 1. Check Balance 2. Deposite 3. Withdrawl 4. Exit")
    choice = int(time_out('Enter your choice: '))

    if choice == 1:
        print("The current balance is: ", balance)
    elif choice == 2:
        amount = int(time_out("Enter the amount you want to deposite: "))
        balance = deposite(balance, amount)
    elif choice == 3:
        amount = int(time_out("Enter the amount you want to withdraw: "))
        balance = withdraw(balance, amount)
    elif choice == 4:
        print("Thank you")
        break
    else:
        invalid_choice += 1
        print("This is an invalid choice")
        if invalid_choice == 3:
            print("Exiting")
            break
