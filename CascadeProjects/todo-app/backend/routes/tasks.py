from flask import Blueprint, request, jsonify, render_template, flash, redirect, url_for
from flask_login import login_required, current_user
from models import Task, ActivityLog, User, db
from datetime import datetime
import json

tasks_bp = Blueprint('tasks', __name__)

@tasks_bp.route('/tasks', methods=['GET'])
@login_required
def get_tasks():
    """Get all tasks for the current user"""
    tasks = Task.get_user_sorted_tasks(current_user.id)
    return jsonify([task.to_dict() for task in tasks])

@tasks_bp.route('/tasks', methods=['POST'])
@login_required
def create_task():
    """Create a new task for the current user"""
    try:
        
        data = request.get_json() if request.is_json else request.form.to_dict()
        
        # Use current authenticated user
        user_id = current_user.id
        
        title = data.get('title', '').strip()
        description = data.get('description', '').strip()
        priority = data.get('priority', 'Medium')
        due_date_str = data.get('due_date', '')
        
        # Validation
        if not title:
            if request.is_json:
                return jsonify({'error': 'Title is required'}), 400
            flash('Task title is required', 'error')
            return redirect(url_for('main.dashboard'))
        
        # Parse due date
        due_date = None
        if due_date_str:
            try:
                due_date = datetime.fromisoformat(due_date_str.replace('Z', '+00:00'))
            except ValueError:
                if request.is_json:
                    return jsonify({'error': 'Invalid due date format'}), 400
                flash('Invalid due date format', 'error')
                return redirect(url_for('main.dashboard'))
        
        # Create task
        task = Task(
            title=title,
            description=description,
            priority=priority,
            due_date=due_date,
            created_by=user_id
        )
        
        db.session.add(task)
        db.session.flush()  # Get the task ID
        
        # Log activity
        ActivityLog.log_activity(
            user_id=user_id,
            task_id=task.id,
            action='Created',
            new_value=json.dumps({
                'title': title,
                'priority': priority,
                'description': description,
                'due_date': due_date_str
            })
        )
        
        db.session.commit()
        
        if request.is_json:
            return jsonify(task.to_dict()), 201
        flash('Task created successfully!', 'success')
        return redirect(url_for('main.dashboard'))
        
    except Exception as e:
        db.session.rollback()
        if request.is_json:
            return jsonify({'error': 'Failed to create task'}), 500
        flash('Failed to create task', 'error')
        return redirect(url_for('main.dashboard'))

@tasks_bp.route('/tasks/<int:task_id>', methods=['PUT'])
@login_required
def update_task(task_id):
    """Update an existing task - only task creator can update"""
    try:
        task = Task.query.get(task_id)
        
        if not task:
            if request.is_json:
                return jsonify({'error': 'Task not found'}), 404
            flash('Task not found', 'error')
            return redirect(url_for('main.dashboard'))
        
        # Check if current user is the task creator
        if task.created_by != current_user.id:
            if request.is_json:
                return jsonify({'error': 'Unauthorized - you can only edit your own tasks'}), 403
            flash('You can only edit your own tasks', 'error')
            return redirect(url_for('main.dashboard'))
        
        data = request.get_json() if request.is_json else request.form.to_dict()
        
        # Use current authenticated user
        user_id = current_user.id
        
        # Store old values for activity log
        old_values = {
            'title': task.title,
            'description': task.description,
            'priority': task.priority,
            'status': task.status,
            'due_date': task.due_date.isoformat() if task.due_date else None
        }
        
        # Track changes
        changes = {}
        
        # Update fields
        if 'title' in data:
            title = data['title'].strip()
            if not title:
                if request.is_json:
                    return jsonify({'error': 'Title is required'}), 400
                flash('Task title is required', 'error')
                return redirect(url_for('main.dashboard'))
            task.title = title
            changes['title'] = title
        
        if 'description' in data:
            new_description = data['description'].strip()
            task.description = new_description
            changes['description'] = new_description
        
        if 'priority' in data:
            if data['priority'] in ['High', 'Medium', 'Low']:
                task.priority = data['priority']
                changes['priority'] = data['priority']
        
        if 'status' in data:
            new_status = data['status']
            if new_status in ['Pending', 'Completed']:
                old_status = task.status
                task.status = new_status
                changes['status'] = new_status
                
                # Log specific status change
                action = 'Completed' if new_status == 'Completed' else 'Reopened'
                ActivityLog.log_activity(
                    user_id=user_id,
                    task_id=task.id,
                    action=action,
                    old_value=json.dumps({'status': old_status}),
                    new_value=json.dumps({'status': new_status})
                )
        
        if 'due_date' in data:
            due_date_str = data['due_date']
            if due_date_str:
                try:
                    task.due_date = datetime.fromisoformat(due_date_str.replace('Z', '+00:00'))
                    changes['due_date'] = due_date_str
                except ValueError:
                    if request.is_json:
                        return jsonify({'error': 'Invalid due date format'}), 400
                    flash('Invalid due date format', 'error')
                    return redirect(url_for('main.dashboard'))
            else:
                task.due_date = None
                changes['due_date'] = None
        
        # Log general update if there are changes
        if changes:
            ActivityLog.log_activity(
                user_id=user_id,
                task_id=task.id,
                action='Updated',
                old_value=json.dumps(old_values),
                new_value=json.dumps(changes)
            )
        
        db.session.commit()
        
        if request.is_json:
            return jsonify(task.to_dict())
        flash('Task updated successfully!', 'success')
        return redirect(url_for('main.dashboard'))
        
    except Exception as e:
        db.session.rollback()
        if request.is_json:
            return jsonify({'error': 'Failed to update task'}), 500
        flash('Failed to update task', 'error')
        return redirect(url_for('main.dashboard'))

@tasks_bp.route('/tasks/<int:task_id>', methods=['DELETE'])
@login_required
def delete_task(task_id):
    """Delete a task - only task creator can delete"""
    try:
        task = Task.query.get(task_id)
        
        if not task:
            if request.is_json:
                return jsonify({'error': 'Task not found'}), 404
            flash('Task not found', 'error')
            return redirect(url_for('main.dashboard'))
        
        # Check if current user is the task creator
        if task.created_by != current_user.id:
            if request.is_json:
                return jsonify({'error': 'Unauthorized - you can only delete your own tasks'}), 403
            flash('You can only delete your own tasks', 'error')
            return redirect(url_for('main.dashboard'))
        
        # Store task info for activity log before deletion
        task_info = {
            'title': task.title,
            'priority': task.priority,
            'status': task.status
        }
        
        # Use current authenticated user
        user_id = current_user.id
        
        # Log deletion before deleting the task
        ActivityLog.log_activity(
            user_id=user_id,
            task_id=task.id,
            action='Deleted',
            new_value=json.dumps(task_info)
        )
        
        db.session.delete(task)
        db.session.commit()
        
        if request.is_json:
            return jsonify({'message': 'Task deleted successfully'})
        flash('Task deleted successfully!', 'success')
        return redirect(url_for('main.dashboard'))
        
    except Exception as e:
        db.session.rollback()
        if request.is_json:
            return jsonify({'error': 'Failed to delete task'}), 500
        flash('Failed to delete task', 'error')
        return redirect(url_for('main.dashboard'))

@tasks_bp.route('/activities', methods=['GET'])
@login_required
def get_activities():
    """Get recent activities for the current user"""
    try:
        limit = request.args.get('limit', 50, type=int)
        activities = ActivityLog.get_user_recent_activities(user_id=current_user.id, limit=limit)
        return jsonify([activity.to_dict() for activity in activities])
    except Exception as e:
        return jsonify({'error': 'Failed to fetch activities'}), 500
