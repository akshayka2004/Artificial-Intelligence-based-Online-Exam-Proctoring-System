import sqlite3
import os

# Database file path
DB_PATH = 'quizo.db'

def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    return conn

def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS sign_up (
            email TEXT PRIMARY KEY,
            username TEXT NOT NULL,
            password TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

# Initialize the database
init_db()

def get_all_details():
    conn = get_db_connection()
    cursor = conn.cursor()

    query = "SELECT * FROM sign_up"
    cursor.execute(query)

    rows = cursor.fetchall()

    for row in rows:
        print(row)
    cursor.close()
    conn.close()
    return

def insert_signup(email, username, password):
    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        query = "INSERT INTO sign_up (email, username, password) VALUES (?, ?, ?)"
        
        cursor.execute(query, (email, username, password))
        conn.commit()
        cursor.close()
        conn.close()
        print("Sign-Up data credentials inserted successfully!")
        return 1

    except sqlite3.Error as err:
        print("Error inserting the order item:", err)
        return -1
    
    except Exception as e:
        print(f"An error occurred: {e}")
        return -1
    return None

def search_login_credentials(email, password):
    conn = get_db_connection()
    cursor = conn.cursor()

    query = "SELECT email,password FROM sign_up where email=? and password=?"
    cursor.execute(query, (email, password))
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    if rows:
        print("Data found")
        return True
    else:
        print("No data found.")
    return False


if __name__ == "__main__":
    print(get_all_details())
    # print(search_login_credentials('kumar1166@gmail.com', 'Kris@2223'))
    # insert_signup('kumar1166@gmail.com', 'kris6', 'Kris@2223')
    # print(get_all_details())