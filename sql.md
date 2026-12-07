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

Windows Powershell

mysql -u root -p
Enter password = root
show database
use vansh
desc student