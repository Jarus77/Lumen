# Quick Start Guide

## What Was Fixed

✅ **40 bugs fixed** including:
- **5 Critical security vulnerabilities** (CSRF, secret keys, path traversal, auth, cookies)
- **7 High-priority issues** (error disclosure, input validation, authorization)
- **18 Medium-priority issues** (database indexes, frontend URLs, race conditions)
- **10 Low-priority issues** (compatibility, configuration)

See `BUG_FIXES_SUMMARY.md` for complete details.

---

## Quick Setup (Development)

### Backend

```bash
cd backend

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env

# Run the application (uses app_new.py with all fixes)
python app_new.py
```

Backend will start at: http://localhost:5001

### Frontend

```bash
cd frontend

# Install dependencies (if not already done)
npm install

# Create .env file (optional for dev, uses localhost:5001 by default)
cp .env.example .env

# Run development server
npm run dev
```

Frontend will start at: http://localhost:5173

### First Time Setup

1. **Create a user account:**
   - Visit http://localhost:5173
   - Click "Register"
   - Create account (username: 3-30 alphanumeric + underscore, password: min 8 chars)

2. **Test the application:**
   - Create a new Flask project
   - Upload a video or paste YouTube URL
   - Add comments at different timestamps
   - Test real-time collaboration features

---

## Key Changes

### Security Improvements
- **CSRF Protection:** All POST/PUT/DELETE routes now protected
- **Secure Cookies:** HTTPOnly, SameSite flags enabled
- **Path Traversal Prevention:** File serving routes secured
- **Input Validation:** Email, username, timestamp validation added
- **Authorization:** Proper ownership checks on all operations

### Configuration
- **Environment Variables:** Use .env files (not hardcoded)
- **Pinned Dependencies:** All packages version-locked
- **Database Migrations:** Flask-Migrate support added

### Code Quality
- **Error Logging:** Server-side logging instead of exposing stack traces
- **Timestamp Validation:** Prevents negative/invalid timestamps
- **Parent Comment Validation:** Ensures reply integrity
- **Database Indexes:** Improved query performance

---

## Production Deployment

### Required Environment Variables

```bash
# Backend (.env)
FLASK_ENV=production
SECRET_KEY=<generate-with-secrets.token_urlsafe(32)>
JWT_SECRET_KEY=<generate-with-secrets.token_urlsafe(32)>
DATABASE_URL=postgresql://user:password@host:5432/dbname
CORS_ORIGINS=https://yourdomain.com
```

```bash
# Frontend (.env)
VITE_API_URL=https://api.yourdomain.com/api
VITE_WS_URL=https://api.yourdomain.com
```

### Database Setup

```bash
# Initialize migrations (first time only)
python migrations_setup.py

# Create migration
flask db migrate -m "Initial migration"

# Apply migrations
flask db upgrade
```

### Production Checklist
- [ ] Set strong SECRET_KEY and JWT_SECRET_KEY
- [ ] Use PostgreSQL (not SQLite)
- [ ] Enable HTTPS
- [ ] Set CORS_ORIGINS to production domain
- [ ] Run database migrations
- [ ] Set up monitoring/logging
- [ ] Configure backups

---

## Important Notes

1. **Use app_new.py:** This contains all bug fixes. The old app.py is basic/insecure.

2. **Default Demo User:** On first run, a demo user is created:
   - Username: `demo`
   - Password: `demo123`
   - **Delete this in production!**

3. **File Uploads:**
   - Max size: 100MB (configurable in config.py)
   - Allowed formats: mp4, webm, mov, avi, mkv

4. **CSRF Tokens:** Frontend must handle CSRF tokens for POST/PUT/DELETE requests

---

## Testing the Fixes

### Test CSRF Protection
```bash
# Try creating a flask without CSRF token - should fail
curl -X POST http://localhost:5001/api/flasks \
  -H "Content-Type: application/json" \
  -d '{"title": "Test"}'
```

### Test Path Traversal Prevention
```bash
# Try accessing file outside uploads - should fail
curl http://localhost:5001/uploads/videos/../../../etc/passwd
```

### Test Input Validation
- Try registering with short username (< 3 chars) → should fail
- Try weak password (< 8 chars) → should fail
- Try invalid email format → should fail
- Try negative timestamp in comment → should fail

### Test Authorization
- Try resolving someone else's comment (not owner) → should fail
- Try accessing private flask (not authenticated) → should fail

---

## Troubleshooting

### "SECRET_KEY must be set in production"
- Create .env file in backend/ directory
- Add: `SECRET_KEY=your-secret-key-here`

### CORS Errors
- Check CORS_ORIGINS in backend .env
- Verify frontend is using correct API_URL

### Database Errors
- Run migrations: `flask db upgrade`
- Check DATABASE_URL is correct

### WebSocket Not Connecting
- Check VITE_WS_URL matches backend port
- Verify backend is running
- Check CORS configuration

---

## Next Steps

1. Review `BUG_FIXES_SUMMARY.md` for full details
2. Test all features in development
3. Set up production environment variables
4. Deploy with proper HTTPS/SSL
5. Set up monitoring and backups

---

## Support

For issues or questions:
1. Check `BUG_FIXES_SUMMARY.md`
2. Review error logs (backend console)
3. Check browser console (frontend)
4. Verify environment variables are set

---

**All critical and high-priority security issues have been fixed!** 🎉
