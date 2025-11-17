"""
Flask Re-Engineering: Backend API
This is the main entry point for the Python Flask backend
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import os
from werkzeug.utils import secure_filename

# Initialize Flask app
app = Flask(__name__)

# Configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['MAX_CONTENT_LENGTH'] = 500 * 1024 * 1024  # 500MB max file size
app.config['UPLOAD_FOLDER'] = 'uploads'

# Initialize database
db = SQLAlchemy(app)

# Enable CORS (allows frontend to talk to backend)
CORS(app)

# Create uploads folder if it doesn't exist
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# ============================================
# DATABASE MODELS
# ============================================

class Flask(db.Model):
    """
    Represents a single Flask project/file
    Think of it as a "document" containing videos and comments
    """
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, default='')
    video_url = db.Column(db.String(500))  # YouTube URL or file path
    video_source_type = db.Column(db.String(50), default='youtube')  # 'youtube' or 'upload'
    share_token = db.Column(db.String(50), unique=True)  # For sharing
    is_public = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationship
    comments = db.relationship('Comment', backref='flask', lazy=True, cascade='all, delete-orphan')
    tags = db.relationship('Tag', backref='flask', lazy=True, cascade='all, delete-orphan')
    
    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'video_url': self.video_url,
            'video_source_type': self.video_source_type,
            'share_token': self.share_token,
            'is_public': self.is_public,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat(),
            'comments_count': len(self.comments),
            'tags': [tag.to_dict() for tag in self.tags]
        }


class Comment(db.Model):
    """
    Represents a comment/feedback on a Flask video
    Attached to a specific timestamp
    """
    id = db.Column(db.Integer, primary_key=True)
    flask_id = db.Column(db.Integer, db.ForeignKey('flask.id'), nullable=False)
    text = db.Column(db.Text, nullable=False)
    timestamp = db.Column(db.Float, nullable=False)  # Seconds in video
    author = db.Column(db.String(100), default='Anonymous')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Optional: for future features
    attachment_url = db.Column(db.String(500))  # For images, etc
    
    def to_dict(self):
        return {
            'id': self.id,
            'flask_id': self.flask_id,
            'text': self.text,
            'timestamp': self.timestamp,
            'author': self.author,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat(),
            'attachment_url': self.attachment_url
        }


class Tag(db.Model):
    """
    Flexible tagging system for organizing feedback
    Examples: 'Done', 'Important', 'Review Later', 'Animation', etc.
    """
    id = db.Column(db.Integer, primary_key=True)
    flask_id = db.Column(db.Integer, db.ForeignKey('flask.id'), nullable=False)
    comment_id = db.Column(db.Integer, db.ForeignKey('comment.id'), nullable=True)
    name = db.Column(db.String(100), nullable=False)
    color = db.Column(db.String(7), default='#3B82F6')  # Hex color code
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'color': self.color
        }


# ============================================
# API ROUTES
# ============================================

@app.route('/api/health', methods=['GET'])
def health_check():
    """Simple health check endpoint"""
    return jsonify({'status': 'Backend is running!', 'timestamp': datetime.utcnow().isoformat()})


@app.route('/api/flasks', methods=['GET'])
def get_flasks():
    """Get all Flask projects"""
    try:
        flasks = Flask.query.all()
        return jsonify([flask.to_dict() for flask in flasks]), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/flasks', methods=['POST'])
def create_flask():
    """Create a new Flask project"""
    try:
        data = request.json
        
        # Validate required fields
        if not data.get('title'):
            return jsonify({'error': 'Title is required'}), 400
        
        # Generate unique share token
        import secrets
        share_token = secrets.token_urlsafe(16)
        
        flask = Flask(
            title=data.get('title'),
            description=data.get('description', ''),
            video_url=data.get('video_url', ''),
            video_source_type=data.get('video_source_type', 'youtube'),
            share_token=share_token,
            is_public=data.get('is_public', False)
        )
        
        db.session.add(flask)
        db.session.commit()
        
        return jsonify(flask.to_dict()), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500


@app.route('/api/flasks/<int:flask_id>', methods=['GET'])
def get_flask(flask_id):
    """Get a specific Flask project"""
    try:
        flask = Flask.query.get(flask_id)
        if not flask:
            return jsonify({'error': 'Flask not found'}), 404
        return jsonify(flask.to_dict()), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/flasks/<int:flask_id>', methods=['PUT'])
def update_flask(flask_id):
    """Update a Flask project"""
    try:
        flask = Flask.query.get(flask_id)
        if not flask:
            return jsonify({'error': 'Flask not found'}), 404
        
        data = request.json
        flask.title = data.get('title', flask.title)
        flask.description = data.get('description', flask.description)
        flask.video_url = data.get('video_url', flask.video_url)
        flask.is_public = data.get('is_public', flask.is_public)
        
        db.session.commit()
        return jsonify(flask.to_dict()), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500


@app.route('/api/flasks/<int:flask_id>', methods=['DELETE'])
def delete_flask(flask_id):
    """Delete a Flask project"""
    try:
        flask = Flask.query.get(flask_id)
        if not flask:
            return jsonify({'error': 'Flask not found'}), 404
        
        db.session.delete(flask)
        db.session.commit()
        return jsonify({'message': 'Flask deleted'}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500


# ============================================
# COMMENTS ENDPOINTS
# ============================================

@app.route('/api/flasks/<int:flask_id>/comments', methods=['GET'])
def get_comments(flask_id):
    """Get all comments for a Flask"""
    try:
        flask = Flask.query.get(flask_id)
        if not flask:
            return jsonify({'error': 'Flask not found'}), 404
        
        # Sort by timestamp
        comments = Comment.query.filter_by(flask_id=flask_id).order_by(Comment.timestamp).all()
        return jsonify([comment.to_dict() for comment in comments]), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/flasks/<int:flask_id>/comments', methods=['POST'])
def create_comment(flask_id):
    """Create a new comment on a Flask"""
    try:
        flask = Flask.query.get(flask_id)
        if not flask:
            return jsonify({'error': 'Flask not found'}), 404
        
        data = request.json
        
        # Validate required fields
        if not data.get('text'):
            return jsonify({'error': 'Comment text is required'}), 400
        
        if 'timestamp' not in data:
            return jsonify({'error': 'Timestamp is required'}), 400
        
        comment = Comment(
            flask_id=flask_id,
            text=data.get('text'),
            timestamp=data.get('timestamp'),
            author=data.get('author', 'Anonymous')
        )
        
        db.session.add(comment)
        db.session.commit()
        
        return jsonify(comment.to_dict()), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500


@app.route('/api/comments/<int:comment_id>', methods=['DELETE'])
def delete_comment(comment_id):
    """Delete a comment"""
    try:
        comment = Comment.query.get(comment_id)
        if not comment:
            return jsonify({'error': 'Comment not found'}), 404
        
        db.session.delete(comment)
        db.session.commit()
        return jsonify({'message': 'Comment deleted'}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500


# ============================================
# ERROR HANDLERS
# ============================================

@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Endpoint not found'}), 404


@app.errorhandler(500)
def internal_error(error):
    db.session.rollback()
    return jsonify({'error': 'Internal server error'}), 500


# ============================================
# DATABASE INITIALIZATION
# ============================================

def init_db():
    """Initialize the database"""
    with app.app_context():
        db.create_all()
        print("✅ Database initialized!")


# ============================================
# RUN APPLICATION
# ============================================

if __name__ == '__main__':
    init_db()  # Create tables on first run
    print("🚀 Flask backend starting on http://localhost:5000")
    app.run(debug=True, port=5000)