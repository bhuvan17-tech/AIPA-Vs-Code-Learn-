import mysql.connector
from mysql.connector import Error
cursor = connection.cursor()
database_create = "CREATE DATABASE IF NOT EXISTS Project"
cursor.execute(database_create)
database_remove = ("DROP DATABASE Project")
cursor.execute(database_remove)
table_creation = """
CREATE TABLE IF NOT EXISTS Student(

)
"""
cursor.execute(table_creation)
insert_querry = """
INSERT INTO Student (name, salary, addmission_date)
VALUES
    ('Anuj', 149000.00,'2026-12-07')
"""
cursor.execute(insert_querry)
connection.commit()

table_drop = "DROP TABLE Student"

cursor.execute("SELECT * FROM Student")
for row in cursor.fetchall():
    print(row)

Windows Powershell

mysql -u root -p
Enter password = root
show database
use vansh
desc student;
show tables;
SELECT * FROM STUDENT;
SELECT * FROM STUDENT where not city <=> NULL;