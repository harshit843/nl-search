from database import get_connection

conn = get_connection()
cursor = conn.cursor()

with open("db/schema.sql") as f:
    cursor.executescript(f.read())

cursor.execute("INSERT INTO departments (name) VALUES ('HR'), ('Engineering'), ('Sales')")
cursor.execute("""
INSERT INTO employees (name, department_id, email, salary)
VALUES
('Amit Sharma', 2, 'amit@company.com', 75000),
('Riya Singh', 1, 'riya@company.com', 50000)
""")

cursor.execute("""
INSERT INTO products (name, price)
VALUES
('Laptop', 60000),
('Wireless Mouse', 1200),
('Mechanical Keyboard', 3500)
""")

conn.commit()
conn.close()

print("Database initialized successfully")
