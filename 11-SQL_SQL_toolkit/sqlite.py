import sqlite3
import os

## connect to database if not exist then create database 
connect=sqlite3.connect("student.db")

## create a cursor object to insert record , create table
cursor=connect.cursor()

table_info="""
CREATE TABLE IF NOT Exists Student(Name varchar(35),class varchar(25),section varchar(25), marks INT )
"""
cursor.execute(table_info)

## Insert some more records
cursor.execute('''Insert Into Student values('Aditya','Data Science','A',90)''')
cursor.execute('''Insert Into Student values('John','Data Science','B',100)''')
cursor.execute('''Insert Into Student values('Mukesh','Data Science','A',86)''')
cursor.execute('''Insert Into Student values('Jacob','DEVOPS','A',50)''')
cursor.execute('''Insert Into Student values('Dipesh','DEVOPS','A',35)''')


print("Inserted records are:")
print(os.path.abspath("student.db"))
rows=cursor.execute("SELECT * FROM Student")
print(cursor.fetchall())
connect.commit()
connect.close()