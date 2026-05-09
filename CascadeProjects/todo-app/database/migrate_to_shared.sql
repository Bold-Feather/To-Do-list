-- Migration script to convert from private tasks to shared tasks
-- Run this script to update your existing database

USE todo_app;

-- Add created_by column to tasks table if it doesn't exist
ALTER TABLE tasks 
ADD COLUMN created_by INT NOT NULL DEFAULT 1 AFTER id;

-- Add foreign key constraint for created_by
ALTER TABLE tasks 
ADD CONSTRAINT fk_tasks_created_by 
FOREIGN KEY (created_by) REFERENCES users(id) ON DELETE CASCADE;

-- Drop the old user_id column if it exists
ALTER TABLE tasks DROP COLUMN IF EXISTS user_id;

-- Create activity_log table
CREATE TABLE IF NOT EXISTS activity_log (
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

-- Update existing tasks to set created_by to the first user (assuming user_id=1 exists)
UPDATE tasks SET created_by = 1 WHERE created_by = 1;

-- Add indexes for better performance
CREATE INDEX IF NOT EXISTS idx_tasks_created_by ON tasks(created_by);
CREATE INDEX IF NOT EXISTS idx_tasks_priority ON tasks(priority);
CREATE INDEX IF NOT EXISTS idx_tasks_due_date ON tasks(due_date);
CREATE INDEX IF NOT EXISTS idx_tasks_status ON tasks(status);

-- Show the updated table structure
DESCRIBE tasks;
DESCRIBE activity_log;
