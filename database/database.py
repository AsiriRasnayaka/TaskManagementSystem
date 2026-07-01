import sqlite3

DB_PATH = "database/tasks.db"

def connect_db():
    return sqlite3.connect(DB_PATH)


def create_tables():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE,
        password TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS categories(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT UNIQUE
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS tasks(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        description TEXT,
        category TEXT,
        priority TEXT,
        due_date TEXT,
        status TEXT
    )
    """)

    cursor.execute("""
    INSERT OR IGNORE INTO users(username,password)
    VALUES('admin','1234')
    """)

    conn.commit()
    conn.close()


def check_login(username, password):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM users WHERE username=? AND password=?",
        (username, password)
    )

    user = cursor.fetchone()

    conn.close()

    return user

def add_category(name):
    conn = connect_db()
    cursor = conn.cursor()

    try:
        cursor.execute(
            "INSERT INTO categories(name) VALUES(?)",
            (name,)
        )
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        return False
    finally:
        conn.close()


def get_categories():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM categories ORDER BY name")

    categories = cursor.fetchall()

    conn.close()

    return categories

def add_task(title, description, category, priority, due_date):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO tasks
        (title, description, category, priority, due_date, status)
        VALUES (?, ?, ?, ?, ?, ?)
    """,
    (
        title,
        description,
        category,
        priority,
        due_date,
        "Pending"
    ))

    conn.commit()
    conn.close()


def get_tasks():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            id,
            title,
            description,
            category,
            priority,
            due_date,
            status
        FROM tasks
        ORDER BY id DESC
    """)

    tasks = cursor.fetchall()

    conn.close()

    return tasks

def search_tasks(keyword):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM tasks
        WHERE
            title LIKE ?
            OR category LIKE ?
    """,
    (
        "%" + keyword + "%",
        "%" + keyword + "%"
    ))

    tasks = cursor.fetchall()

    conn.close()

    return tasks

def update_task(task_id, title, description, category, priority, due_date):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE tasks
        SET
            title=?,
            description=?,
            category=?,
            priority=?,
            due_date=?
        WHERE id=?
    """,
    (
        title,
        description,
        category,
        priority,
        due_date,
        task_id
    ))

    conn.commit()
    conn.close()


def delete_task(task_id):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM tasks WHERE id=?",
        (task_id,)
    )

    conn.commit()
    conn.close()

def complete_task(task_id):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE tasks
        SET status='Completed'
        WHERE id=?
    """, (task_id,))

    conn.commit()
    conn.close()


def get_completed_tasks():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM tasks
        WHERE status='Completed'
    """)

    tasks = cursor.fetchall()

    conn.close()

    return tasks

def get_pending_count():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT COUNT(*) FROM tasks WHERE status='Pending'"
    )

    count = cursor.fetchone()[0]

    conn.close()

    return count


def get_completed_count():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT COUNT(*) FROM tasks WHERE status='Completed'"
    )

    count = cursor.fetchone()[0]

    conn.close()

    return count


def get_category_count():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT COUNT(*) FROM categories"
    )

    count = cursor.fetchone()[0]

    conn.close()

    return count

def category_exists(name):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM categories WHERE name=?",
        (name,)
    )

    result = cursor.fetchone()

    conn.close()

    return result