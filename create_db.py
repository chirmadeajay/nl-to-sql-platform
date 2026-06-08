import sqlite3
import os

db_path = "data/company.db"
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# Create tables
cursor.executescript("""
CREATE TABLE IF NOT EXISTS departments (
    id INTEGER PRIMARY KEY,
    name TEXT,
    location TEXT
);

CREATE TABLE IF NOT EXISTS employees (
    id INTEGER PRIMARY KEY,
    name TEXT,
    department_id INTEGER,
    salary REAL,
    joining_date TEXT,
    FOREIGN KEY (department_id) REFERENCES departments(id)
);

CREATE TABLE IF NOT EXISTS sales (
    id INTEGER PRIMARY KEY,
    employee_id INTEGER,
    product TEXT,
    amount REAL,
    sale_date TEXT,
    FOREIGN KEY (employee_id) REFERENCES employees(id)
);
""")

# Insert departments
cursor.executemany("INSERT INTO departments VALUES (?,?,?)", [
    (1, "Engineering", "Bangalore"),
    (2, "Sales", "Mumbai"),
    (3, "Marketing", "Pune"),
    (4, "HR", "Delhi"),
])

# Insert employees
cursor.executemany("INSERT INTO employees VALUES (?,?,?,?,?)", [
    (1, "Ajay Sharma",     1, 85000, "2022-06-01"),
    (2, "Priya Nair",      2, 72000, "2021-03-15"),
    (3, "Rohit Verma",     2, 68000, "2023-01-10"),
    (4, "Sneha Kulkarni",  3, 61000, "2022-09-20"),
    (5, "Amit Desai",      1, 91000, "2020-11-05"),
    (6, "Neha Joshi",      4, 55000, "2023-07-01"),
    (7, "Karan Mehta",     2, 75000, "2021-08-22"),
    (8, "Divya Rao",       3, 63000, "2022-04-18"),
])

# Insert sales
cursor.executemany("INSERT INTO sales VALUES (?,?,?,?,?)", [
    (1,  2, "Laptop",      45000, "2024-01-10"),
    (2,  3, "Monitor",     18000, "2024-01-15"),
    (3,  7, "Laptop",      45000, "2024-02-01"),
    (4,  2, "Phone",       22000, "2024-02-14"),
    (5,  3, "Keyboard",     5000, "2024-03-05"),
    (6,  7, "Monitor",     18000, "2024-03-18"),
    (7,  2, "Laptop",      45000, "2024-04-02"),
    (8,  3, "Phone",       22000, "2024-04-20"),
    (9,  7, "Headphones",  12000, "2024-05-11"),
    (10, 2, "Monitor",     18000, "2024-05-30"),
])

conn.commit()
conn.close()
print("Database created successfully at", db_path)