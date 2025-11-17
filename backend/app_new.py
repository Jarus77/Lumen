"""
Flask Video Collaboration Application - Enhanced Version
Main application with authentication, WebSocket, and full features
"""
from flask import Flask, request, jsonify, session, send_from_directory
from flask_cors import CORS
from flask_socketio import SocketIO, emit, join_room, leave_room, rooms
from flask_login import LoginManager, login_required, current_user
from flask_wtf.csrf import CSRFProtect
from werkzeug.utils import secure_filename
import os
import secrets
from datetime import datetime
import logging

# Import config and models
from config import config
from models import db, User, Flask as FlaskModel, Comment, Tag, Asset, CanvasElement, Activity, Reaction
from auth import auth_bp

# Initialize Flask app
env = os.environ.get('FLASK_ENV', 'development')
app = Flask(__name__)
app.config.from_object(config[env])

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize extensions
db.init_app(app)
CORS(app, supports_credentials=True, origins=app.config['CORS_ORIGINS'], max_age=3600)
csrf = CSRFProtect(app)
socketio = SocketIO(app, cors_allowed_origins=app.config['CORS_ORIGINS'], async_mode='threading')

# Initialize Flask-Login
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'auth.login'

# Exempt auth routes and websocket from CSRF
csrf.exempt(auth_bp)

# Note: We'll manually exempt file upload routes below since they use FormData

# Create uploads folder
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Register blueprints
app.register_blueprint(auth_bp)


@login_manager.user_loader
def load_user(user_id):
    """Load user for Flask-Login"""
    return User.query.get(int(user_id))


# ============================================
# HEALTH CHECK
# ============================================

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'Backend is running!',
        'timestamp': datetime.utcnow().isoformat(),
        'version': '2.0',
        'features': ['auth', 'websocket', 'video-recording', 'file-upload']
    }), 200


# ============================================
# VIDEO PROCESSING HELPERS
# ============================================

def extract_video_metadata(filepath):
    """Extract metadata from video file"""
    try:
        from moviepy.editor import VideoFileClip
        clip = VideoFileClip(filepath)
        duration = clip.duration
        width, height = clip.size
        fps = clip.fps
        clip.close()

        return {
            'duration': duration,
            'width': width,
            'height': height,
            'fps': fps
        }
    except ImportError:
        print("MoviePy not installed - skipping metadata extraction")
        return None
    except Exception as e:
        print(f"Error extracting metadata: {e}")
        return None


def generate_thumbnail(video_path, thumbnail_path, time=1.0):
    """Generate thumbnail from video at specified time"""
    try:
        from moviepy.editor import VideoFileClip
        from PIL import Image

        clip = VideoFileClip(video_path)
        # Get frame at 1 second (or 10% of video if shorter)
        time = min(time, clip.duration * 0.1)
        frame = clip.get_frame(time)
        clip.close()

        # Convert to PIL Image and save
        img = Image.fromarray(frame)
        # Resize to standard thumbnail size
        # Use LANCZOS with fallback for older Pillow versions
        try:
            resample_filter = Image.Resampling.LANCZOS
        except AttributeError:
            resample_filter = Image.LANCZOS
        img.thumbnail((320, 180), resample_filter)
        img.save(thumbnail_path, 'JPEG', quality=85)

        return True
    except ImportError:
        print("MoviePy or PIL not installed - skipping thumbnail generation")
        return False
    except Exception as e:
        print(f"Error generating thumbnail: {e}")
        return False


# ============================================
# FILE SERVING ROUTES
# ============================================

def validate_filename(filename):
    """Validate filename to prevent path traversal attacks"""
    # Secure the filename
    filename = secure_filename(filename)

    # Additional checks for path traversal
    if not filename or filename == '.' or filename == '..':
        return None
    if '/' in filename or '\\' in filename:
        return None
    if filename.startswith('.'):
        return None

    return filename


def validate_timestamp(timestamp, max_duration=None):
    """Validate timestamp value"""
    try:
        timestamp = float(timestamp)

        # Check for negative values
        if timestamp < 0:
            return None

        # Check against max duration if provided
        if max_duration is not None and timestamp > max_duration:
            return None

        return timestamp
    except (ValueError, TypeError):
        return None


@app.route('/uploads/videos/<path:filename>')
def serve_video(filename):
    """Serve uploaded video files"""
    try:
        # Validate filename to prevent path traversal
        safe_filename = validate_filename(filename)
        if not safe_filename:
            logger.warning(f"Invalid filename attempt: {filename}")
            return jsonify({'error': 'Invalid filename'}), 400

        upload_dir = os.path.join(app.root_path, 'uploads', 'videos')

        # Verify file exists and is in correct directory
        file_path = os.path.join(upload_dir, safe_filename)
        if not os.path.exists(file_path):
            return jsonify({'error': 'Video not found'}), 404

        # Check that resolved path is still within upload directory
        if not os.path.realpath(file_path).startswith(os.path.realpath(upload_dir)):
            logger.warning(f"Path traversal attempt: {filename}")
            return jsonify({'error': 'Access denied'}), 403

        return send_from_directory(upload_dir, safe_filename)
    except Exception as e:
        logger.error(f"Error serving video: {str(e)}")
        return jsonify({'error': 'Video not found'}), 404


@app.route('/uploads/recordings/<path:filename>')
def serve_recording(filename):
    """Serve recorded video comment files"""
    try:
        # Validate filename to prevent path traversal
        safe_filename = validate_filename(filename)
        if not safe_filename:
            logger.warning(f"Invalid filename attempt: {filename}")
            return jsonify({'error': 'Invalid filename'}), 400

        upload_dir = os.path.join(app.root_path, 'uploads', 'recordings')

        # Verify file exists and is in correct directory
        file_path = os.path.join(upload_dir, safe_filename)
        if not os.path.exists(file_path):
            return jsonify({'error': 'Recording not found'}), 404

        # Check that resolved path is still within upload directory
        if not os.path.realpath(file_path).startswith(os.path.realpath(upload_dir)):
            logger.warning(f"Path traversal attempt: {filename}")
            return jsonify({'error': 'Access denied'}), 403

        return send_from_directory(upload_dir, safe_filename)
    except Exception as e:
        logger.error(f"Error serving recording: {str(e)}")
        return jsonify({'error': 'Recording not found'}), 404


@app.route('/uploads/thumbnails/<path:filename>')
def serve_thumbnail(filename):
    """Serve video thumbnail files"""
    try:
        # Validate filename to prevent path traversal
        safe_filename = validate_filename(filename)
        if not safe_filename:
            logger.warning(f"Invalid filename attempt: {filename}")
            return jsonify({'error': 'Invalid filename'}), 400

        upload_dir = os.path.join(app.root_path, 'uploads', 'thumbnails')

        # Verify file exists and is in correct directory
        file_path = os.path.join(upload_dir, safe_filename)
        if not os.path.exists(file_path):
            return jsonify({'error': 'Thumbnail not found'}), 404

        # Check that resolved path is still within upload directory
        if not os.path.realpath(file_path).startswith(os.path.realpath(upload_dir)):
            logger.warning(f"Path traversal attempt: {filename}")
            return jsonify({'error': 'Access denied'}), 403

        return send_from_directory(upload_dir, safe_filename)
    except Exception as e:
        logger.error(f"Error serving thumbnail: {str(e)}")
        return jsonify({'error': 'Thumbnail not found'}), 404


# ============================================
# FLASK PROJECT ROUTES
# ============================================

@app.route('/api/flasks', methods=['GET'])
@login_required
def get_flasks():
    """Get all Flask projects for current user"""
    try:
        # Get user's own flasks
        flasks = FlaskModel.query.filter_by(owner_id=current_user.id).order_by(FlaskModel.updated_at.desc()).all()
        return jsonify([flask.to_dict() for flask in flasks]), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/flasks', methods=['POST'])
@login_required
def create_flask():
    """Create a new Flask project"""
    try:
        data = request.json

        # Validate required fields
        if not data.get('title'):
            return jsonify({'error': 'Title is required'}), 400

        # Generate unique share token
        share_token = secrets.token_urlsafe(16)

        flask = FlaskModel(
            title=data['title'],
            description=data.get('description', ''),
            video_url=data.get('video_url', ''),
            video_source_type=data.get('video_source_type', 'youtube'),
            video_duration=data.get('video_duration'),
            share_token=share_token,
            is_public=data.get('is_public', False),
            owner_id=current_user.id
        )

        db.session.add(flask)
        db.session.commit()

        # Log activity
        activity = Activity(
            flask_id=flask.id,
            user_id=current_user.id,
            activity_type='flask_created',
            description=f'{current_user.display_name or current_user.username} created this Flask'
        )
        db.session.add(activity)
        db.session.commit()

        return jsonify(flask.to_dict()), 201

    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500


@app.route('/api/flasks/upload', methods=['POST'])
@csrf.exempt  # Exempt from CSRF for file uploads (uses FormData)
@login_required
def upload_flask():
    """Create a new Flask project with video file upload"""
    try:
        # Check if video file is present
        if 'video' not in request.files:
            return jsonify({'error': 'No video file provided'}), 400

        video_file = request.files['video']
        if video_file.filename == '':
            return jsonify({'error': 'No video file selected'}), 400

        # Validate file extension
        allowed_extensions = {'.mp4', '.webm', '.mov', '.avi', '.mkv'}
        file_ext = os.path.splitext(video_file.filename)[1].lower()
        if file_ext not in allowed_extensions:
            return jsonify({'error': 'Invalid file type. Allowed: MP4, WebM, MOV, AVI, MKV'}), 400

        # Create uploads directory if it doesn't exist
        upload_dir = os.path.join(app.root_path, 'uploads', 'videos')
        os.makedirs(upload_dir, exist_ok=True)

        # Generate unique filename
        filename = secure_filename(f"{secrets.token_urlsafe(16)}{file_ext}")
        filepath = os.path.join(upload_dir, filename)

        # Save the file
        video_file.save(filepath)

        # Get form data
        title = request.form.get('title')
        if not title:
            os.remove(filepath)  # Clean up uploaded file
            return jsonify({'error': 'Title is required'}), 400

        description = request.form.get('description', '')
        is_public = request.form.get('is_public', 'false').lower() == 'true'

        # Extract video metadata
        metadata = extract_video_metadata(filepath)
        video_duration = metadata['duration'] if metadata else None

        # Generate thumbnail
        thumbnail_dir = os.path.join(app.root_path, 'uploads', 'thumbnails')
        os.makedirs(thumbnail_dir, exist_ok=True)
        thumbnail_filename = f"{os.path.splitext(filename)[0]}.jpg"
        thumbnail_path = os.path.join(thumbnail_dir, thumbnail_filename)
        thumbnail_generated = generate_thumbnail(filepath, thumbnail_path)

        # Generate unique share token
        share_token = secrets.token_urlsafe(16)

        # Create Flask entry with uploaded video path
        flask = FlaskModel(
            title=title,
            description=description,
            video_url=f"/uploads/videos/{filename}",  # Relative path for serving
            video_source_type='upload',
            video_duration=video_duration,
            thumbnail_url=f"/uploads/thumbnails/{thumbnail_filename}" if thumbnail_generated else None,
            share_token=share_token,
            is_public=is_public,
            owner_id=current_user.id
        )

        db.session.add(flask)
        db.session.commit()

        # Log activity
        activity = Activity(
            flask_id=flask.id,
            user_id=current_user.id,
            activity_type='flask_created',
            description=f'{current_user.display_name or current_user.username} created this Flask with uploaded video'
        )
        db.session.add(activity)
        db.session.commit()

        return jsonify(flask.to_dict()), 201

    except Exception as e:
        db.session.rollback()
        # Try to clean up uploaded file if it exists
        if 'filepath' in locals() and os.path.exists(filepath):
            os.remove(filepath)
        return jsonify({'error': str(e)}), 500


@app.route('/api/flasks/<int:flask_id>', methods=['GET'])
def get_flask(flask_id):
    """Get a specific Flask project"""
    try:
        flask = FlaskModel.query.get(flask_id)
        if not flask:
            return jsonify({'error': 'Flask not found'}), 404

        # Check permissions - public flasks are accessible to all
        # Private flasks require authentication and ownership
        if not flask.is_public:
            # User must be authenticated
            if not current_user.is_authenticated:
                return jsonify({'error': 'Authentication required'}), 401

            # User must own the flask
            if flask.owner_id != current_user.id:
                return jsonify({'error': 'Access denied'}), 403

        return jsonify(flask.to_dict()), 200
    except Exception as e:
        logger.error(f"Error fetching flask {flask_id}: {str(e)}")
        return jsonify({'error': 'Failed to fetch flask'}), 500


@app.route('/api/flasks/<int:flask_id>', methods=['PUT'])
@login_required
def update_flask(flask_id):
    """Update a Flask project"""
    try:
        flask = FlaskModel.query.get(flask_id)
        if not flask:
            return jsonify({'error': 'Flask not found'}), 404

        # Check ownership
        if flask.owner_id != current_user.id:
            return jsonify({'error': 'Access denied'}), 403

        data = request.json
        if 'title' in data:
            flask.title = data['title']
        if 'description' in data:
            flask.description = data['description']
        if 'video_url' in data:
            flask.video_url = data['video_url']
        if 'video_duration' in data:
            flask.video_duration = data['video_duration']
        if 'is_public' in data:
            flask.is_public = data['is_public']

        db.session.commit()

        # Notify connected users via WebSocket
        socketio.emit('flask_updated', flask.to_dict(), room=f'flask_{flask_id}')

        return jsonify(flask.to_dict()), 200

    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500


@app.route('/api/flasks/<int:flask_id>', methods=['DELETE'])
@login_required
def delete_flask(flask_id):
    """Delete a Flask project"""
    try:
        flask = FlaskModel.query.get(flask_id)
        if not flask:
            return jsonify({'error': 'Flask not found'}), 404

        # Check ownership
        if flask.owner_id != current_user.id:
            return jsonify({'error': 'Access denied'}), 403

        db.session.delete(flask)
        db.session.commit()

        return jsonify({'message': 'Flask deleted'}), 200

    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500


# ============================================
# COMMENTS ROUTES
# ============================================

@app.route('/api/flasks/<int:flask_id>/comments', methods=['GET'])
def get_comments(flask_id):
    """Get all comments for a Flask"""
    try:
        flask = FlaskModel.query.get(flask_id)
        if not flask:
            return jsonify({'error': 'Flask not found'}), 404

        # Check permissions
        if not flask.is_public and (not current_user.is_authenticated or flask.owner_id != current_user.id):
            return jsonify({'error': 'Access denied'}), 403

        # Get only top-level comments (replies are nested)
        comments = Comment.query.filter_by(
            flask_id=flask_id,
            parent_id=None
        ).order_by(Comment.timestamp).all()

        return jsonify([comment.to_dict() for comment in comments]), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/flasks/<int:flask_id>/comments', methods=['POST'])
@login_required
def create_comment(flask_id):
    """Create a new comment"""
    try:
        flask = FlaskModel.query.get(flask_id)
        if not flask:
            return jsonify({'error': 'Flask not found'}), 404

        # Check permissions
        if not flask.allow_comments:
            return jsonify({'error': 'Comments are disabled'}), 403

        data = request.json

        # Validate required fields
        if not data.get('text') and not data.get('recording_url'):
            return jsonify({'error': 'Comment content is required'}), 400
        if 'timestamp' not in data:
            return jsonify({'error': 'Timestamp is required'}), 400

        # Validate timestamp
        timestamp = validate_timestamp(data['timestamp'], flask.video_duration)
        if timestamp is None:
            return jsonify({'error': 'Invalid timestamp'}), 400

        # Validate end_timestamp if provided
        end_timestamp = None
        if data.get('end_timestamp'):
            end_timestamp = validate_timestamp(data['end_timestamp'], flask.video_duration)
            if end_timestamp is None or end_timestamp < timestamp:
                return jsonify({'error': 'Invalid end timestamp'}), 400

        # Validate parent comment if replying
        parent_id = data.get('parent_id')
        if parent_id:
            parent_comment = Comment.query.get(parent_id)
            if not parent_comment:
                return jsonify({'error': 'Parent comment not found'}), 404
            if parent_comment.flask_id != flask_id:
                return jsonify({'error': 'Parent comment belongs to different flask'}), 400

        comment = Comment(
            flask_id=flask_id,
            author_id=current_user.id,
            comment_type=data.get('comment_type', 'text'),
            text=data.get('text'),
            recording_url=data.get('recording_url'),
            recording_duration=data.get('recording_duration'),
            thumbnail_url=data.get('thumbnail_url'),
            timestamp=timestamp,
            end_timestamp=end_timestamp,
            parent_id=parent_id
        )

        db.session.add(comment)
        db.session.commit()

        # Log activity
        activity = Activity(
            flask_id=flask_id,
            user_id=current_user.id,
            activity_type='comment_added',
            description=f'{current_user.display_name or current_user.username} added a comment',
            extra_data={'comment_id': comment.id, 'timestamp': comment.timestamp}
        )
        db.session.add(activity)
        db.session.commit()

        # Emit WebSocket event
        socketio.emit('comment_created', comment.to_dict(), room=f'flask_{flask_id}')

        return jsonify(comment.to_dict()), 201

    except Exception as e:
        db.session.rollback()
        logger.error(f"Error creating comment: {str(e)}")
        return jsonify({'error': 'Failed to create comment'}), 500


@app.route('/api/flasks/<int:flask_id>/comments/recording', methods=['POST'])
@csrf.exempt  # Exempt from CSRF for file uploads (uses FormData)
@login_required
def upload_recording(flask_id):
    """Upload a recorded video comment"""
    try:
        flask = FlaskModel.query.get(flask_id)
        if not flask:
            return jsonify({'error': 'Flask not found'}), 404

        # Check permissions
        if not flask.allow_comments:
            return jsonify({'error': 'Comments are disabled'}), 403

        # Validate file exists
        if 'video' not in request.files:
            return jsonify({'error': 'No video file provided'}), 400

        video_file = request.files['video']

        if video_file.filename == '':
            return jsonify({'error': 'Empty filename'}), 400

        # Validate file extension
        allowed_extensions = {'.mp4', '.webm', '.mov', '.avi'}
        file_ext = os.path.splitext(video_file.filename)[1].lower()
        if file_ext not in allowed_extensions:
            return jsonify({'error': 'Invalid file type'}), 400

        # Create recordings directory
        upload_dir = os.path.join(app.root_path, 'uploads', 'recordings')
        os.makedirs(upload_dir, exist_ok=True)

        # Generate unique filename
        filename = secure_filename(f"{secrets.token_urlsafe(16)}{file_ext}")
        filepath = os.path.join(upload_dir, filename)

        # Save file
        video_file.save(filepath)

        # Get form data
        timestamp = request.form.get('timestamp')
        text = request.form.get('text', '')
        comment_type = request.form.get('comment_type', 'video')

        if not timestamp:
            return jsonify({'error': 'Timestamp is required'}), 400

        # Create comment with recording
        comment = Comment(
            flask_id=flask_id,
            author_id=current_user.id,
            comment_type=comment_type,
            text=text,
            recording_url=f"/uploads/recordings/{filename}",
            timestamp=float(timestamp),
        )

        db.session.add(comment)
        db.session.commit()

        # Log activity
        activity = Activity(
            flask_id=flask_id,
            user_id=current_user.id,
            activity_type='comment_added',
            description=f'{current_user.display_name or current_user.username} added a video comment',
            extra_data={'comment_id': comment.id, 'timestamp': comment.timestamp}
        )
        db.session.add(activity)
        db.session.commit()

        # Emit WebSocket event
        socketio.emit('comment_created', comment.to_dict(), room=f'flask_{flask_id}')

        return jsonify(comment.to_dict()), 201

    except Exception as e:
        db.session.rollback()
        # Clean up file on error
        if 'filepath' in locals() and os.path.exists(filepath):
            os.remove(filepath)
        return jsonify({'error': str(e)}), 500


@app.route('/api/comments/<int:comment_id>', methods=['PUT'])
@login_required
def update_comment(comment_id):
    """Update a comment"""
    try:
        comment = Comment.query.get(comment_id)
        if not comment:
            return jsonify({'error': 'Comment not found'}), 404

        # Check ownership
        if comment.author_id != current_user.id:
            return jsonify({'error': 'Access denied'}), 403

        data = request.json
        if 'text' in data:
            comment.text = data['text']
        if 'is_resolved' in data:
            comment.is_resolved = data['is_resolved']
            if data['is_resolved']:
                comment.resolved_at = datetime.utcnow()
                comment.resolved_by_id = current_user.id
        if 'canvas_x' in data:
            comment.canvas_x = data['canvas_x']
        if 'canvas_y' in data:
            comment.canvas_y = data['canvas_y']

        db.session.commit()

        # Emit WebSocket event
        socketio.emit('comment_updated', comment.to_dict(), room=f'flask_{comment.flask_id}')

        return jsonify(comment.to_dict()), 200

    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500


@app.route('/api/comments/<int:comment_id>', methods=['DELETE'])
@login_required
def delete_comment(comment_id):
    """Delete a comment"""
    try:
        comment = Comment.query.get(comment_id)
        if not comment:
            return jsonify({'error': 'Comment not found'}), 404

        # Check ownership
        if comment.author_id != current_user.id:
            return jsonify({'error': 'Access denied'}), 403

        flask_id = comment.flask_id
        db.session.delete(comment)
        db.session.commit()

        # Emit WebSocket event
        socketio.emit('comment_deleted', {'id': comment_id}, room=f'flask_{flask_id}')

        return jsonify({'message': 'Comment deleted'}), 200

    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500


@app.route('/api/comments/<int:comment_id>/replies', methods=['GET'])
def get_comment_replies(comment_id):
    """Get all replies for a specific comment"""
    try:
        comment = Comment.query.get(comment_id)
        if not comment:
            return jsonify({'error': 'Comment not found'}), 404

        # Get all replies
        replies = Comment.query.filter_by(parent_id=comment_id).order_by(Comment.created_at).all()
        return jsonify([reply.to_dict(include_replies=False) for reply in replies]), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/comments/<int:comment_id>/resolve', methods=['POST'])
@login_required
def resolve_comment(comment_id):
    """Mark a comment as resolved or unresolved"""
    try:
        comment = Comment.query.get(comment_id)
        if not comment:
            return jsonify({'error': 'Comment not found'}), 404

        # Get the flask to check ownership
        flask = FlaskModel.query.get(comment.flask_id)
        if not flask:
            return jsonify({'error': 'Flask not found'}), 404

        # Only flask owner or comment author can resolve comments
        if flask.owner_id != current_user.id and comment.author_id != current_user.id:
            return jsonify({'error': 'Only flask owner or comment author can resolve comments'}), 403

        data = request.json
        is_resolved = data.get('is_resolved', True)

        comment.is_resolved = is_resolved
        if is_resolved:
            comment.resolved_at = datetime.utcnow()
            comment.resolved_by_id = current_user.id
        else:
            comment.resolved_at = None
            comment.resolved_by_id = None

        db.session.commit()

        # Emit WebSocket event
        socketio.emit('comment_updated', comment.to_dict(), room=f'flask_{comment.flask_id}')

        return jsonify(comment.to_dict()), 200

    except Exception as e:
        db.session.rollback()
        logger.error(f"Error resolving comment: {str(e)}")
        return jsonify({'error': 'Failed to resolve comment'}), 500


# ============================================
# REACTIONS ROUTES
# ============================================

@app.route('/api/comments/<int:comment_id>/reactions', methods=['POST'])
@login_required
def add_reaction(comment_id):
    """Add or toggle a reaction to a comment"""
    try:
        comment = Comment.query.get(comment_id)
        if not comment:
            return jsonify({'error': 'Comment not found'}), 404

        data = request.json
        emoji = data.get('emoji')

        if not emoji:
            return jsonify({'error': 'Emoji is required'}), 400

        # Check if reaction already exists
        existing_reaction = Reaction.query.filter_by(
            comment_id=comment_id,
            user_id=current_user.id,
            emoji=emoji
        ).first()

        if existing_reaction:
            # Remove reaction (toggle off)
            db.session.delete(existing_reaction)
            db.session.commit()

            # Emit WebSocket event
            socketio.emit('reaction_removed', {
                'comment_id': comment_id,
                'emoji': emoji,
                'user_id': current_user.id
            }, room=f'flask_{comment.flask_id}')

            return jsonify({'message': 'Reaction removed', 'comment': comment.to_dict()}), 200
        else:
            # Add new reaction
            reaction = Reaction(
                comment_id=comment_id,
                user_id=current_user.id,
                emoji=emoji
            )
            db.session.add(reaction)
            db.session.commit()

            # Emit WebSocket event
            socketio.emit('reaction_added', {
                'comment_id': comment_id,
                'reaction': reaction.to_dict()
            }, room=f'flask_{comment.flask_id}')

            return jsonify({'message': 'Reaction added', 'comment': comment.to_dict()}), 201

    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500


@app.route('/api/comments/<int:comment_id>/reactions', methods=['GET'])
def get_reactions(comment_id):
    """Get all reactions for a comment"""
    try:
        comment = Comment.query.get(comment_id)
        if not comment:
            return jsonify({'error': 'Comment not found'}), 404

        reactions = Reaction.query.filter_by(comment_id=comment_id).all()
        return jsonify([r.to_dict() for r in reactions]), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500


# ============================================
# TAGS ROUTES
# ============================================

@app.route('/api/flasks/<int:flask_id>/tags', methods=['GET'])
def get_tags(flask_id):
    """Get all tags for a Flask"""
    try:
        tags = Tag.query.filter_by(flask_id=flask_id).all()
        return jsonify([tag.to_dict() for tag in tags]), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/flasks/<int:flask_id>/tags', methods=['POST'])
@login_required
def create_tag(flask_id):
    """Create a new tag"""
    try:
        flask = FlaskModel.query.get(flask_id)
        if not flask:
            return jsonify({'error': 'Flask not found'}), 404

        data = request.json
        if not data.get('name'):
            return jsonify({'error': 'Tag name is required'}), 400

        tag = Tag(
            flask_id=flask_id,
            name=data['name'],
            color=data.get('color', '#3B82F6'),
            description=data.get('description')
        )

        db.session.add(tag)
        db.session.commit()

        # Emit WebSocket event
        socketio.emit('tag_created', tag.to_dict(), room=f'flask_{flask_id}')

        return jsonify(tag.to_dict()), 201

    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500


@app.route('/api/tags/<int:tag_id>', methods=['PUT'])
@login_required
def update_tag(tag_id):
    """Update a tag"""
    try:
        tag = Tag.query.get(tag_id)
        if not tag:
            return jsonify({'error': 'Tag not found'}), 404

        data = request.json
        if 'name' in data:
            tag.name = data['name']
        if 'color' in data:
            tag.color = data['color']
        if 'description' in data:
            tag.description = data['description']

        db.session.commit()

        # Emit WebSocket event
        socketio.emit('tag_updated', tag.to_dict(), room=f'flask_{tag.flask_id}')

        return jsonify(tag.to_dict()), 200

    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500


@app.route('/api/tags/<int:tag_id>', methods=['DELETE'])
@login_required
def delete_tag(tag_id):
    """Delete a tag"""
    try:
        tag = Tag.query.get(tag_id)
        if not tag:
            return jsonify({'error': 'Tag not found'}), 404

        flask_id = tag.flask_id
        db.session.delete(tag)
        db.session.commit()

        # Emit WebSocket event
        socketio.emit('tag_deleted', {'tag_id': tag_id}, room=f'flask_{flask_id}')

        return jsonify({'message': 'Tag deleted successfully'}), 200

    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500


@app.route('/api/comments/<int:comment_id>/tags', methods=['POST'])
@login_required
def assign_tag_to_comment(comment_id):
    """Assign a tag to a comment"""
    try:
        comment = Comment.query.get(comment_id)
        if not comment:
            return jsonify({'error': 'Comment not found'}), 404

        data = request.json
        tag_id = data.get('tag_id')
        if not tag_id:
            return jsonify({'error': 'Tag ID is required'}), 400

        tag = Tag.query.get(tag_id)
        if not tag:
            return jsonify({'error': 'Tag not found'}), 404

        # Check if tag belongs to the same flask as the comment
        if tag.flask_id != comment.flask_id:
            return jsonify({'error': 'Tag does not belong to this Flask'}), 400

        # Check if tag is already assigned
        if tag not in comment.tags.all():
            comment.tags.append(tag)
            db.session.commit()

            # Emit WebSocket event
            socketio.emit('comment_tag_assigned', {
                'comment_id': comment_id,
                'tag': tag.to_dict()
            }, room=f'flask_{comment.flask_id}')

        return jsonify(comment.to_dict()), 200

    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500


@app.route('/api/comments/<int:comment_id>/tags/<int:tag_id>', methods=['DELETE'])
@login_required
def remove_tag_from_comment(comment_id, tag_id):
    """Remove a tag from a comment"""
    try:
        comment = Comment.query.get(comment_id)
        if not comment:
            return jsonify({'error': 'Comment not found'}), 404

        tag = Tag.query.get(tag_id)
        if not tag:
            return jsonify({'error': 'Tag not found'}), 404

        # Remove tag if assigned
        if tag in comment.tags.all():
            comment.tags.remove(tag)
            db.session.commit()

            # Emit WebSocket event
            socketio.emit('comment_tag_removed', {
                'comment_id': comment_id,
                'tag_id': tag_id
            }, room=f'flask_{comment.flask_id}')

        return jsonify(comment.to_dict()), 200

    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500


# ============================================
# CANVAS ELEMENTS ROUTES
# ============================================

@app.route('/api/flasks/<int:flask_id>/canvas', methods=['GET'])
def get_canvas_elements(flask_id):
    """Get all canvas elements for a Flask, optionally filtered by timestamp"""
    try:
        flask = FlaskModel.query.get(flask_id)
        if not flask:
            return jsonify({'error': 'Flask not found'}), 404

        # Optional timestamp filter
        timestamp = request.args.get('timestamp', type=float)

        query = CanvasElement.query.filter_by(flask_id=flask_id)

        if timestamp is not None:
            # Get elements at specific timestamp (with small tolerance)
            tolerance = 0.5  # 0.5 seconds
            query = query.filter(
                CanvasElement.timestamp >= timestamp - tolerance,
                CanvasElement.timestamp <= timestamp + tolerance
            )

        elements = query.order_by(CanvasElement.timestamp, CanvasElement.z_index).all()
        return jsonify([element.to_dict() for element in elements]), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/flasks/<int:flask_id>/canvas', methods=['POST'])
@login_required
def create_canvas_element(flask_id):
    """Create a new canvas element"""
    try:
        flask = FlaskModel.query.get(flask_id)
        if not flask:
            return jsonify({'error': 'Flask not found'}), 404

        data = request.json

        # Validate required fields
        if 'element_type' not in data:
            return jsonify({'error': 'Element type is required'}), 400
        if 'timestamp' not in data:
            return jsonify({'error': 'Timestamp is required'}), 400
        if 'content' not in data:
            return jsonify({'error': 'Content is required'}), 400

        element = CanvasElement(
            flask_id=flask_id,
            author_id=current_user.id,
            element_type=data['element_type'],
            timestamp=data['timestamp'],
            position_x=data.get('position_x', 0),
            position_y=data.get('position_y', 0),
            width=data.get('width'),
            height=data.get('height'),
            z_index=data.get('z_index', 0),
            content=data['content']
        )

        db.session.add(element)
        db.session.commit()

        # Log activity
        activity = Activity(
            flask_id=flask_id,
            user_id=current_user.id,
            activity_type='canvas_element_created',
            description=f'{current_user.display_name or current_user.username} added a {data["element_type"]} annotation',
            extra_data={'element_id': element.id, 'timestamp': element.timestamp}
        )
        db.session.add(activity)
        db.session.commit()

        # Emit WebSocket event
        socketio.emit('canvas_element_created', element.to_dict(), room=f'flask_{flask_id}')

        return jsonify(element.to_dict()), 201

    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500


@app.route('/api/flasks/<int:flask_id>/canvas/batch', methods=['POST'])
@login_required
def save_canvas_batch(flask_id):
    """Save entire canvas state at a specific timestamp (batch operation)"""
    try:
        flask = FlaskModel.query.get(flask_id)
        if not flask:
            return jsonify({'error': 'Flask not found'}), 404

        data = request.json
        timestamp = data.get('timestamp')
        canvas_data = data.get('canvas_data')

        if timestamp is None or not canvas_data:
            return jsonify({'error': 'Timestamp and canvas_data are required'}), 400

        # Delete existing canvas elements at this timestamp
        tolerance = 0.5
        CanvasElement.query.filter(
            CanvasElement.flask_id == flask_id,
            CanvasElement.timestamp >= timestamp - tolerance,
            CanvasElement.timestamp <= timestamp + tolerance
        ).delete()

        # Create new canvas element to store the entire canvas state
        element = CanvasElement(
            flask_id=flask_id,
            author_id=current_user.id,
            element_type='canvas_state',
            timestamp=timestamp,
            content=canvas_data  # Store the entire Fabric.js JSON
        )

        db.session.add(element)
        db.session.commit()

        # Emit WebSocket event
        socketio.emit('canvas_updated', {
            'timestamp': timestamp,
            'canvas_data': canvas_data
        }, room=f'flask_{flask_id}')

        return jsonify(element.to_dict()), 201

    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500


@app.route('/api/canvas/<int:element_id>', methods=['PUT'])
@login_required
def update_canvas_element(element_id):
    """Update a canvas element"""
    try:
        element = CanvasElement.query.get(element_id)
        if not element:
            return jsonify({'error': 'Canvas element not found'}), 404

        # Check ownership
        if element.author_id != current_user.id:
            return jsonify({'error': 'Access denied'}), 403

        data = request.json

        if 'position_x' in data:
            element.position_x = data['position_x']
        if 'position_y' in data:
            element.position_y = data['position_y']
        if 'width' in data:
            element.width = data['width']
        if 'height' in data:
            element.height = data['height']
        if 'z_index' in data:
            element.z_index = data['z_index']
        if 'content' in data:
            element.content = data['content']

        db.session.commit()

        # Emit WebSocket event
        socketio.emit('canvas_element_updated', element.to_dict(), room=f'flask_{element.flask_id}')

        return jsonify(element.to_dict()), 200

    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500


@app.route('/api/canvas/<int:element_id>', methods=['DELETE'])
@login_required
def delete_canvas_element(element_id):
    """Delete a canvas element"""
    try:
        element = CanvasElement.query.get(element_id)
        if not element:
            return jsonify({'error': 'Canvas element not found'}), 404

        # Check ownership
        if element.author_id != current_user.id:
            return jsonify({'error': 'Access denied'}), 403

        flask_id = element.flask_id
        db.session.delete(element)
        db.session.commit()

        # Emit WebSocket event
        socketio.emit('canvas_element_deleted', {'id': element_id}, room=f'flask_{flask_id}')

        return jsonify({'message': 'Canvas element deleted'}), 200

    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500


@app.route('/api/flasks/<int:flask_id>/canvas/timestamps', methods=['GET'])
def get_canvas_timestamps(flask_id):
    """Get all timestamps that have canvas annotations (for timeline markers)"""
    try:
        flask = FlaskModel.query.get(flask_id)
        if not flask:
            return jsonify({'error': 'Flask not found'}), 404

        # Get distinct timestamps where canvas elements exist
        timestamps = db.session.query(CanvasElement.timestamp).filter_by(
            flask_id=flask_id
        ).distinct().order_by(CanvasElement.timestamp).all()

        timestamp_list = [t[0] for t in timestamps]
        return jsonify(timestamp_list), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500


# ============================================
# WEBSOCKET EVENTS
# ============================================

@socketio.on('connect')
def handle_connect():
    """Handle WebSocket connection"""
    if current_user.is_authenticated:
        emit('connected', {
            'message': 'Connected to Flask',
            'user': current_user.to_dict()
        })
    else:
        emit('connected', {'message': 'Connected as guest'})


@socketio.on('join_flask')
def handle_join_flask(data):
    """User joins a Flask room"""
    flask_id = data.get('flask_id')
    if not flask_id:
        return

    room = f'flask_{flask_id}'
    join_room(room)

    if current_user.is_authenticated:
        # Get all users currently in the room (excluding the one joining)
        # Note: In production, you'd want to maintain a server-side registry
        # For now, we'll let clients track this

        # Broadcast to others that user joined
        emit('user_joined', {
            'user': current_user.to_dict(),
            'flask_id': flask_id
        }, room=room, skip_sid=request.sid)

        # Send back to the joining user to confirm they joined
        emit('joined_flask', {
            'flask_id': flask_id,
            'user': current_user.to_dict()
        })


@socketio.on('leave_flask')
def handle_leave_flask(data):
    """User leaves a Flask room"""
    flask_id = data.get('flask_id')
    if not flask_id:
        return

    room = f'flask_{flask_id}'
    leave_room(room)

    if current_user.is_authenticated:
        # Broadcast to others that user left
        emit('user_left', {
            'user': current_user.to_dict(),
            'flask_id': flask_id
        }, room=room, skip_sid=request.sid)


@socketio.on('video_seek')
def handle_video_seek(data):
    """Broadcast video seek position for watch-together"""
    flask_id = data.get('flask_id')
    timestamp = data.get('timestamp')

    if flask_id and timestamp is not None:
        room = f'flask_{flask_id}'
        emit('video_seeked', {
            'user': current_user.to_dict() if current_user.is_authenticated else None,
            'timestamp': timestamp
        }, room=room, skip_sid=request.sid)


@socketio.on('cursor_move')
def handle_cursor_move(data):
    """Broadcast cursor position"""
    flask_id = data.get('flask_id')
    position = data.get('position')

    if flask_id and position:
        room = f'flask_{flask_id}'
        emit('cursor_moved', {
            'user_id': current_user.id if current_user.is_authenticated else None,
            'position': position
        }, room=room, skip_sid=request.sid)


@socketio.on('canvas_drawing')
def handle_canvas_drawing(data):
    """Broadcast real-time canvas drawing events"""
    flask_id = data.get('flask_id')
    drawing_data = data.get('drawing_data')

    if flask_id and drawing_data:
        room = f'flask_{flask_id}'
        emit('canvas_draw_update', {
            'user_id': current_user.id if current_user.is_authenticated else None,
            'user': current_user.to_dict() if current_user.is_authenticated else None,
            'drawing_data': drawing_data
        }, room=room, skip_sid=request.sid)


@socketio.on('canvas_open')
def handle_canvas_open(data):
    """Notify others that user opened canvas at a timestamp"""
    flask_id = data.get('flask_id')
    timestamp = data.get('timestamp')

    if flask_id and timestamp is not None:
        room = f'flask_{flask_id}'
        emit('canvas_opened', {
            'user': current_user.to_dict() if current_user.is_authenticated else None,
            'timestamp': timestamp
        }, room=room, skip_sid=request.sid)


@socketio.on('canvas_close')
def handle_canvas_close(data):
    """Notify others that user closed canvas"""
    flask_id = data.get('flask_id')

    if flask_id:
        room = f'flask_{flask_id}'
        emit('canvas_closed', {
            'user': current_user.to_dict() if current_user.is_authenticated else None
        }, room=room, skip_sid=request.sid)


@socketio.on('typing_start')
def handle_typing_start(data):
    """User started typing a comment"""
    flask_id = data.get('flask_id')
    comment_id = data.get('comment_id')  # If replying to specific comment

    if flask_id and current_user.is_authenticated:
        room = f'flask_{flask_id}'
        emit('user_typing', {
            'user': current_user.to_dict(),
            'comment_id': comment_id
        }, room=room, skip_sid=request.sid)


@socketio.on('typing_stop')
def handle_typing_stop(data):
    """User stopped typing"""
    flask_id = data.get('flask_id')

    if flask_id and current_user.is_authenticated:
        room = f'flask_{flask_id}'
        emit('user_stopped_typing', {
            'user_id': current_user.id
        }, room=room, skip_sid=request.sid)


@socketio.on('sync_mode_toggle')
def handle_sync_mode_toggle(data):
    """Toggle watch-together sync mode"""
    flask_id = data.get('flask_id')
    enabled = data.get('enabled', False)

    if flask_id and current_user.is_authenticated:
        room = f'flask_{flask_id}'
        emit('sync_mode_changed', {
            'enabled': enabled,
            'host': current_user.to_dict() if enabled else None
        }, room=room)


@socketio.on('play_video')
def handle_play_video(data):
    """Host plays video in sync mode"""
    flask_id = data.get('flask_id')
    timestamp = data.get('timestamp')

    if flask_id and current_user.is_authenticated:
        room = f'flask_{flask_id}'
        emit('video_play', {
            'timestamp': timestamp,
            'host_id': current_user.id
        }, room=room, skip_sid=request.sid)


@socketio.on('pause_video')
def handle_pause_video(data):
    """Host pauses video in sync mode"""
    flask_id = data.get('flask_id')
    timestamp = data.get('timestamp')

    if flask_id and current_user.is_authenticated:
        room = f'flask_{flask_id}'
        emit('video_pause', {
            'timestamp': timestamp,
            'host_id': current_user.id
        }, room=room, skip_sid=request.sid)


@socketio.on('disconnect')
def handle_disconnect():
    """Handle WebSocket disconnection"""
    pass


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


@app.errorhandler(401)
def unauthorized(error):
    return jsonify({'error': 'Unauthorized'}), 401


# ============================================
# DATABASE INITIALIZATION
# ============================================

def init_db():
    """Initialize database"""
    with app.app_context():
        db.create_all()
        print("✅ Database initialized!")

        # Create demo user if none exists
        if User.query.count() == 0:
            demo_user = User(
                username='demo',
                email='demo@flask.app',
                display_name='Demo User'
            )
            demo_user.set_password('demo123')
            db.session.add(demo_user)
            db.session.commit()
            print("✅ Demo user created (username: demo, password: demo123)")


# ============================================
# RUN APPLICATION
# ============================================

if __name__ == '__main__':
    init_db()
    print("🚀 Flask backend starting on http://localhost:5001")
    print("📡 WebSocket enabled for real-time collaboration")

    # Get debug mode from config
    debug_mode = app.config.get('DEBUG', False)

    # Never use allow_unsafe_werkzeug in production
    if debug_mode:
        socketio.run(app, debug=True, port=5001, allow_unsafe_werkzeug=True)
    else:
        socketio.run(app, debug=False, port=5001)
