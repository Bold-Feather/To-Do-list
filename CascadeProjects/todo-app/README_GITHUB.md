# Todo App - Full-Stack Application

> **⚠️ Important**: This is a backend Flask application that requires a server to run. GitHub Pages only serves static files, so the full application cannot run directly on GitHub Pages.

## 🚀 Quick Start

### Option 1: Run Locally (Recommended)
```bash
# Clone repository
git clone <your-repo-url>
cd todo-app

# Setup database
mysql -u root -p
source database/schema.sql

# Install dependencies
cd backend
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env with your database credentials

# Run application
python app.py
```

### Option 2: Deploy to Cloud Services
This application needs to be deployed to a service that supports Python:
- **Heroku**: Full Flask application support
- **Vercel**: With serverless functions
- **DigitalOcean**: App Platform
- **AWS**: Elastic Beanstalk
- **Railway**: Simple deployment

## 📱 Features

- **User Authentication**: Secure login/signup with bcrypt
- **Task Management**: Create, read, update, delete tasks
- **Priority Levels**: High, Medium, Low with color coding
- **Due Dates**: Set deadlines for tasks
- **Multi-User**: Each user has private task lists
- **Activity Logging**: Track all changes

## 🛠️ Tech Stack

- **Backend**: Python Flask, SQLAlchemy, MySQL
- **Frontend**: HTML, Tailwind CSS, JavaScript
- **Authentication**: Flask-Login, bcrypt

## 📚 API Documentation

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/tasks` | Get user's tasks |
| POST | `/api/tasks` | Create new task |
| PUT | `/api/tasks/<id>` | Update task |
| DELETE | `/api/tasks/<id>` | Delete task |
| GET | `/api/activities` | Get activity log |

## 🔧 Configuration

### Environment Variables (.env)
```
SECRET_KEY=your-secret-key-here
DATABASE_URL=mysql+pymysql://username:password@localhost/todo_app
```

### Database Setup
1. Install MySQL Server
2. Create database: `mysql -u root -p < database/schema.sql`
3. Update `.env` with your credentials

## 🌐 Live Demo

Since this is a backend application, you need to run it locally or deploy to a cloud service. 

**Default Login**: `testuser` / `password123`

## 📁 Project Structure

```
todo-app/
├── backend/                 # Flask application
│   ├── models/             # Database models
│   ├── routes/             # API routes
│   ├── static/             # CSS, JS files
│   ├── templates/          # HTML templates
│   └── app.py            # Main application
├── database/              # Database schema
├── docs/                 # GitHub Pages documentation
└── README_GITHUB.md      # This file
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---

**Note**: The `docs/` folder contains a static GitHub Pages version that showcases the project documentation and features. For the full application, please run it locally or deploy to a cloud service.
