"""
Database models for Flask Video Collaboration App
"""
from datetime import datetime
from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash

db = SQLAlchemy()

# ============================================
# USER & AUTHENTICATION
# ============================================

class User(UserMixin, db.Model):
    """User account for authentication and collaboration"""
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False, index=True)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    display_name = db.Column(db.String(100))
    avatar_url = db.Column(db.String(500))

    # Account info
    is_active = db.Column(db.Boolean, default=True)
    is_pro = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    last_login = db.Column(db.DateTime)

    # Relationships
    flasks = db.relationship('Flask', backref='owner', lazy=True, foreign_keys='Flask.owner_id')
    comments = db.relationship('Comment', backref='author', lazy=True, foreign_keys='Comment.author_id')

    def set_password(self, password):
        """Hash and set password"""
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        """Check if password matches"""
        return check_password_hash(self.password_hash, password)

    def to_dict(self, include_email=False):
        """Convert to dictionary"""
        data = {
            'id': self.id,
            'username': self.username,
            'display_name': self.display_name or self.username,
            'avatar_url': self.avatar_url,
            'is_pro': self.is_pro,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }
        if include_email:
            data['email'] = self.email
        return data


# ============================================
# FLASK PROJECT
# ============================================

class Flask(db.Model):
    """
    Represents a Flask project/file (video + canvas + comments)
    """
    __tablename__ = 'flasks'

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, default='')

    # Owner
    owner_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)

    # Video source
    video_url = db.Column(db.String(500))
    video_source_type = db.Column(db.String(50), default='youtube')  # 'youtube', 'upload', 'url'
    video_duration = db.Column(db.Float)  # Duration in seconds
    thumbnail_url = db.Column(db.String(500))

    # Sharing & Permissions
    share_token = db.Column(db.String(50), unique=True, index=True)
    is_public = db.Column(db.Boolean, default=False)
    allow_comments = db.Column(db.Boolean, default=True)
    password_hash = db.Column(db.String(255))  # Optional password protection

    # Timestamps
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    comments = db.relationship('Comment', backref='flask', lazy=True, cascade='all, delete-orphan')
    tags = db.relationship('Tag', backref='flask', lazy=True, cascade='all, delete-orphan')
    assets = db.relationship('Asset', backref='flask', lazy=True, cascade='all, delete-orphan')
    canvas_elements = db.relationship('CanvasElement', backref='flask', lazy=True, cascade='all, delete-orphan')

    def to_dict(self, include_owner=True):
        """Convert to dictionary"""
        data = {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'video_url': self.video_url,
            'video_source_type': self.video_source_type,
            'video_duration': self.video_duration,
            'thumbnail_url': self.thumbnail_url,
            'share_token': self.share_token,
            'is_public': self.is_public,
            'allow_comments': self.allow_comments,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None,
            'comments_count': len(self.comments),
            'assets_count': len(self.assets)
        }
        if include_owner:
            data['owner'] = self.owner.to_dict()
        return data


# ============================================
# ASSETS (Multiple videos per Flask)
# ============================================

class Asset(db.Model):
    """
    Multiple video assets within a single Flask
    """
    __tablename__ = 'assets'

    id = db.Column(db.Integer, primary_key=True)
    flask_id = db.Column(db.Integer, db.ForeignKey('flasks.id'), nullable=False)

    name = db.Column(db.String(200), nullable=False)
    file_path = db.Column(db.String(500))  # Local or S3 path
    file_url = db.Column(db.String(500))   # Public URL
    file_size = db.Column(db.Integer)      # Bytes
    mime_type = db.Column(db.String(100))
    duration = db.Column(db.Float)         # Seconds
    thumbnail_url = db.Column(db.String(500))

    order = db.Column(db.Integer, default=0)  # Order in list
    uploaded_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            'id': self.id,
            'flask_id': self.flask_id,
            'name': self.name,
            'file_url': self.file_url,
            'file_size': self.file_size,
            'mime_type': self.mime_type,
            'duration': self.duration,
            'thumbnail_url': self.thumbnail_url,
            'order': self.order,
            'uploaded_at': self.uploaded_at.isoformat() if self.uploaded_at else None
        }


# ============================================
# COMMENTS
# ============================================

class Comment(db.Model):
    """
    Comments on Flask videos with multiple types
    """
    __tablename__ = 'comments'

    id = db.Column(db.Integer, primary_key=True)
    flask_id = db.Column(db.Integer, db.ForeignKey('flasks.id'), nullable=False, index=True)
    author_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, index=True)

    # Comment content
    comment_type = db.Column(db.String(50), default='text')  # 'text', 'video', 'audio', 'screen'
    text = db.Column(db.Text)

    # For video/audio comments
    recording_url = db.Column(db.String(500))
    recording_duration = db.Column(db.Float)
    thumbnail_url = db.Column(db.String(500))

    # Timeline position
    timestamp = db.Column(db.Float, nullable=False)  # Seconds in video
    end_timestamp = db.Column(db.Float)  # For range comments

    # Canvas position (for draggable comments)
    canvas_x = db.Column(db.Float)  # X position on canvas
    canvas_y = db.Column(db.Float)  # Y position on canvas

    # Threading
    parent_id = db.Column(db.Integer, db.ForeignKey('comments.id'))
    replies = db.relationship('Comment', backref=db.backref('parent', remote_side=[id]), lazy=True)

    # Tags (many-to-many)
    tags = db.relationship('Tag', secondary='comment_tags', backref='comments', lazy='dynamic')

    # Status
    is_resolved = db.Column(db.Boolean, default=False)
    resolved_at = db.Column(db.DateTime)
    resolved_by_id = db.Column(db.Integer, db.ForeignKey('users.id'))

    # Timestamps
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def to_dict(self, include_replies=True):
        """Convert to dictionary"""
        # Group reactions by emoji with counts
        reactions_summary = {}
        for reaction in self.reactions:
            emoji = reaction.emoji
            if emoji not in reactions_summary:
                reactions_summary[emoji] = {
                    'emoji': emoji,
                    'count': 0,
                    'users': []
                }
            reactions_summary[emoji]['count'] += 1
            reactions_summary[emoji]['users'].append(reaction.user.to_dict())

        data = {
            'id': self.id,
            'flask_id': self.flask_id,
            'author': self.author.to_dict(),
            'comment_type': self.comment_type,
            'text': self.text,
            'recording_url': self.recording_url,
            'recording_duration': self.recording_duration,
            'thumbnail_url': self.thumbnail_url,
            'timestamp': self.timestamp,
            'end_timestamp': self.end_timestamp,
            'canvas_x': self.canvas_x,
            'canvas_y': self.canvas_y,
            'parent_id': self.parent_id,
            'is_resolved': self.is_resolved,
            'resolved_at': self.resolved_at.isoformat() if self.resolved_at else None,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None,
            'tags': [tag.to_dict() for tag in self.tags.all()],
            'reactions': list(reactions_summary.values())
        }
        if include_replies:
            data['replies'] = [reply.to_dict(include_replies=False) for reply in self.replies]
        return data


# ============================================
# REACTIONS
# ============================================

class Reaction(db.Model):
    """
    Emoji reactions on comments
    """
    __tablename__ = 'reactions'

    id = db.Column(db.Integer, primary_key=True)
    comment_id = db.Column(db.Integer, db.ForeignKey('comments.id', ondelete='CASCADE'), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)

    # Reaction type (emoji)
    emoji = db.Column(db.String(10), nullable=False)  # e.g., '👍', '❤️', '😂', '🎉'

    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Unique constraint: one reaction type per user per comment
    __table_args__ = (
        db.UniqueConstraint('comment_id', 'user_id', 'emoji', name='unique_user_comment_reaction'),
    )

    # Relationships
    user = db.relationship('User', backref='reactions', lazy=True)
    comment = db.relationship('Comment', backref='reactions', lazy=True)

    def to_dict(self):
        return {
            'id': self.id,
            'comment_id': self.comment_id,
            'user_id': self.user_id,
            'user': self.user.to_dict(),
            'emoji': self.emoji,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }


# ============================================
# TAGS
# ============================================

# Association table for many-to-many relationship between comments and tags
comment_tags = db.Table('comment_tags',
    db.Column('comment_id', db.Integer, db.ForeignKey('comments.id'), primary_key=True),
    db.Column('tag_id', db.Integer, db.ForeignKey('tags.id'), primary_key=True),
    db.UniqueConstraint('comment_id', 'tag_id', name='unique_comment_tag')
)

class Tag(db.Model):
    """
    Flexible tagging system
    """
    __tablename__ = 'tags'

    id = db.Column(db.Integer, primary_key=True)
    flask_id = db.Column(db.Integer, db.ForeignKey('flasks.id'), nullable=False)

    name = db.Column(db.String(100), nullable=False)
    color = db.Column(db.String(7), default='#3B82F6')  # Hex color
    description = db.Column(db.String(200))

    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            'id': self.id,
            'flask_id': self.flask_id,
            'name': self.name,
            'color': self.color,
            'description': self.description
        }


# ============================================
# CANVAS ELEMENTS
# ============================================

class CanvasElement(db.Model):
    """
    Elements on the timeline canvas (drawings, text, embeds, etc.)
    """
    __tablename__ = 'canvas_elements'

    id = db.Column(db.Integer, primary_key=True)
    flask_id = db.Column(db.Integer, db.ForeignKey('flasks.id'), nullable=False, index=True)
    author_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, index=True)

    # Element type
    element_type = db.Column(db.String(50), nullable=False)  # 'text', 'image', 'embed', 'drawing', 'sticky'

    # Position on canvas
    timestamp = db.Column(db.Float, nullable=False, index=True)  # Timeline position
    position_x = db.Column(db.Float, default=0)
    position_y = db.Column(db.Float, default=0)
    width = db.Column(db.Float)
    height = db.Column(db.Float)
    z_index = db.Column(db.Integer, default=0)

    # Content (stored as JSON)
    content = db.Column(db.JSON)

    # Timestamps
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def to_dict(self):
        return {
            'id': self.id,
            'flask_id': self.flask_id,
            'author_id': self.author_id,
            'element_type': self.element_type,
            'timestamp': self.timestamp,
            'position': {
                'x': self.position_x,
                'y': self.position_y
            },
            'dimensions': {
                'width': self.width,
                'height': self.height
            },
            'z_index': self.z_index,
            'content': self.content,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }


# ============================================
# ACTIVITY LOG (for collaboration tracking)
# ============================================

class Activity(db.Model):
    """
    Activity log for tracking changes and collaboration
    """
    __tablename__ = 'activities'

    id = db.Column(db.Integer, primary_key=True)
    flask_id = db.Column(db.Integer, db.ForeignKey('flasks.id'), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'))

    activity_type = db.Column(db.String(50), nullable=False)  # 'comment_added', 'element_created', etc.
    description = db.Column(db.Text)
    extra_data = db.Column(db.JSON)  # Additional data (renamed from metadata)

    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            'id': self.id,
            'flask_id': self.flask_id,
            'user_id': self.user_id,
            'activity_type': self.activity_type,
            'description': self.description,
            'extra_data': self.extra_data,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }
