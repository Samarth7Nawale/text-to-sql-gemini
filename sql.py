import sqlite3

#connection to sqlite3 
connection=sqlite3.connect("employee.db")

##creating a cursor object to insert, retrieve, create table
cursor=connection.cursor()

##creating the tables
table_info="""
CREATE TABLE IF NOT EXISTS departments (
    dept_id INT PRIMARY KEY,
    dept_name VARCHAR(50)
);
CREATE TABLE IF NOT EXISTS employees (
    emp_id INT PRIMARY KEY,
    name VARCHAR(50),
    dept_id INT,
    salary DECIMAL(10, 2),
    hire_date DATE,
    FOREIGN KEY (dept_id) REFERENCES departments(dept_id)
);
"""

cursor.executescript(table_info)

cursor.execute('''INSERT OR IGNORE INTO departments VALUES (1, 'Engineering'), (2, 'Marketing'), (3, 'Sales')''')
cursor.execute('''INSERT OR IGNORE INTO employees VALUES 
(101, 'Aarav', 1, 95000.00, '2023-03-15'),
(102, 'Priya', 1, 105000.00, '2022-07-01'),
(103, 'Rohan', 2, 68000.00, '2024-01-10'),
(104, 'Ananya', 3, 72000.00, '2023-11-20'),
(105, 'Vikram', 3, 81000.00, '2021-09-05')''')


print("The inserted records are:")
data=cursor.execute("select * from departments")
data=cursor.execute("select * from employees")
for row in data:
    print(row)

##commiting changes
connection.commit()
connection.close()
