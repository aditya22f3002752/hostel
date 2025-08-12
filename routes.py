from flask import render_template, request, redirect, url_for, flash, session, abort
from werkzeug.security import generate_password_hash, check_password_hash
from app import app, db
from models import User, RoomType

def login_required(f):
    """Decorator to require login"""
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    decorated_function.__name__ = f.__name__
    return decorated_function

def admin_required(f):
    """Decorator to require admin role"""
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        
        user = User.query.get(session['user_id'])
        if not user or not user.is_admin():
            abort(403)
        return f(*args, **kwargs)
    decorated_function.__name__ = f.__name__
    return decorated_function

@app.route('/')
def index():
    """Home page - redirect to login"""
    if 'user_id' in session:
        user = User.query.get(session['user_id'])
        if user and user.is_admin():
            return redirect(url_for('admin_dashboard'))
        else:
            return redirect(url_for('user_dashboard'))
    return redirect(url_for('login'))

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    """User registration"""
    if request.method == 'POST':
        username = request.form['username'].strip()
        email = request.form['email'].strip()
        password = request.form['password']
        room_number = request.form['room_number'].strip()
        room_type = request.form['room_type']
        
        # Validate input
        if not all([username, email, password, room_number, room_type]):
            flash('All fields are required', 'error')
            return render_template('signup.html', room_types=RoomType.query.all())
        
        # Check if user already exists
        if User.query.filter_by(username=username).first():
            flash('Username already exists', 'error')
            return render_template('signup.html', room_types=RoomType.query.all())
        
        if User.query.filter_by(email=email).first():
            flash('Email already registered', 'error')
            return render_template('signup.html', room_types=RoomType.query.all())
        
        # Create new user
        new_user = User(
            username=username,
            email=email,
            password_hash=generate_password_hash(password),
            room_number=room_number,
            room_type=room_type,
            role='user'
        )
        
        db.session.add(new_user)
        db.session.commit()
        
        flash('Registration successful! Please login.', 'success')
        return redirect(url_for('login'))
    
    room_types = RoomType.query.all()
    return render_template('signup.html', room_types=room_types)

@app.route('/login', methods=['GET', 'POST'])
def login():
    """User and admin login"""
    if request.method == 'POST':
        username = request.form['username'].strip()
        password = request.form['password']
        
        if not username or not password:
            flash('Username and password are required', 'error')
            return render_template('login.html')
        
        # Find user
        user = User.query.filter_by(username=username).first()
        
        if user and check_password_hash(user.password_hash, password):
            session['user_id'] = user.id
            session['username'] = user.username
            session['role'] = user.role
            
            flash(f'Welcome back, {user.username}!', 'success')
            
            # Redirect based on role
            if user.is_admin():
                return redirect(url_for('admin_dashboard'))
            else:
                return redirect(url_for('user_dashboard'))
        else:
            flash('Invalid username or password', 'error')
    
    return render_template('login.html')

@app.route('/logout')
def logout():
    """Logout user"""
    session.clear()
    flash('You have been logged out successfully', 'info')
    return redirect(url_for('login'))

@app.route('/admin')
@admin_required
def admin_dashboard():
    """Admin dashboard with user management"""
    users = User.query.filter_by(role='user').all()
    return render_template('admin_dashboard.html', users=users)

@app.route('/admin/add_user', methods=['GET', 'POST'])
@admin_required
def admin_add_user():
    """Admin form to add new user"""
    if request.method == 'POST':
        username = request.form['username'].strip()
        email = request.form['email'].strip()
        password = request.form['password']
        room_number = request.form['room_number'].strip()
        room_type = request.form['room_type']
        
        # Validate input
        if not all([username, email, password, room_number, room_type]):
            flash('All fields are required', 'error')
            return render_template('admin_add_user.html', room_types=RoomType.query.all())
        
        # Check if user already exists
        if User.query.filter_by(username=username).first():
            flash('Username already exists', 'error')
            return render_template('admin_add_user.html', room_types=RoomType.query.all())
        
        if User.query.filter_by(email=email).first():
            flash('Email already registered', 'error')
            return render_template('admin_add_user.html', room_types=RoomType.query.all())
        
        # Create new user
        new_user = User(
            username=username,
            email=email,
            password_hash=generate_password_hash(password),
            room_number=room_number,
            room_type=room_type,
            role='user'
        )
        
        db.session.add(new_user)
        db.session.commit()
        
        flash(f'User {username} added successfully!', 'success')
        return redirect(url_for('admin_dashboard'))
    
    room_types = RoomType.query.all()
    return render_template('admin_add_user.html', room_types=room_types)

@app.route('/admin/edit_user/<int:user_id>', methods=['GET', 'POST'])
@admin_required
def admin_edit_user(user_id):
    """Admin form to edit user details"""
    user = User.query.get_or_404(user_id)
    
    # Prevent editing admin users
    if user.is_admin():
        flash('Cannot edit admin users', 'error')
        return redirect(url_for('admin_dashboard'))
    
    if request.method == 'POST':
        username = request.form['username'].strip()
        email = request.form['email'].strip()
        room_number = request.form['room_number'].strip()
        room_type = request.form['room_type']
        password = request.form['password'].strip()
        
        # Validate input
        if not all([username, email, room_number, room_type]):
            flash('Username, email, room number, and room type are required', 'error')
            return render_template('admin_edit_user.html', user=user, room_types=RoomType.query.all())
        
        # Check for duplicate username/email (excluding current user)
        existing_user = User.query.filter_by(username=username).first()
        if existing_user and existing_user.id != user.id:
            flash('Username already exists', 'error')
            return render_template('admin_edit_user.html', user=user, room_types=RoomType.query.all())
        
        existing_email = User.query.filter_by(email=email).first()
        if existing_email and existing_email.id != user.id:
            flash('Email already registered', 'error')
            return render_template('admin_edit_user.html', user=user, room_types=RoomType.query.all())
        
        # Update user details
        user.username = username
        user.email = email
        user.room_number = room_number
        user.room_type = room_type
        
        # Update password if provided
        if password:
            user.password_hash = generate_password_hash(password)
        
        db.session.commit()
        flash(f'User {username} updated successfully!', 'success')
        return redirect(url_for('admin_dashboard'))
    
    room_types = RoomType.query.all()
    return render_template('admin_edit_user.html', user=user, room_types=room_types)

@app.route('/admin/delete_user/<int:user_id>')
@admin_required
def admin_delete_user(user_id):
    """Admin delete user"""
    user = User.query.get_or_404(user_id)
    
    # Prevent deleting admin users
    if user.is_admin():
        flash('Cannot delete admin users', 'error')
        return redirect(url_for('admin_dashboard'))
    
    username = user.username
    db.session.delete(user)
    db.session.commit()
    
    flash(f'User {username} deleted successfully!', 'success')
    return redirect(url_for('admin_dashboard'))

@app.route('/user')
@login_required
def user_dashboard():
    """User dashboard showing personal booking details"""
    user = User.query.get(session['user_id'])
    
    # Prevent admin from accessing user dashboard
    if user.is_admin():
        return redirect(url_for('admin_dashboard'))
    
    return render_template('user_dashboard.html', user=user)

@app.errorhandler(403)
def forbidden(error):
    flash('Access denied. You do not have permission to view this page.', 'error')
    return redirect(url_for('index'))

@app.errorhandler(404)
def not_found(error):
    flash('Page not found.', 'error')
    return redirect(url_for('index'))
