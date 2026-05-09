# Full-Stack Multi-User To-Do Application

A comprehensive to-do application with user authentication, task management, and priority-based sorting.

## Tech Stack

- **Backend**: Python Flask
- **Database**: MySQL
- **Frontend**: HTML with Tailwind CSS
- **Authentication**: Flask-Login with session management

## Features

- **User Authentication**: Secure login/signup system
- **Task Management**: Add, view, update, and delete tasks
- **Priority Levels**: High, Medium, Low with color coding
- **Due Dates**: Date/time tracking for each task
- **Automatic Sorting**: Priority first, then due date
- **Multi-User**: Each user has private task lists

## Project Structure

```
todo-app/
├── backend/
│   ├── models/          # Database models
│   ├── routes/          # API routes
│   ├── static/          # Static files (CSS, JS)
│   ├── templates/       # HTML templates
│   ├── app.py          # Main Flask application
│   └── requirements.txt # Python dependencies
├── frontend/
│   ├── css/            # Custom CSS files
│   └── js/             # JavaScript files
├── database/
│   ├── schema.sql      # Database schema
│   └── setup.sql       # Setup instructions
└── README.md
```

## Database Setup

1. Install MySQL Server
2. Connect to MySQL as root: `mysql -u root -p`
3. Run the schema: `source database/schema.sql`
4. (Optional) Create dedicated user: see `database/setup.sql`

## Installation & Running

### Backend Setup

1. Navigate to backend directory: `cd backend`
2. Install dependencies: `pip install -r requirements.txt`
3. Set environment variables:
   - `DATABASE_URL=mysql://username:password@localhost/todo_app`
   - `SECRET_KEY=your-secret-key`
4. Run the application: `python app.py`

### Frontend

The frontend is served by the Flask backend from the `backend/static` and `backend/templates` directories.

## API Endpoints

- `GET /` - Home page
- `GET /login` - Login page
- `POST /login` - Authenticate user
- `GET /signup` - Signup page
- `POST /signup` - Register new user
- `GET /dashboard` - User dashboard (tasks)
- `POST /tasks` - Create new task
- `PUT /tasks/<id>` - Update task
- `DELETE /tasks/<id>` - Delete task
- `GET /logout` - Logout user

## Priority Color Coding

- **High**: Red (#EF4444)
- **Medium**: Yellow (#F59E0B)
- **Low**: Green (#10B981)
