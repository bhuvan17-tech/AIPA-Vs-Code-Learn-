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
'''
#for execute code in vs terminal 
cursor.execute("SELECT * FROM Student")
for row in cursor.fetchall():
    print(row)
'''

# cursor.execute(insert_querry)
# cursor.execute("ALTER TABLE Student add column city varchar(50)")                       # for alter function use for change column and table upper change
connection.commit()
print("Done")

update_value = """
UPDATE Student
SET name = 'Sheru'
WHERE ID = 10
"""
'''
# For update salary in database
update_value = """
UPDATE Student
SET city = 'Tagdam Tagdam'
WHERE ID = 10
"""
'''
cursor.execute(update_value)
connection.commit()

update_salary_value = """
UPDATE Student 
SET Salary = salary * 1.1
"""
cursor.execute(update_salary_value)
connection.commit()
'''
#Banking sql code
CREATE VALUES
    (1, 'Gautam', 4500)
    (1, 'Adarsh', 500)DATABASE IF NOT EXISTS banking;
USE banking;

CREATE TABLE accounts (
    account_id INT PRIMARY KEY ,
    holder VARCHAR(50) ,
    balnce DECIMAL(10,2)
)

DESC accounts;

INSERT INTO account(account_id, holder, balance)
'''

# Banking code python second part code of Datagrip
import mysql.connector
from mysql.connector import Error

try:
    connection = mysql.connector.connect(
        host = '127.0.0.1',
        user= 'root',
        password= 'root',
        database= 'banking'
    )
    if connection.is_connected():
        print("Connected")

except Error as e:
    print(e)

cursor = connection.cursor()
amount = 500
try:
    connection.start_transaction()
    deduct_query = """
        UPDATE accounts
        SET balance = balance + 700
        WHERE account_id = 1
    """
    cursor.execute(deduct_query)
    updation_query = """
        UPDATE accounts
        SET balance = balance - 200
        WHERE account_id = 2
    """
    cursor.execute(updation_query)
    connection.commit()

    print("Transaction Successful")
except Error as e:
    connection.rollback()
    print("Transaction Failed")
    cursor.close()
    connection.close()