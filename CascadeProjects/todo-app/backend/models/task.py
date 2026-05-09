from datetime import datetime
from .database import db

class Task(db.Model):
    __tablename__ = 'tasks'
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(255), nullable=False)
    description = db.Column(db.Text)
    priority = db.Column(db.Enum('High', 'Medium', 'Low'), nullable=False, default='Medium')
    due_date = db.Column(db.DateTime)
    status = db.Column(db.Enum('Pending', 'Completed'), nullable=False, default='Pending')
    created_by = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    created_at = db.Column(db.TIMESTAMP, default=datetime.utcnow)
    updated_at = db.Column(db.TIMESTAMP, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationship with creator
    creator = db.relationship('User', backref='created_tasks', foreign_keys=[created_by])
    
    def to_dict(self):
        """Convert task object to dictionary"""
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'priority': self.priority,
            'due_date': self.due_date.isoformat() if self.due_date else None,
            'status': self.status,
            'created_by': self.created_by,
            'creator_name': self.creator.username if self.creator else 'Unknown',
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }
    
    @classmethod
    def get_sorted_tasks(cls):
        """Get all tasks sorted by priority and due date"""
        # Simple approach: get all tasks and sort in Python
        all_tasks = cls.query.all()
        
        # Define priority order
        priority_order = {'High': 1, 'Medium': 2, 'Low': 3}
        
        # Sort tasks by priority, then due date, then created_at
        sorted_tasks = sorted(
            all_tasks,
            key=lambda task: (
                priority_order.get(task.priority, 4),
                task.due_date or datetime.max,
                task.created_at
            )
        )
        
        return sorted_tasks
    
    @classmethod
    def get_user_sorted_tasks(cls, user_id):
        """Get tasks for a specific user sorted by priority and due date"""
        # Get tasks for the specific user
        user_tasks = cls.query.filter_by(created_by=user_id).all()
        
        # Define priority order
        priority_order = {'High': 1, 'Medium': 2, 'Low': 3}
        
        # Sort tasks by priority, then due date, then created_at
        sorted_tasks = sorted(
            user_tasks,
            key=lambda task: (
                priority_order.get(task.priority, 4),
                task.due_date or datetime.max,
                task.created_at
            )
        )
        
        return sorted_tasks
    
    def get_priority_color(self):
        """Get color code based on priority"""
        colors = {
            'High': '#EF4444',    # Red
            'Medium': '#F59E0B',  # Yellow
            'Low': '#10B981'      # Green
        }
        return colors.get(self.priority, '#6B7280')  # Default gray
