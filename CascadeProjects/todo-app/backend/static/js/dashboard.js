let currentFilter = 'all';
let tasks = [];
let activities = [];

// Initialize dashboard
document.addEventListener('DOMContentLoaded', function() {
    loadTasks();
    loadActivities();
    
    // Add task form submission
    document.getElementById('addTaskForm').addEventListener('submit', function(e) {
        e.preventDefault();
        addTask();
    });
    
    // Edit task form submission
    document.getElementById('editTaskForm').addEventListener('submit', function(e) {
        e.preventDefault();
        updateTask();
    });
});

// Load all tasks
async function loadTasks() {
    try {
        console.log('Loading tasks...');
        const response = await fetch('/api/tasks');
        console.log('Response status:', response.status);
        console.log('Response ok:', response.ok);
        
        if (response.ok) {
            tasks = await response.json();
            console.log('Tasks loaded:', tasks);
            renderTasks();
        } else {
            const errorText = await response.text();
            console.error('Failed to load tasks:', errorText);
            showError('Failed to load tasks: ' + errorText);
        }
    } catch (error) {
        console.error('Error loading tasks:', error);
        showError('Error loading tasks: ' + error.message);
    }
}

// Load activities
async function loadActivities() {
    try {
        const response = await fetch('/api/activities?limit=20');
        if (response.ok) {
            activities = await response.json();
            renderActivities();
        } else {
            showError('Failed to load activities');
        }
    } catch (error) {
        showError('Error loading activities: ' + error.message);
    }
}

// Render tasks based on current filter
function renderTasks() {
    const tasksList = document.getElementById('tasksList');
    
    // Filter tasks
    let filteredTasks = tasks;
    if (currentFilter !== 'all') {
        filteredTasks = tasks.filter(task => task.status === currentFilter);
    }
    
    if (filteredTasks.length === 0) {
        tasksList.innerHTML = `
            <div class="p-6 text-center text-gray-500">
                <p>No tasks found. ${currentFilter !== 'all' ? 'Try changing the filter or ' : ''}Add your first task above!</p>
            </div>
        `;
        return;
    }
    
    tasksList.innerHTML = filteredTasks.map(task => createTaskElement(task)).join('');
}

// Render activities
function renderActivities() {
    const activityLog = document.getElementById('activityLog');
    
    if (activities.length === 0) {
        activityLog.innerHTML = `
            <div class="p-4 text-center text-gray-500">
                <p>No activities yet</p>
            </div>
        `;
        return;
    }
    
    activityLog.innerHTML = activities.map(activity => createActivityElement(activity)).join('');
}

// Create task HTML element
function createTaskElement(task) {
    const priorityClass = `priority-${task.priority.toLowerCase()}`;
    const priorityBadgeClass = `priority-badge-${task.priority.toLowerCase()}`;
    const isCompleted = task.status === 'Completed';
    const dueDate = task.due_date ? new Date(task.due_date) : null;
    const dueDateStr = dueDate ? dueDate.toLocaleString() : 'No due date';
    
    return `
        <div class="p-4 ${priorityClass} ${isCompleted ? 'opacity-60' : ''}">
            <div class="flex items-start justify-between">
                <div class="flex-1">
                    <div class="flex items-center space-x-2 mb-2">
                        <h3 class="text-lg font-medium ${isCompleted ? 'line-through text-gray-500' : 'text-gray-900'}">
                            ${task.title}
                        </h3>
                        <span class="px-2 py-1 text-xs font-semibold text-white ${priorityBadgeClass}">
                            ${task.priority}
                        </span>
                        <span class="px-2 py-1 text-xs font-semibold ${isCompleted ? 'bg-green-100 text-green-800' : 'bg-yellow-100 text-yellow-800'}">
                            ${task.status}
                        </span>
                    </div>
                    
                    ${task.description ? `<p class="text-gray-600 mb-2">${task.description}</p>` : ''}
                    
                    <div class="flex items-center space-x-4 text-sm text-gray-500">
                        <span class="flex items-center">
                            <svg class="w-4 h-4 mr-1" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 7V3m8 4V3m-9 8h10M5 21h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v12a2 2 0 002 2z"></path>
                            </svg>
                            ${dueDateStr}
                        </span>
                        <span class="flex items-center">
                            <svg class="w-4 h-4 mr-1" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z"></path>
                            </svg>
                            Created by ${task.creator_name}
                        </span>
                        <span class="flex items-center">
                            <svg class="w-4 h-4 mr-1" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z"></path>
                            </svg>
                            ${new Date(task.created_at).toLocaleDateString()}
                        </span>
                    </div>
                </div>
                
                <div class="flex space-x-2 ml-4">
                    <button 
                        onclick="editTask(${task.id})"
                        class="text-blue-600 hover:text-blue-800 p-1"
                        title="Edit task"
                    >
                        <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M11 5H6a2 2 0 00-2 2v11a2 2 0 002 2h11a2 2 0 002-2v-5m-1.414-9.414a2 2 0 112.828 2.828L11.828 15H9v-2.828l8.586-8.586z"></path>
                        </svg>
                    </button>
                    <button 
                        onclick="deleteTask(${task.id})"
                        class="text-red-600 hover:text-red-800 p-1"
                        title="Delete task"
                    >
                        <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16"></path>
                        </svg>
                    </button>
                </div>
            </div>
        </div>
    `;
}

// Create activity HTML element
function createActivityElement(activity) {
    const actionColors = {
        'Created': 'text-green-600',
        'Updated': 'text-blue-600',
        'Deleted': 'text-red-600',
        'Completed': 'text-green-600',
        'Reopened': 'text-yellow-600'
    };
    
    const actionIcons = {
        'Created': '<path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4"></path>',
        'Updated': '<path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M11 5H6a2 2 0 00-2 2v11a2 2 0 002 2h11a2 2 0 002-2v-5m-1.414-9.414a2 2 0 112.828 2.828L11.828 15H9v-2.828l8.586-8.586z"></path>',
        'Deleted': '<path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16"></path>',
        'Completed': '<path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"></path>',
        'Reopened': '<path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 4v5h.582m15.356 2A8.001 8.001 0 004.582 9m0 0H9m11 11v-5h-.581m0 0a8.003 8.003 0 01-15.357-2m15.357 2H15"></path>'
    };
    
    const colorClass = actionColors[activity.action] || 'text-gray-600';
    const icon = actionIcons[activity.action] || '';
    const timestamp = new Date(activity.timestamp).toLocaleString();
    
    return `
        <div class="p-4 hover:bg-gray-50">
            <div class="flex items-start space-x-3">
                <div class="flex-shrink-0">
                    <div class="${colorClass}">
                        <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                            ${icon}
                        </svg>
                    </div>
                </div>
                <div class="flex-1 min-w-0">
                    <p class="text-sm text-gray-900">
                        <span class="font-medium">${activity.username}</span>
                        <span class="${colorClass} font-medium">${activity.action.toLowerCase()}</span>
                        <span class="text-gray-700">"${activity.task_title}"</span>
                    </p>
                    <p class="text-xs text-gray-500 mt-1">${timestamp}</p>
                </div>
            </div>
        </div>
    `;
}

// Add new task
async function addTask() {
    const form = document.getElementById('addTaskForm');
    const formData = new FormData(form);
    
    const taskData = {
        title: formData.get('title'),
        description: formData.get('description'),
        priority: formData.get('priority'),
        due_date: formData.get('due_date')
    };
    
    try {
        const response = await fetch('/api/tasks', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(taskData)
        });
        
        if (response.ok) {
            const newTask = await response.json();
            tasks.push(newTask);
            renderTasks();
            form.reset();
            loadActivities(); // Refresh activities
            showSuccess('Task added successfully!');
        } else {
            const error = await response.json();
            showError(error.error || 'Failed to add task');
        }
    } catch (error) {
        showError('Error adding task: ' + error.message);
    }
}

// Edit task
function editTask(taskId) {
    const task = tasks.find(t => t.id === taskId);
    if (!task) return;
    
    // Populate edit form
    document.getElementById('editTaskId').value = task.id;
    document.getElementById('editTaskTitle').value = task.title;
    document.getElementById('editTaskDescription').value = task.description || '';
    document.getElementById('editTaskPriority').value = task.priority;
    document.getElementById('editTaskStatus').value = task.status;
    
    // Format due date for datetime-local input
    if (task.due_date) {
        const dueDate = new Date(task.due_date);
        const offset = dueDate.getTimezoneOffset();
        dueDate.setMinutes(dueDate.getMinutes() - offset);
        document.getElementById('editTaskDueDate').value = dueDate.toISOString().slice(0, 16);
    } else {
        document.getElementById('editTaskDueDate').value = '';
    }
    
    // Show modal
    document.getElementById('editModal').classList.remove('hidden');
}

// Update task
async function updateTask() {
    const taskId = document.getElementById('editTaskId').value;
    const form = document.getElementById('editTaskForm');
    const formData = new FormData(form);
    
    const taskData = {
        title: formData.get('title'),
        description: formData.get('description'),
        priority: formData.get('priority'),
        status: formData.get('status'),
        due_date: formData.get('due_date')
    };
    
    try {
        const response = await fetch(`/api/tasks/${taskId}`, {
            method: 'PUT',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(taskData)
        });
        
        if (response.ok) {
            const updatedTask = await response.json();
            const index = tasks.findIndex(t => t.id === parseInt(taskId));
            if (index !== -1) {
                tasks[index] = updatedTask;
            }
            renderTasks();
            closeEditModal();
            loadActivities(); // Refresh activities
            showSuccess('Task updated successfully!');
        } else {
            const error = await response.json();
            showError(error.error || 'Failed to update task');
        }
    } catch (error) {
        showError('Error updating task: ' + error.message);
    }
}

// Delete task
async function deleteTask(taskId) {
    if (!confirm('Are you sure you want to delete this task?')) return;
    
    try {
        const response = await fetch(`/api/tasks/${taskId}`, {
            method: 'DELETE'
        });
        
        if (response.ok) {
            tasks = tasks.filter(t => t.id !== taskId);
            renderTasks();
            loadActivities(); // Refresh activities
            showSuccess('Task deleted successfully!');
        } else {
            const error = await response.json();
            showError(error.error || 'Failed to delete task');
        }
    } catch (error) {
        showError('Error deleting task: ' + error.message);
    }
}

// Close edit modal
function closeEditModal() {
    document.getElementById('editModal').classList.add('hidden');
}

// Filter tasks
function filterTasks(filter) {
    currentFilter = filter;
    
    // Update button styles
    document.querySelectorAll('.filter-btn').forEach(btn => {
        if (btn.dataset.filter === filter) {
            btn.className = 'filter-btn px-3 py-1 text-sm rounded-md bg-blue-100 text-blue-700';
        } else {
            btn.className = 'filter-btn px-3 py-1 text-sm rounded-md bg-gray-100 text-gray-700';
        }
    });
    
    renderTasks();
}

// Show success message
function showSuccess(message) {
    // Create flash message element
    const flashDiv = document.createElement('div');
    flashDiv.className = 'flash-success px-4 py-3 rounded-md mb-2';
    flashDiv.innerHTML = `<span class="block sm:inline">${message}</span>`;
    
    // Insert at the top of the main content
    const main = document.querySelector('main');
    main.insertBefore(flashDiv, main.firstChild);
    
    // Remove after 3 seconds
    setTimeout(() => {
        flashDiv.remove();
    }, 3000);
}

// Show error message
function showError(message) {
    // Create flash message element
    const flashDiv = document.createElement('div');
    flashDiv.className = 'flash-error px-4 py-3 rounded-md mb-2';
    flashDiv.innerHTML = `<span class="block sm:inline">${message}</span>`;
    
    // Insert at the top of the main content
    const main = document.querySelector('main');
    main.insertBefore(flashDiv, main.firstChild);
    
    // Remove after 5 seconds
    setTimeout(() => {
        flashDiv.remove();
    }, 5000);
}
