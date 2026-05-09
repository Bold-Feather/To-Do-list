import pymysql
import os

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
        print("Starting database migration...")
        
        # Check if created_by column exists
        cursor.execute("SHOW COLUMNS FROM tasks LIKE 'created_by'")
        if not cursor.fetchone():
            print("Adding created_by column...")
            cursor.execute("ALTER TABLE tasks ADD COLUMN created_by INT NOT NULL DEFAULT 1 AFTER id")
        
        # Drop existing foreign key constraint first, then drop user_id column
        try:
            cursor.execute("ALTER TABLE tasks DROP FOREIGN KEY tasks_ibfk_1")
            print("Dropped existing foreign key constraint...")
        except pymysql.err.OperationalError as e:
            print("No foreign key constraint to drop, continuing...")
        
        try:
            cursor.execute("ALTER TABLE tasks DROP COLUMN user_id")
            print("Dropped user_id column...")
        except pymysql.err.OperationalError as e:
            if "check that column" in str(e):
                print("user_id column doesn't exist, continuing...")
            else:
                raise
        
        # Add foreign key constraint for created_by if it doesn't exist
        try:
            cursor.execute("ALTER TABLE tasks ADD CONSTRAINT fk_tasks_created_by FOREIGN KEY (created_by) REFERENCES users(id) ON DELETE CASCADE")
            print("Added foreign key constraint...")
        except pymysql.err.OperationalError as e:
            if "Duplicate key name" in str(e) or "Duplicate foreign key constraint" in str(e):
                print("Foreign key constraint already exists...")
            else:
                print(f"Warning: Could not add foreign key constraint: {e}")
                # Continue without the constraint for now
        
        # Create activity_log table if it doesn't exist
        cursor.execute("SHOW TABLES LIKE 'activity_log'")
        if not cursor.fetchone():
            print("Creating activity_log table...")
            cursor.execute("""
                CREATE TABLE activity_log (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    user_id INT NOT NULL,
                    task_id INT NOT NULL,
                    action ENUM('Created', 'Updated', 'Deleted', 'Completed', 'Reopened') NOT NULL,
                    old_value TEXT,
                    new_value TEXT,
                    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
                    FOREIGN KEY (task_id) REFERENCES tasks(id) ON DELETE CASCADE,
                    INDEX idx_user_id (user_id),
                    INDEX idx_task_id (task_id),
                    INDEX idx_timestamp (timestamp)
                )
            """)
        
        # Update existing tasks to set created_by
        cursor.execute("UPDATE tasks SET created_by = 1 WHERE created_by = 1")
        
        # Add indexes
        indexes = [
            "CREATE INDEX idx_tasks_created_by ON tasks(created_by)",
            "CREATE INDEX idx_tasks_priority ON tasks(priority)",
            "CREATE INDEX idx_tasks_due_date ON tasks(due_date)",
            "CREATE INDEX idx_tasks_status ON tasks(status)"
        ]
        
        for index_sql in indexes:
            try:
                cursor.execute(index_sql)
                print(f"Created index: {index_sql}")
            except pymysql.err.OperationalError as e:
                if "Duplicate key name" in str(e) or "Duplicate index name" in str(e):
                    print(f"Index already exists: {index_sql}")
                else:
                    print(f"Warning: Could not create index: {e}")
                    continue
        
        connection.commit()
        print("Migration completed successfully!")
        
        # Show table structures
        cursor.execute("DESCRIBE tasks")
        print("\nTasks table structure:")
        for row in cursor.fetchall():
            print(row)
            
        cursor.execute("DESCRIBE activity_log")
        print("\nActivity log table structure:")
        for row in cursor.fetchall():
            print(row)

finally:
    connection.close()
