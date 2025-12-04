import pymysql

mycursor = None
conn = None

def connect_database():
    global mycursor,conn
    try:
        conn = pymysql.connect(host='localhost', port=3306, user='root', passwd='', autocommit=False)
        mycursor = conn.cursor()
    except Exception as e:
        print("DB Connection Error: ", e)
        return "Error", "Database Connection Error"

    mycursor.execute('CREATE DATABASE IF NOT EXISTS password_manager')
    mycursor.execute('USE password_manager')
    mycursor.execute('CREATE TABLE IF NOT EXISTS users (Id INT PRIMARY KEY AUTO_INCREMENT, Username VARCHAR(50) UNIQUE, Password VARCHAR(255))')
    mycursor.execute('CREATE TABLE IF NOT EXISTS data (Id INT PRIMARY KEY AUTO_INCREMENT, UserID INT NOT NULL, AccountName VARCHAR(255), Username VARCHAR(255), Password VARCHAR(255))')

    conn.commit()
    return None

def register_user(username,password):
    mycursor.execute('INSERT INTO users (Username,Password) VALUES (%s, %s)', (username, password))
    conn.commit()
    return

def authenticate(username):
    mycursor.execute('SELECT * FROM users WHERE username = %s', (username,))
    result = mycursor.fetchone()
    return result

def acc_exists(accountname, username, user_id):
    mycursor.execute('SELECT * FROM data WHERE AccountName = %s AND Username = %s AND UserID = %s', (accountname, username, user_id))
    result = mycursor.fetchone()
    return result

def insert(user_id, acc, user, password):
    mycursor.execute('INSERT INTO data (UserID, AccountName, Username, Password) VALUES (%s, %s, %s, %s)', (user_id, acc, user, password))
    conn.commit()

def fetch(user_id):
    mycursor.execute('SELECT AccountName, Username, Password FROM data WHERE UserID = %s', (user_id,))
    result = mycursor.fetchall()
    return result

connect_database()