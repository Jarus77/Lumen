"""
Authentication routes and helpers
"""
from flask import Blueprint, request, jsonify, current_app
from flask_login import login_user, logout_user, login_required, current_user
from models import db, User
from datetime import datetime
import re

auth_bp = Blueprint('auth', __name__, url_prefix='/api/auth')


@auth_bp.route('/register', methods=['POST'])
def register():
    """Register a new user"""
    try:
        data = request.json

        # Validate required fields
        if not data.get('username'):
            return jsonify({'error': 'Username is required'}), 400
        if not data.get('email'):
            return jsonify({'error': 'Email is required'}), 400
        if not data.get('password'):
            return jsonify({'error': 'Password is required'}), 400

        # Validate username format (alphanumeric and underscores only)
        if not re.match(r'^[a-zA-Z0-9_]{3,30}$', data['username']):
            return jsonify({'error': 'Username must be 3-30 characters and contain only letters, numbers, and underscores'}), 400

        # Validate email format
        if not re.match(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$', data['email']):
            return jsonify({'error': 'Invalid email format'}), 400

        # Validate password strength
        if len(data['password']) < 8:
            return jsonify({'error': 'Password must be at least 8 characters'}), 400

        # Check if user already exists
        if User.query.filter_by(username=data['username']).first():
            return jsonify({'error': 'Username already exists'}), 400
        if User.query.filter_by(email=data['email']).first():
            return jsonify({'error': 'Email already exists'}), 400

        # Create new user
        user = User(
            username=data['username'],
            email=data['email'],
            display_name=data.get('display_name', data['username'])
        )
        user.set_password(data['password'])

        db.session.add(user)
        db.session.commit()

        # Log user in
        login_user(user)

        return jsonify({
            'message': 'Registration successful',
            'user': user.to_dict(include_email=True)
        }), 201

    except Exception as e:
        db.session.rollback()
        current_app.logger.error(f"Registration error: {str(e)}")
        return jsonify({'error': 'Registration failed. Please try again.'}), 500


@auth_bp.route('/login', methods=['POST'])
def login():
    """Login user"""
    try:
        data = request.json

        # Validate required fields
        if not data.get('username') and not data.get('email'):
            return jsonify({'error': 'Username or email is required'}), 400
        if not data.get('password'):
            return jsonify({'error': 'Password is required'}), 400

        # Find user
        if data.get('username'):
            user = User.query.filter_by(username=data['username']).first()
        else:
            user = User.query.filter_by(email=data['email']).first()

        # Check credentials
        if not user or not user.check_password(data['password']):
            return jsonify({'error': 'Invalid credentials'}), 401

        # Update last login
        user.last_login = datetime.utcnow()
        db.session.commit()

        # Log user in
        login_user(user, remember=data.get('remember', False))

        return jsonify({
            'message': 'Login successful',
            'user': user.to_dict(include_email=True)
        }), 200

    except Exception as e:
        current_app.logger.error(f"Login error: {str(e)}")
        return jsonify({'error': 'Login failed. Please try again.'}), 500


@auth_bp.route('/logout', methods=['POST'])
def logout():
    """Logout user"""
    try:
        if current_user.is_authenticated:
            logout_user()
        # Always return success to ensure frontend clears state
        return jsonify({'message': 'Logout successful'}), 200
    except Exception as e:
        # Even if logout fails, return success to clear frontend
        return jsonify({'message': 'Logout successful'}), 200


@auth_bp.route('/me', methods=['GET'])
@login_required
def get_current_user():
    """Get current logged-in user"""
    return jsonify({
        'user': current_user.to_dict(include_email=True)
    }), 200


@auth_bp.route('/me', methods=['PUT'])
@login_required
def update_profile():
    """Update user profile"""
    try:
        data = request.json

        # Update allowed fields
        if data.get('display_name'):
            current_user.display_name = data['display_name']
        if data.get('avatar_url'):
            current_user.avatar_url = data['avatar_url']

        # Update password if provided
        if data.get('new_password'):
            if not data.get('current_password'):
                return jsonify({'error': 'Current password is required'}), 400
            if not current_user.check_password(data['current_password']):
                return jsonify({'error': 'Current password is incorrect'}), 401
            current_user.set_password(data['new_password'])

        db.session.commit()

        return jsonify({
            'message': 'Profile updated',
            'user': current_user.to_dict(include_email=True)
        }), 200

    except Exception as e:
        db.session.rollback()
        current_app.logger.error(f"Profile update error: {str(e)}")
        return jsonify({'error': 'Profile update failed. Please try again.'}), 500


@auth_bp.route('/check', methods=['GET'])
def check_auth():
    """Check if user is authenticated"""
    if current_user.is_authenticated:
        return jsonify({
            'authenticated': True,
            'user': current_user.to_dict(include_email=True)
        }), 200
    else:
        return jsonify({'authenticated': False}), 200
