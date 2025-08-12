# Hostel Management System

## Overview

A Flask-based web application for managing hostel accommodations with role-based access control. The system provides separate interfaces for administrators to manage all users and for individual users to view their own booking details. Built with a focus on simplicity and ease of deployment.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Backend Architecture
- **Framework**: Flask with SQLAlchemy ORM for database operations
- **Database**: SQLite for development with configurable DATABASE_URL for production deployments
- **Authentication**: Session-based authentication with secure password hashing using Werkzeug
- **Authorization**: Role-based access control with decorators for login and admin requirements
- **Application Structure**: Modular design separating models, routes, and application configuration

### Frontend Architecture
- **Templating**: Jinja2 templates with a base template for consistent layout
- **Styling**: Bootstrap 5 with dark theme and Font Awesome icons
- **Responsive Design**: Mobile-friendly interface using Bootstrap's grid system
- **Navigation**: Dynamic navbar that adapts based on user role and authentication status

### Data Model
- **User Management**: User model with username, email, password hash, room assignments, and role designation
- **Room System**: RoomType model for categorizing different accommodation types
- **Role System**: Two-tier access (admin/user) with admin having full CRUD capabilities

### Security Features
- **Password Security**: Werkzeug password hashing for secure credential storage
- **Session Management**: Flask sessions for maintaining user state
- **Access Control**: Decorator-based route protection ensuring proper authorization
- **Input Validation**: Form validation and sanitization to prevent malicious input

### Application Flow
- **Authentication**: Unified login system that redirects users to appropriate dashboards based on role
- **Admin Functions**: Complete user lifecycle management including creation, editing, and deletion
- **User Functions**: Self-service dashboard for viewing personal booking information
- **Database Seeding**: Automatic initialization with sample data for immediate functionality

## External Dependencies

### Core Framework Dependencies
- **Flask**: Web framework for application structure and routing
- **Flask-SQLAlchemy**: Database ORM for data persistence and relationships
- **Werkzeug**: Security utilities for password hashing and middleware

### Frontend Dependencies
- **Bootstrap 5**: CSS framework for responsive design and component styling
- **Font Awesome**: Icon library for enhanced user interface elements

### Production Dependencies
- **Gunicorn**: WSGI HTTP server for production deployments
- **ProxyFix**: Middleware for proper header handling behind reverse proxies

### Database Options
- **SQLite**: Default database for development and simple deployments
- **PostgreSQL**: Configurable via DATABASE_URL environment variable for production use

### Deployment Considerations
- Environment-based configuration for database connections and session secrets
- Automatic table creation and data seeding on application startup
- Production-ready WSGI configuration with proper proxy handling