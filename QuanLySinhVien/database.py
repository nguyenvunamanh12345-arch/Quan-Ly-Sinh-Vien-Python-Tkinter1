import sqlite3

DB_NAME = "students.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    #Bang luu tt sv

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
                   ma_sv TEXT PRIMARY KEY,
                   ho_ten TEXT NOT NULL,
                   lop TEXT NOT NULL,
                   diem_tb REAL NOT NULL
        )
    """)
    #bang luu tk dnhap
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            username TEXT PRIMARY KEY,
            password TEXT NOT NULL
        )    
    """)

    #tao tk mdinh neu chua ton tai
    cursor.execute(
        "INSERT OR IGNORE INTO users (username, password) VALUES (?, ?)",
        ("admin","123456")
    )
    conn.commit()
    conn.close()
    
def check_login(username, password):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(
        "SELECT * FROM users WHERE username = ? AND password = ?",
        (username, password)
    )
    user = cursor.fetchone()
    conn.close()
    return user is not None
                   
def get_all_students():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()
    conn.close()
    return rows
                   
def search_students(keywords):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    query = f"%{keywords}%"
    cursor.execute(
        "SELECT * FROM students WHERE ma_sv LIKE ? OR ho_ten LIKE ? OR lop LIKE ?",
        (query,query,query)
    )
    rows = cursor.fetchall()
    conn.close()
    return rows
                   
def add_student(ma_sv, ho_ten, lop, diem_tb):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO students (ma_sv, ho_ten, lop, diem_tb) VALUES (?, ?, ?, ?)",
        (ma_sv, ho_ten, lop, diem_tb)
    )
    conn.commit()
    conn.close()
                   
def update_student(ma_sv, ho_ten, lop, diem_tb):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE students SET ho_ten = ?, lop = ?, diem_tb = ? WHERE ma_sv = ?",
        (ho_ten, lop, diem_tb, ma_sv)
    )
    conn.commit()
    conn.close()
                   
def delete_student(ma_sv):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(
        "DELETE FROM students WHERE ma_sv = ?",
        (ma_sv,)
    )
    conn.commit()
    conn.close()
def change_password(username, old_password, new_password):
    if not check_login(username, old_password):
        return False
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE users SET password = ? WHERE username = ?",
        (new_password, username)
    )
    conn.commit()
    conn.close()
    return True