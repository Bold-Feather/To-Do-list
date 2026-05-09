-- Multi-User To-Do Application Database Schema
-- MySQL Database Schema

-- Create database
CREATE DATABASE IF NOT EXISTS todo_app CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE todo_app;

-- Users table for authentication
CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

-- Tasks table for storing user tasks
CREATE TABLE tasks (
    id INT AUTO_INCREMENT PRIMARY KEY,
    created_by INT NOT NULL,
    title VARCHAR(255) NOT NULL,
    description TEXT,
    priority ENUM('High', 'Medium', 'Low') NOT NULL DEFAULT 'Medium',
    due_date DATETIME,
    status ENUM('Pending', 'Completed') NOT NULL DEFAULT 'Pending',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (created_by) REFERENCES users(id) ON DELETE CASCADE,
    INDEX idx_created_by (created_by),
    INDEX idx_priority (priority),
    INDEX idx_due_date (due_date),
    INDEX idx_status (status)
);

-- Activity log table for tracking user actions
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
);

-- Insert sample data for testing (optional)
-- Sample user (password: 'password123')
INSERT INTO users (username, email, password_hash) VALUES 
('testuser', 'test@example.com', '$2b$12$dBBOV2klWcTUb9bTjcMD1e3rK51c77xtVMDJeE6X.HvK4CexoF1S2');

-- Sample tasks for test user
INSERT INTO tasks (created_by, title, description, priority, due_date) VALUES 
(1, 'Complete project setup', 'Set up the full-stack todo application', 'High', '2026-03-25 18:00:00'),
(1, 'Review documentation', 'Read through the project requirements', 'Medium', '2026-03-24 15:00:00'),
(1, 'Test authentication', 'Test login and signup functionality', 'Low', '2026-03-26 10:00:00');
