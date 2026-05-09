-- Multi-User Shared To-Do Application Database Schema
-- MySQL Database Schema with Activity Tracking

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

-- Tasks table (shared among all users)
CREATE TABLE tasks (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    description TEXT,
    priority ENUM('High', 'Medium', 'Low') NOT NULL DEFAULT 'Medium',
    due_date DATETIME,
    status ENUM('Pending', 'Completed') NOT NULL DEFAULT 'Pending',
    created_by INT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (created_by) REFERENCES users(id) ON DELETE CASCADE,
    INDEX idx_priority (priority),
    INDEX idx_due_date (due_date),
    INDEX idx_status (status),
    INDEX idx_created_by (created_by)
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
('testuser', 'test@example.com', 'pbkdf2:sha256:260000$salt$hash'),
('user2', 'user2@example.com', 'pbkdf2:sha256:260000$salt$hash');

-- Sample shared tasks
INSERT INTO tasks (title, description, priority, due_date, created_by) VALUES 
('Complete project setup', 'Set up the full-stack todo application', 'High', '2026-03-25 18:00:00', 1),
('Review documentation', 'Read through the project requirements', 'Medium', '2026-03-24 15:00:00', 1),
('Test authentication', 'Test login and signup functionality', 'Low', '2026-03-26 10:00:00', 2);

-- Sample activity logs
INSERT INTO activity_log (user_id, task_id, action, new_value) VALUES 
(1, 1, 'Created', '{"title": "Complete project setup", "priority": "High"}'),
(1, 2, 'Created', '{"title": "Review documentation", "priority": "Medium"}'),
(2, 3, 'Created', '{"title": "Test authentication", "priority": "Low"}');
