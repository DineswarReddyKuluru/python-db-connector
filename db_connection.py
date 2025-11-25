import mysql.connector

def db_connection():
    
    # Now connect to the database
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="dinesh@9912",
            database="d5"
        )
        return connection
    except mysql.connector.Error as err:
        print(f"Error connecting to database: {err}")
        return None

a = db_connection()
if a:
    print("Connection successful:", a)
else:
    print("Failed to connect")
