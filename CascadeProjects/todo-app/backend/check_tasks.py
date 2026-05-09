import pymysql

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
        print("Checking tasks in database...")
        
        # Count tasks
        cursor.execute("SELECT COUNT(*) FROM tasks")
        count = cursor.fetchone()[0]
        print(f"Total tasks: {count}")
        
        # Show all tasks
        cursor.execute("SELECT id, title, priority, status, created_by FROM tasks")
        tasks = cursor.fetchall()
        
        if tasks:
            print("\nTasks found:")
            for task in tasks:
                print(f"ID: {task[0]}, Title: {task[1]}, Priority: {task[2]}, Status: {task[3]}, Created By: {task[4]}")
        else:
            print("No tasks found in database!")
        
        # Check activity log
        cursor.execute("SELECT COUNT(*) FROM activity_log")
        activity_count = cursor.fetchone()[0]
        print(f"\nTotal activities: {activity_count}")
        
        if activity_count > 0:
            cursor.execute("SELECT action, timestamp FROM activity_log ORDER BY timestamp DESC LIMIT 5")
            activities = cursor.fetchall()
            print("\nRecent activities:")
            for activity in activities:
                print(f"Action: {activity[0]}, Time: {activity[1]}")

finally:
    connection.close()
