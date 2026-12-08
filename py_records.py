import sqlite3

# 1. Connect to SQLite database (creates 'company.db' if it doesn't exist)
conn = sqlite3.connect("company.db")
cursor = conn.cursor()

# 2. Create the Employee table
cursor.execute("""
    CREATE TABLE IF NOT EXISTS employees (
        emp_id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        salary REAL NOT NULL
    )
""")
conn.commit()

# 3. Database Operation Functions
def add_employee(name, salary):
    cursor.execute("INSERT INTO employees (name, salary) VALUES (?, ?)", (name, salary))
    conn.commit()
    print(f"Added employee '{name}' with salary {salary}.")

def update_salary(emp_id, new_salary):
    cursor.execute("UPDATE employees SET salary = ? WHERE emp_id = ?", (new_salary, emp_id))
    conn.commit()
    if cursor.rowcount > 0:
        print(f"Updated employee ID {emp_id} salary to {new_salary}.")
    else:
        print(f"No employee found with ID {emp_id}.")

def delete_employee(emp_id):
    cursor.execute("DELETE FROM employees WHERE emp_id = ?", (emp_id,))
    conn.commit()
    if cursor.rowcount > 0:
        print(f"Deleted employee ID {emp_id}.")
    else:
        print(f"No employee found with ID {emp_id}.")

def display_employees():
    cursor.execute("SELECT * FROM employees")
    records = cursor.fetchall()
    print("\n--- Current Employees ---")
    if not records:
        print("No records found.")
    for row in records:
        print(f"ID: {row[0]} | Name: {row[1]} | Salary: {row[2]}")
    print("-------------------------\n")

# 4. Menu-Driven Interface
while True:
    print("1. Add Employee")
    print("2. Update Employee Salary")
    print("3. Delete Employee")
    print("4. View All Employees")
    print("5. Exit")
    
    choice = input("Enter choice (1-5): ")
    
    if choice == '1':
        name = input("Enter employee name: ")
        salary = float(input("Enter salary: "))
        add_employee(name, salary)
        
    elif choice == '2':
        emp_id = int(input("Enter employee ID to update: "))
        new_salary = float(input("Enter new salary: "))
        update_salary(emp_id, new_salary)
        
    elif choice == '3':
        emp_id = int(input("Enter employee ID to delete: "))
        delete_employee(emp_id)
        
    elif choice == '4':
        display_employees()
        
    elif choice == '5':
        print("Closing database connection. Goodbye!")
        break
        
    else:
        print("Invalid choice. Please enter a number between 1 and 5.")

# Close the connection when done
conn.close()
