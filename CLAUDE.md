# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

A collaborative video editing application built with Flask (Python) backend and Vue 3 frontend. The application enables users to upload videos, annotate them with timestamped comments, draw on canvas overlays, and collaborate in real-time via WebSocket connections.

## Architecture

### Backend (Flask)

**Main Application:** `backend/app_new.py` (1543 lines) is the active application file, not `app.py`. The application uses:
- Flask with Flask-Login for session-based authentication
- Flask-SocketIO with threading async mode for real-time collaboration
- SQLAlchemy ORM with SQLite (development) / PostgreSQL (production)
- Flask-WTF CSRF protection (disabled in development)
- MoviePy for video metadata extraction and thumbnail generation

**Database Models:** (`backend/models.py`)
- `User` - Authentication with password hashing, relationships to flasks and comments
- `Flask` - Main project entity containing video URL, metadata, share tokens, permissions
- `Comment` - Timestamped comments with threading support (parent_id for replies)
- `Tag` - Categorization system for organizing comments
- `Asset` - File attachments (images, recordings) linked to comments
- `CanvasElement` - Drawing elements (shapes, lines, text) with timestamp and layer data
- `Activity` - Activity feed tracking user actions
- `Reaction` - Emoji reactions on comments

**Configuration:** (`backend/config.py`)
- Environment-based config: development, production, testing
- Development uses SQLite, production enforces PostgreSQL via DATABASE_URL
- File uploads limited to 2GB, supports: mp4, mov, avi, webm, mkv
- CORS origins configurable via environment variable

**Authentication:** (`backend/auth.py`)
- Blueprint at `/api/auth` with register, login, logout, profile endpoints
- Username validation: 3-30 chars, alphanumeric + underscores
- Password minimum 8 characters
- Email format validation

### Frontend (Vue 3)

**Core Structure:**
- Vite build tool with Rolldown variant (`rolldown-vite@7.2.2`)
- Tailwind CSS for styling
- Pinia for state management
- Vue Router with auth guards

**Views:**
- `AuthView.vue` - Login/registration (guest only)
- `DashboardView.vue` - Project list and management (authenticated)
- `FlaskEditorView.vue` - Main editor with video player, canvas, timeline, comments (66k+ lines)
- `ShareView.vue` - Public sharing interface via share token

**State Management:** (`frontend/src/stores/`)
- `auth.js` - User session, login/logout, auth checks
- `flask.js` - Flask project state, CRUD operations

**Key Dependencies:**
- `fabric` (v6.9.0) - Canvas drawing library
- `video.js` (v8.21.1) - Video player
- `socket.io-client` (v4.8.1) - WebSocket client
- `recordrtc` (v5.6.2) - Audio/video recording
- `axios` - HTTP client

## Development Commands

### Backend

**Setup:**
```bash
cd backend
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

**Run Development Server:**
```bash
cd backend
source venv/bin/activate  # if not already activated
python app_new.py  # NOT app.py
```

Backend runs on `http://localhost:5001` (updated from 5000)

**Database Operations:**
The database is auto-created at `backend/instance/database.db` on first run. Models are defined in `models.py` and tables are created via `db.create_all()` in `app_new.py`.

### Frontend

**Setup:**
```bash
cd frontend
npm install
```

**Run Development Server:**
```bash
cd frontend
npm run dev
```

Frontend dev server runs on `http://localhost:5173`

**Build for Production:**
```bash
cd frontend
npm run build
```

**Preview Production Build:**
```bash
cd frontend
npm run preview
```

### Docker Compose

```bash
# Run both backend and frontend
docker-compose up

# Rebuild containers
docker-compose up --build

# Run in background
docker-compose up -d
```

## API Architecture

### REST Endpoints

All API routes are prefixed with `/api` and require authentication via Flask-Login session cookies (except auth routes and public sharing).

**Flasks (Projects):**
- `GET /api/flasks` - List user's flasks
- `POST /api/flasks` - Create flask with video URL
- `POST /api/flasks/upload` - Upload video file (multipart/form-data, CSRF exempt)
- `GET /api/flasks/<id>` - Get flask details
- `PUT /api/flasks/<id>` - Update flask metadata
- `DELETE /api/flasks/<id>` - Delete flask

**Comments:**
- `GET /api/flasks/<id>/comments` - List comments with optional timestamp filtering
- `POST /api/flasks/<id>/comments` - Create timestamped comment
- `POST /api/flasks/<id>/comments/recording` - Upload audio recording (CSRF exempt)
- `PUT /api/comments/<id>` - Update comment text
- `DELETE /api/comments/<id>` - Delete comment
- `GET /api/comments/<id>/replies` - Get threaded replies
- `POST /api/comments/<id>/resolve` - Toggle resolved status
- `POST /api/comments/<id>/reactions` - Add emoji reaction
- `GET /api/comments/<id>/reactions` - Get reactions

**Tags:**
- `GET /api/flasks/<id>/tags` - List tags
- `POST /api/flasks/<id>/tags` - Create tag
- `PUT /api/tags/<id>` - Update tag
- `DELETE /api/tags/<id>` - Delete tag
- `POST /api/comments/<id>/tags` - Assign tag to comment
- `DELETE /api/comments/<id>/tags/<tag_id>` - Remove tag from comment

**Canvas:**
- `GET /api/flasks/<id>/canvas` - Get canvas elements with optional timestamp filtering
- `POST /api/flasks/<id>/canvas` - Create single canvas element
- `POST /api/flasks/<id>/canvas/batch` - Bulk save canvas elements (performance optimization)
- `PUT /api/canvas/<id>` - Update canvas element
- `DELETE /api/canvas/<id>` - Delete canvas element
- `GET /api/flasks/<id>/canvas/timestamps` - Get unique timestamps with canvas elements

**File Serving:**
- `/uploads/videos/<filename>` - Serve uploaded videos (path traversal protection)
- `/uploads/recordings/<filename>` - Serve audio recordings
- `/uploads/thumbnails/<filename>` - Serve video thumbnails

### WebSocket Events (SocketIO)

**Connection:**
- `connect` - Client connects
- `disconnect` - Client disconnects

**Room Management:**
- `join_flask` - Join flask room for collaboration
- `leave_flask` - Leave flask room

**Real-time Collaboration:**
- `video_seek` - Broadcast video position to room
- `play_video` - Broadcast play event
- `pause_video` - Broadcast pause event
- `sync_mode_toggle` - Toggle synchronized viewing mode
- `cursor_move` - Broadcast cursor position
- `typing_start` - User starts typing comment
- `typing_stop` - User stops typing comment

**Canvas Collaboration:**
- `canvas_drawing` - Broadcast drawing actions in real-time
- `canvas_open` - User opens canvas overlay
- `canvas_close` - User closes canvas overlay

## Key Implementation Details

### Security Considerations

1. **Filename Validation:** `validate_filename()` prevents path traversal attacks using `secure_filename()` and additional checks for dots, slashes, and hidden files.

2. **CSRF Protection:** Enabled via Flask-WTF but disabled in development. File upload routes (`/api/flasks/upload`, `/api/flasks/<id>/comments/recording`) are exempt from CSRF as they use FormData.

3. **Authentication:** Session-based with Flask-Login. Routes decorated with `@login_required` enforce authentication. Frontend router has guards checking `authStore.isAuthenticated`.

4. **Password Security:** Uses Werkzeug's `generate_password_hash()` and `check_password_hash()` with salting.

### Video Processing

- Metadata extraction via MoviePy's `VideoFileClip`: duration, dimensions (width/height), FPS
- Thumbnail generation at 1 second or 10% of duration, whichever is shorter
- Thumbnails resized to 320x180, saved as JPEG with 85% quality
- Both operations gracefully handle missing MoviePy dependency

### Canvas System

- Canvas elements stored with `timestamp`, `layer_order`, `element_data` (JSON)
- `element_data` structure varies by type: shape, line, text, image, etc.
- Batch save endpoint optimizes bulk operations (important for drawing performance)
- Fabric.js handles rendering and user interactions on frontend

### Real-time Collaboration

- WebSocket rooms identified by `flask_<id>` naming convention
- Presence tracking via `typing_start/stop` events
- Synchronized video playback when sync mode enabled
- Cursor positions broadcast for collaborative awareness
- Canvas drawing actions streamed in real-time before persistence

### File Upload Flow

1. Frontend sends FormData with file to `/api/flasks/upload` or `/api/flasks/<id>/comments/recording`
2. Backend validates file extension against ALLOWED_EXTENSIONS
3. Filename secured with `secure_filename()` and made unique via timestamp
4. File saved to `uploads/videos/` or `uploads/recordings/`
5. Metadata extracted (videos only) and thumbnail generated
6. Database record created with file path
7. Response includes file URL for immediate playback

## Environment Variables

**Backend** (`.env` in `backend/`):
- `FLASK_ENV` - development/production/testing
- `SECRET_KEY` - Flask secret (required in production)
- `DATABASE_URL` - Database connection string (SQLite default, PostgreSQL in production)
- `JWT_SECRET_KEY` - JWT token signing
- `CORS_ORIGINS` - Comma-separated allowed origins

**Frontend** (`.env` in `frontend/`):
- `VITE_API_URL` - Backend API URL (default: http://localhost:5001)

## Testing

`backend/test_api.py` contains API tests. Run with:
```bash
cd backend
source venv/bin/activate
python test_api.py
```

## Documentation

Extensive documentation located in `docs/` directory:
- `PROJECT_DOCUMENTATION.md` - Comprehensive feature and architecture guide
- `README.md` - Documentation index
- Organized into categories: guides, architecture, design, progress, fixes, archive

## Visual Development & Design Review

### Design System

This project follows a **"Liquid Glass"** design philosophy inspired by iOS Vision Pro, Linear, and Arc Browser. All design decisions must align with:

- **Design Principles**: Comprehensive guidelines in `/context/design-principles.md`
- **Style Guide**: Component patterns and CSS reference in `/context/style-guide.md`

When making any front-end (UI/UX) changes, ALWAYS refer to these files for guidance.

### Quick Visual Validation

IMMEDIATELY after implementing any front-end change:

1. **Identify what changed** - Review the modified components/pages
2. **Navigate to affected pages** - Use `mcp__playwright__browser_navigate` to visit each changed view
3. **Verify design compliance** - Compare against `/context/design-principles.md` and `/context/style-guide.md`
4. **Validate feature implementation** - Ensure the change fulfills the user's specific request
5. **Check acceptance criteria** - Review any provided context files or requirements
6. **Capture evidence** - Take full page screenshot at desktop viewport (1440px) of each changed view
7. **Check for errors** - Run `mcp__playwright__browser_console_messages`

This verification ensures changes meet design standards and user requirements.

### Comprehensive Design Review

Invoke the `@design-review` agent for thorough design validation when:
- Completing significant UI/UX features
- Before finalizing PRs with visual changes
- Needing comprehensive accessibility and responsiveness testing

You can also use the `/design-review` slash command to automatically review all git changes on the current branch.

## Important Notes

- **Use `app_new.py`, NOT `app.py`** - The latter is legacy code
- **Backend port is 5001, not 5000** - Updated to avoid conflicts
- **CSRF is disabled in development** - Enable in production with proper frontend token handling
- **Database auto-creates on first run** - No manual migration needed for development
- **Uploads folder auto-creates** - Ensure write permissions in production
- **WebSocket async mode is 'threading'** - Not eventlet, despite eventlet in requirements.txt
