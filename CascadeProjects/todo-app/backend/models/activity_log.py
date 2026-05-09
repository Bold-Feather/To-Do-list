from datetime import datetime
from .database import db

class ActivityLog(db.Model):
    __tablename__ = 'activity_log'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    task_id = db.Column(db.Integer, db.ForeignKey('tasks.id'), nullable=False)
    action = db.Column(db.Enum('Created', 'Updated', 'Deleted', 'Completed', 'Reopened'), nullable=False)
    old_value = db.Column(db.Text)
    new_value = db.Column(db.Text)
    timestamp = db.Column(db.TIMESTAMP, default=datetime.utcnow)
    
    # Relationships
    user = db.relationship('User', backref='activities')
    task = db.relationship('Task', backref='activities')
    
    def to_dict(self):
        """Convert activity log object to dictionary"""
        return {
            'id': self.id,
            'user_id': self.user_id,
            'username': self.user.username if self.user else 'Unknown',
            'task_id': self.task_id,
            'task_title': self.task.title if self.task else 'Unknown',
            'action': self.action,
            'old_value': self.old_value,
            'new_value': self.new_value,
            'timestamp': self.timestamp.isoformat() if self.timestamp else None
        }
    
    @classmethod
    def log_activity(cls, user_id, task_id, action, old_value=None, new_value=None):
        """Log a user activity"""
        activity = cls(
            user_id=user_id,
            task_id=task_id,
            action=action,
            old_value=old_value,
            new_value=new_value
        )
        db.session.add(activity)
        return activity
    
    @classmethod
    def get_recent_activities(cls, limit=50):
        """Get recent activities ordered by timestamp"""
        return cls.query.order_by(cls.timestamp.desc()).limit(limit).all()
    
    @classmethod
    def get_task_activities(cls, task_id):
        """Get all activities for a specific task"""
        return cls.query.filter_by(task_id=task_id).order_by(cls.timestamp.desc()).all()
    
    @classmethod
    def get_user_activities(cls, user_id):
        """Get all activities by a specific user"""
        return cls.query.filter_by(user_id=user_id).order_by(cls.timestamp.desc()).all()
    
    @classmethod
    def get_user_recent_activities(cls, user_id, limit=50):
        """Get recent activities for a specific user ordered by timestamp"""
        return cls.query.filter_by(user_id=user_id).order_by(cls.timestamp.desc()).limit(limit).all()
