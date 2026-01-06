from db.database import get_connection


def get_all_departments():
    conn = get_connection()
    rows = conn.execute("SELECT name FROM departments").fetchall()
    conn.close()
    return [r[0] for r in rows]


def search_employees_by_department(dept_name):
    conn = get_connection()
    rows = conn.execute("""
        SELECT e.name, e.email, e.salary, d.name AS department
        FROM employees e
        JOIN departments d ON e.department_id = d.id
        WHERE d.name = ?
    """, (dept_name,)).fetchall()
    conn.close()
    return rows
