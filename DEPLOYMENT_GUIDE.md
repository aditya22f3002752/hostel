# Hostel Management System - Render Deployment Guide

## Files Included

This package contains all the necessary files for deploying your hostel management system:

### Backend Files:
- `main.py` - Entry point for the Flask application
- `app.py` - Flask app configuration and database setup
- `models.py` - Database models (User and RoomType)
- `routes.py` - All application routes and logic

### Frontend Files (Templates):
- `templates/base.html` - Base template with Bootstrap styling
- `templates/login.html` - Login page
- `templates/signup.html` - User registration page
- `templates/admin_dashboard.html` - Admin management interface
- `templates/admin_add_user.html` - Add user form
- `templates/admin_edit_user.html` - Edit user form
- `templates/user_dashboard.html` - User personal dashboard

### Deployment Files:
- `render_requirements.txt` - Python dependencies for Render
- `render.yaml` - Render configuration file
- `README.md` - Project documentation

## Deployment Steps for Render

### Option 1: Using render.yaml (Recommended)

1. **Upload all files** to a GitHub repository
2. **Connect to Render:**
   - Go to https://render.com
   - Click "New" → "Blueprint"
   - Connect your GitHub repository
   - Render will automatically detect the `render.yaml` file

3. **Configure Database:**
   - Render will prompt you to add a PostgreSQL database
   - Click "Create Database" 
   - Copy the DATABASE_URL from your database settings

4. **Deploy:**
   - Click "Create Web Service"
   - Your app will be deployed automatically

### Option 2: Manual Setup

1. **Upload files** to GitHub repository
2. **Create Web Service:**
   - Go to Render dashboard
   - Click "New" → "Web Service"
   - Connect your GitHub repo

3. **Configure Settings:**
   - **Build Command:** `pip install -r render_requirements.txt`
   - **Start Command:** `gunicorn main:app --bind 0.0.0.0:$PORT`
   - **Python Version:** 3.11

4. **Add Environment Variables:**
   - `SESSION_SECRET`: Generate a random secret key
   - `DATABASE_URL`: Your PostgreSQL connection string from Render

5. **Create Database:**
   - Go to Render dashboard
   - Click "New" → "PostgreSQL"
   - Copy the DATABASE_URL to your web service environment variables

## Default Credentials

Once deployed, use these credentials to access the system:

**Admin Access:**
- Username: `admin`
- Password: `admin123`

**Sample User:**
- Username: `john_doe`
- Password: `password123`

## Features

- ✅ User registration and authentication
- ✅ Admin dashboard with full user management
- ✅ User dashboard showing personal booking details
- ✅ Responsive Bootstrap design
- ✅ PostgreSQL database support
- ✅ Secure password hashing
- ✅ Session-based authentication

## Troubleshooting

1. **Database Connection Issues:**
   - Ensure DATABASE_URL is set correctly
   - Check that your PostgreSQL database is running

2. **Build Failures:**
   - Verify all files are uploaded correctly
   - Check that `render_requirements.txt` contains all dependencies

3. **Application Errors:**
   - Check Render logs for detailed error messages
   - Ensure SESSION_SECRET environment variable is set

## Support

If you encounter issues during deployment, check the Render documentation or contact their support team.