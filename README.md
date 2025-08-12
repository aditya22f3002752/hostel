# Hostel Management System

A Flask-based web application for managing hostel users with role-based access control.

## Features

- **User Authentication**: Secure login/logout with password hashing
- **Role-based Access**: Admin and User dashboards with different permissions
- **User Management**: Admin can create, read, update, and delete users
- **Room Management**: Track room assignments and room types
- **Responsive UI**: Bootstrap-based interface with dark theme
- **SQLite Database**: Easy setup with automatic initialization

## Installation

### Local Development

1. Clone or download the project files

2. Install dependencies:
```bash
pip install flask flask-sqlalchemy werkzeug gunicorn psycopg2-binary email-validator
```

3. Set environment variables:
```bash
export SESSION_SECRET="your-secret-key-here"
export DATABASE_URL="sqlite:///hostel_management.db"  # or your PostgreSQL URL
```

4. Run the application:
```bash
python main.py
```

## Deployment to Render

### Option 1: One-Click Deploy (Recommended)
1. Upload all project files to a GitHub repository
2. Go to [Render](https://render.com) and click "New" → "Blueprint"  
3. Connect your GitHub repository - Render will detect `render.yaml`
4. Create a PostgreSQL database when prompted
5. Deploy automatically

### Option 2: Manual Setup
1. Create a new Web Service on Render
2. Connect your GitHub repository
3. Configure settings:
   - **Build Command:** `pip install -r render_requirements.txt`
   - **Start Command:** `gunicorn main:app --bind 0.0.0.0:$PORT`
4. Add environment variables:
   - `SESSION_SECRET`: Generate a random key
   - `DATABASE_URL`: Your PostgreSQL connection string
5. Deploy
