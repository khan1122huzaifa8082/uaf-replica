# UAF Website Replica - Setup & Installation Guide

## Overview

This is a complete Django-based replication of the University of Agriculture Fawara Jhang (uaf.edu.pk) website. The project includes:

- Main university website (core website)
- Learning Management System (LMS)
- Student Portal
- Library Management System
- News & Events Management
- Contact & Support System

## System Requirements

- **Python**: 3.8 or higher
- **Operating System**: Windows, Linux, or macOS
- **RAM**: Minimum 2GB (4GB recommended)
- **Disk Space**: 1GB minimum
- **Database**: SQLite (default, no additional setup needed)

## Installation Steps

### Option 1: Automated Setup (Recommended)

#### For Windows:

1. Open Command Prompt and navigate to the project folder:
   ```
   cd path\to\uaf_replica
   ```

2. Double-click `setup.bat` OR run:
   ```
   setup.bat
   ```

3. The script will:
   - Create a Python virtual environment
   - Install all required packages
   - Initialize the database
   - Create an admin account
   - Collect static files

#### For Linux/macOS:

1. Open Terminal and navigate to the project folder:
   ```
   cd path/to/uaf_replica
   ```

2. Make the script executable:
   ```
   chmod +x setup.sh
   ```

3. Run the setup:
   ```
   ./setup.sh
   ```

### Option 2: Manual Setup

#### Step 1: Create Virtual Environment

**Windows:**
```cmd
python -m venv venv
venv\Scripts\activate
```

**Linux/macOS:**
```bash
python3 -m venv venv
source venv/bin/activate
```

#### Step 2: Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

#### Step 3: Database Setup

```bash
python manage.py makemigrations
python manage.py migrate
```

#### Step 4: Create Superuser

```bash
python manage.py createsuperuser
```

Follow the prompts to create an admin account:
```
Username: admin
Email: admin@uaf.edu.pk
Password: (enter a strong password)
```

#### Step 5: Collect Static Files

```bash
python manage.py collectstatic --noinput
```

#### Step 6: Run Development Server

```bash
python manage.py runserver
```

## Running the Application

### Using Scripts:

**Windows:**
```
run.bat
```

**Linux/macOS:**
```bash
./run.sh
```

### Manual Start:

**Windows:**
```cmd
venv\Scripts\activate
python manage.py runserver
```

**Linux/macOS:**
```bash
source venv/bin/activate
python manage.py runserver
```

## Accessing the Application

Once the server is running, visit:

| Component | URL |
|-----------|-----|
| Home Page | http://localhost:8000/ |
| Admin Panel | http://localhost:8000/admin/ |
| Programs | http://localhost:8000/programs/ |
| Faculty | http://localhost:8000/faculty/ |
| News | http://localhost:8000/news/ |
| Events | http://localhost:8000/events/ |
| Library | http://localhost:8000/library/ |
| Contact | http://localhost:8000/contact/ |
| LMS | http://localhost:8000/lms/ |
| Student Portal | http://localhost:8000/student/ |

**Admin Login:**
- URL: http://localhost:8000/admin/
- Username: (as created during setup)
- Password: (as created during setup)

## Project Structure

```
uaf_replica/
├── uaf_project/              # Main Django project
│   ├── settings.py           # Django configuration
│   ├── urls.py               # URL routing
│   └── wsgi.py, asgi.py      # Application servers
├── core/                      # Core website app
├── lms/                       # Learning Management System
├── student_portal/            # Student information portal
├── library/                   # Library management
├── contact/                   # Contact management
├── news/                      # News and articles
├── templates/                 # HTML templates
├── static/                    # CSS, JS, images
├── media/                     # Uploaded files
├── manage.py                  # Django CLI
├── requirements.txt           # Dependencies
├── setup.bat / setup.sh       # Setup scripts
├── run.bat / run.sh           # Run scripts
└── README.md                  # Documentation
```

## Database Models

### Core App
- **Page**: Static pages (about, policies, etc.)
- **Program**: Academic programs with details
- **Faculty**: Faculty member profiles
- **Announcement**: University announcements
- **Event**: Events and activities
- **UserProfile**: User roles and information

### LMS App
- **Course**: Online courses
- **CourseModule**: Course modules/chapters
- **Lesson**: Individual lessons
- **Assignment**: Course assignments
- **Submission**: Student submissions
- **Announcement**: Course announcements

### Student Portal
- **StudentRegistration**: Student enrollment
- **EnrolledCourse**: Enrolled courses
- **Transcript**: Academic records
- **StudentPayment**: Fee payments

### Library
- **Book**: Book catalog
- **BookIssue**: Issuance records
- **LibraryResource**: Digital resources

### Contact
- **ContactMessage**: Contact submissions
- **Department**: Department info
- **FAQ**: Frequently asked questions

## Configuration

### Environment Variables

Create a `.env` file in the project root:

```env
# Django Settings
DEBUG=True
SECRET_KEY=your-secret-key-here

# Database (optional)
DATABASE_URL=sqlite:///db.sqlite3

# Email (for contact forms)
EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password

# Site Info
ALLOWED_HOSTS=localhost,127.0.0.1
```

### Subdomain Configuration

To test subdomains locally, add to your hosts file:

**Windows** (C:\Windows\System32\drivers\etc\hosts):
```
127.0.0.1 uaf.edu.pk
127.0.0.1 www.uaf.edu.pk
127.0.0.1 lms.uaf.edu.pk
127.0.0.1 student.uaf.edu.pk
127.0.0.1 library.uaf.edu.pk
127.0.0.1 api.uaf.edu.pk
```

**Linux/macOS** (/etc/hosts):
```
127.0.0.1 uaf.edu.pk
127.0.0.1 www.uaf.edu.pk
127.0.0.1 lms.uaf.edu.pk
127.0.0.1 student.uaf.edu.pk
127.0.0.1 library.uaf.edu.pk
127.0.0.1 api.uaf.edu.pk
```

## Common Commands

```bash
# Run development server
python manage.py runserver

# Create database tables
python manage.py migrate

# Create admin user
python manage.py createsuperuser

# Run tests
python manage.py test

# Create app migrations
python manage.py makemigrations

# Collect static files
python manage.py collectstatic

# Start shell
python manage.py shell

# Flush database (delete all data)
python manage.py flush
```

## Troubleshooting

### Issue: Python not found
**Solution:** Ensure Python is installed and added to PATH. Try `python3` instead of `python`.

### Issue: Virtual environment not activating
**Solution:** Use full path or check your shell compatibility. Try PowerShell as Administrator on Windows.

### Issue: Port 8000 already in use
**Solution:** Run on a different port:
```bash
python manage.py runserver 8001
```

### Issue: Database locked
**Solution:** 
```bash
rm db.sqlite3
python manage.py migrate
python manage.py createsuperuser
```

### Issue: Static files not loading
**Solution:**
```bash
python manage.py collectstatic --noinput
```

### Issue: Import errors
**Solution:** Ensure virtual environment is activated and dependencies are installed:
```bash
pip install -r requirements.txt
```

## Testing

Run the test suite:

```bash
# All tests
python manage.py test

# Specific app
python manage.py test core

# Verbose output
python manage.py test --verbosity=2
```

## Performance Tips

1. Use caching:
   ```python
   from django.views.decorators.cache import cache_page
   @cache_page(60 * 15)  # Cache for 15 minutes
   ```

2. Enable database query optimization
3. Use CDN for static files in production
4. Implement pagination for large datasets
5. Use database indexes for frequently queried fields

## Deployment (Production)

### For Heroku:
1. Install Heroku CLI
2. Create `Procfile`: `web: gunicorn uaf_project.wsgi`
3. Set environment variables
4. Deploy: `git push heroku main`

### For Traditional Server:
1. Use Gunicorn as WSGI server
2. Use Nginx as reverse proxy
3. Set up SSL/HTTPS
4. Configure PostgreSQL database
5. Set up automated backups
6. Monitor with tools like New Relic

## Security Checklist

Before production:
- [ ] Set `DEBUG = False`
- [ ] Use strong `SECRET_KEY`
- [ ] Configure `ALLOWED_HOSTS`
- [ ] Use HTTPS only
- [ ] Set secure session cookies
- [ ] Enable CSRF protection
- [ ] Keep dependencies updated
- [ ] Set up regular backups
- [ ] Configure logging
- [ ] Use environment variables for secrets

## Support & Documentation

- Django Documentation: https://docs.djangoproject.com/
- Django REST Framework: https://www.django-rest-framework.org/
- Bootstrap Documentation: https://getbootstrap.com/

## License

Created for educational purposes.

## Version History

- **v1.0.0** (Feb 2026) - Initial release
  - Core website
  - LMS system
  - Student portal
  - Library management
  - Contact system
  - News management

---

For issues or questions, refer to the README.md or contact the development team.
