import os
import logging
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase
from werkzeug.middleware.proxy_fix import ProxyFix

# Configure logging
logging.basicConfig(level=logging.DEBUG)

class Base(DeclarativeBase):
    pass

db = SQLAlchemy(model_class=Base)

# create the app
app = Flask(__name__)
app.secret_key = os.environ.get("SESSION_SECRET", "dev-secret-key-change-in-production")
app.wsgi_app = ProxyFix(app.wsgi_app, x_proto=1, x_host=1)

# configure the database
database_url = os.environ.get("DATABASE_URL")
if not database_url:
    # Default to SQLite if no DATABASE_URL is provided
    database_url = "sqlite:///hostel_management.db"

app.config["SQLALCHEMY_DATABASE_URI"] = database_url
app.config["SQLALCHEMY_ENGINE_OPTIONS"] = {
    "pool_recycle": 300,
    "pool_pre_ping": True,
}

# initialize the app with the extension
db.init_app(app)

def seed_database():
    """Seed the database with initial data if it's empty"""
    from werkzeug.security import generate_password_hash
    from models import User, RoomType
    
    # Check if data already exists
    if User.query.first():
        return
    
    # Create room types
    room_types = [
        RoomType(name="Single", description="Single occupancy room"),
        RoomType(name="Double", description="Double occupancy room"),
        RoomType(name="Triple", description="Triple occupancy room")
    ]
    
    for room_type in room_types:
        db.session.add(room_type)
    
    db.session.commit()
    
    # Create admin user
    admin_user = User(
        username="admin",
        email="admin@hostel.com",
        password_hash=generate_password_hash("admin123"),
        room_number="000",
        room_type="Admin",
        role="admin"
    )
    db.session.add(admin_user)
    
    # Create dummy users
    dummy_users = [
        User(
            username="john_doe",
            email="john@example.com",
            password_hash=generate_password_hash("password123"),
            room_number="101",
            room_type="Single",
            role="user"
        ),
        User(
            username="jane_smith",
            email="jane@example.com",
            password_hash=generate_password_hash("password123"),
            room_number="102",
            room_type="Double",
            role="user"
        ),
        User(
            username="mike_wilson",
            email="mike@example.com",
            password_hash=generate_password_hash("password123"),
            room_number="103",
            room_type="Triple",
            role="user"
        )
    ]
    
    for user in dummy_users:
        db.session.add(user)
    
    db.session.commit()
    print("Database seeded with initial data")

with app.app_context():
    # Import models to ensure tables are created
    from models import User, RoomType
    from routes import *  # Import all routes
    
    # Create all tables
    db.create_all()
    
    # Seed database with initial data
    seed_database()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)