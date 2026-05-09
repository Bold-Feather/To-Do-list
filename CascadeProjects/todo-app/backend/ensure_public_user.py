import pymysql
from werkzeug.security import generate_password_hash

# Database connection
connection = pymysql.connect(
    host='localhost',
    user='root',
    password='aviral',
    database='todo_app',
    charset='utf8mb4'
)

try:
    with connection.cursor() as cursor:
        print("Creating/ensuring public user exists...")
        
        # Check if user with ID 1 exists
        cursor.execute("SELECT * FROM users WHERE id = 1")
        user = cursor.fetchone()
        
        if not user:
            print("Creating default public user (ID=1)...")
            password_hash = generate_password_hash('public123')
            cursor.execute("""
                INSERT INTO users (id, username, email, password_hash) 
                VALUES (1, 'public', 'public@example.com', %s)
            """, (password_hash,))
            print("Default public user created!")
        else:
            print("Public user already exists.")
        
        connection.commit()
        print("Public user setup complete!")

finally:
    connection.close()
