# Lumen

A collaborative video editing application built with Flask (Python) backend and Vue 3 frontend, featuring a premium "Liquid Glass" design system.

## Project Structure

```
flask-reengineering/
│
├── backend/                        # Python Flask Backend
│   ├── venv/                       # Virtual environment (auto-created)
│   ├── uploads/                    # Uploaded video files folder
│   ├── app.py                      # Main Flask application
│   ├── requirements.txt            # Python dependencies
│   └── instance/
│       └── database.db             # SQLite database (auto-created)
│
├── frontend/                       # Vue 3 Frontend
│   ├── node_modules/              # NPM packages (auto-created)
│   ├── dist/                      # Build output (auto-created)
│   ├── public/                    # Static assets
│   │   └── vite.svg
│   │
│   ├── src/                       # Source code
│   │   ├── components/            # Vue components
│   │   │   └── HelloWorld.vue
│   │   │
│   │   ├── views/                 # Page views
│   │   │   ├── DashboardView.vue      # Project list
│   │   │   ├── FlaskEditorView.vue    # Main editor
│   │   │   └── ShareView.vue          # Public sharing
│   │   │
│   │   ├── router/                # Vue Router
│   │   │   └── index.js               # Route configuration
│   │   │
│   │   ├── App.vue                # Root component
│   │   ├── main.js                # App entry point
│   │   └── style.css              # Global styles
│   │
│   ├── index.html                 # HTML entry point
│   ├── tailwind.config.js          # Tailwind configuration
│   ├── postcss.config.js           # PostCSS configuration
│   ├── vite.config.js              # Vite configuration
│   ├── package.json                # NPM dependencies
│   └── package-lock.json           # NPM lock file
│
└── README.md                       # Project documentation
```

## Setup Instructions

### Backend Setup

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Create and activate virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Run the Flask application:
   ```bash
   python app.py
   ```

The backend will run on `http://localhost:5000`

### Frontend Setup

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Run the development server:
   ```bash
   npm run dev
   ```

The frontend will run on `http://localhost:5173`

## Features

- **Dashboard View**: View and manage video editing projects
- **Flask Editor View**: Main video editing interface
- **Share View**: Public sharing of video projects
- Video upload and storage
- SQLite database for data persistence

## Technologies Used

### Backend
- Flask (Python web framework)
- SQLite (Database)
- Flask-CORS (Cross-origin resource sharing)

### Frontend
- Vue 3 (JavaScript framework)
- Vite (Build tool)
- Vue Router (Routing)
- Tailwind CSS (Styling)

## Documentation

**Complete documentation is now organized in the [`docs/`](./docs/) folder:**

- **[Complete Project Documentation](./docs/PROJECT_DOCUMENTATION.md)** - Comprehensive guide with all features, architecture, and setup
- **[Documentation Index](./docs/README.md)** - Navigate all documentation by category

### Documentation Categories

- **[Guides](./docs/guides/)** - Setup, quick start, and testing guides
- **[Architecture](./docs/architecture/)** - Technical architecture and integration guides
- **[Design](./docs/design/)** - Design system and UI specifications
- **[Progress](./docs/progress/)** - Development milestones and feature summaries
- **[Fixes](./docs/fixes/)** - Bug fixes and improvements
- **[Archive](./docs/archive/)** - Historical documentation and analysis

## Development

- Backend API endpoint: `http://localhost:5001` (updated from 5000)
- Frontend dev server: `http://localhost:5173`
- Database: SQLite (`backend/instance/database.db`)
- Uploaded files: `backend/uploads/`

## Design System

This application features a premium **Liquid Glass** design system inspired by iOS Vision Pro, Linear, and Arc Browser:

- **Frosted Glass Effects**: All cards and overlays use `backdrop-filter: blur(20px)` for depth
- **Atmospheric Background**: Deep space background with subtle dot pattern (40px grid)
- **Premium Animations**: Smooth 0.3s transitions with custom easing curves
- **Deep Shadows**: Dramatic elevation with `0 8px 32px rgba(0, 0, 0, 0.4)` shadows
- **Interactive Feedback**: Hover lift effects and gradient focus states

See `/context/design-principles.md` and `/context/style-guide.md` for complete design specifications.
