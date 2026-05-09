-- Database setup instructions
-- Run this script to create the database and tables

-- Step 1: Connect to MySQL as root
-- mysql -u root -p

-- Step 2: Run the schema file
-- source /path/to/todo-app/database/schema.sql

-- Step 3: Create a dedicated user for the application (recommended)
-- CREATE USER 'todo_user'@'localhost' IDENTIFIED BY 'your_secure_password';
-- GRANT ALL PRIVILEGES ON todo_app.* TO 'todo_user'@'localhost';
-- FLUSH PRIVILEGES;

-- Step 4: Verify the setup
-- USE todo_app;
-- SHOW TABLES;
-- DESCRIBE users;
-- DESCRIBE tasks;
