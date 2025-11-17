"""
Database Migration Setup Script
Run this to initialize Flask-Migrate for database migrations
"""
from flask import Flask
from flask_migrate import Migrate, init, migrate as create_migration, upgrade
from config import config
from models import db
import os
import sys

def setup_migrations():
    """Initialize Flask-Migrate for the application"""
    # Create Flask app
    env = os.environ.get('FLASK_ENV', 'development')
    app = Flask(__name__)
    app.config.from_object(config[env])

    # Initialize extensions
    db.init_app(app)

    # Initialize Flask-Migrate
    migrate = Migrate(app, db)

    with app.app_context():
        # Check if migrations folder exists
        migrations_dir = os.path.join(os.path.dirname(__file__), 'migrations')

        if not os.path.exists(migrations_dir):
            print("Initializing migrations...")
            init()
            print("✅ Migrations initialized!")
            print("\nNext steps:")
            print("1. Run 'flask db migrate -m \"Initial migration\"' to create first migration")
            print("2. Run 'flask db upgrade' to apply migrations")
        else:
            print("⚠️  Migrations directory already exists")
            print("Run 'flask db migrate -m \"description\"' to create new migration")
            print("Run 'flask db upgrade' to apply migrations")

if __name__ == '__main__':
    setup_migrations()
