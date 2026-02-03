# UAF Website Replica - File Index

## 📂 Directory Structure & File Guide

### 🏠 Root Level Files

```
uaf_replica/
├── START_HERE.txt          ⭐ Read this first!
├── README.md               📖 Complete documentation
├── QUICK_START.md          🚀 Quick setup guide
├── DETAILED_SETUP.md       🔧 Detailed installation
├── PROJECT_SUMMARY.txt     📊 Project overview
├── FEATURE_CHECKLIST.md    ✅ Features list
├── FILE_LISTING.md         📋 This file
├── setup.bat               🪟 Windows setup script
├── setup.sh                🐧 Linux/Mac setup script
├── run.bat                 🪟 Windows run script
├── run.sh                  🐧 Linux/Mac run script
├── manage.py               🐍 Django CLI
├── requirements.txt        📦 Python dependencies
├── .env.example            🔐 Environment template
├── .gitignore              🚫 Git ignore rules
└── db.sqlite3              💾 Database (created after setup)
```

---

### 🎯 Django Project Configuration

```
uaf_project/
├── __init__.py
├── settings.py             # Django configuration
├── urls.py                 # URL routing & subdomains
├── wsgi.py                 # WSGI application
├── asgi.py                 # ASGI application
└── __pycache__/
```

---

### 🌐 Core Application

```
core/
├── __init__.py
├── models.py               # 8 models (Page, Program, Faculty, etc.)
├── views.py                # 10+ view functions
├── urls.py                 # URL patterns
├── admin.py                # Admin interface
├── apps.py                 # App configuration
├── tests.py                # Unit tests
└── migrations/
    ├── __init__.py
    └── 0001_initial.py     # Initial migration
```

**Models in Core:**
- UserProfile
- Page
- Program
- Faculty
- Announcement
- Event
- AdmissionRequirement
- ContactSubmission

---

### 📚 Learning Management System (LMS)

```
lms/
├── __init__.py
├── models.py               # 6 models (Course, Lesson, Assignment, etc.)
├── views.py                # 6 view functions
├── urls.py                 # URL patterns
├── admin.py                # Admin interface
├── apps.py                 # App configuration
├── tests.py                # Unit tests
└── migrations/
    ├── __init__.py
    └── 0001_initial.py
```

**Models in LMS:**
- Course
- CourseModule
- Lesson
- Assignment
- Submission
- Announcement

---

### 👨‍🎓 Student Portal

```
student_portal/
├── __init__.py
├── models.py               # 4 models (StudentRegistration, etc.)
├── views.py                # 6 view functions
├── urls.py                 # URL patterns
├── admin.py                # Admin interface
├── apps.py                 # App configuration
├── tests.py                # Unit tests
└── migrations/
    ├── __init__.py
    └── 0001_initial.py
```

**Models in Student Portal:**
- StudentRegistration
- EnrolledCourse
- Transcript
- StudentPayment

---

### 📚 Library Management

```
library/
├── __init__.py
├── models.py               # 3 models (Book, BookIssue, etc.)
├── views.py                # 6 view functions
├── urls.py                 # URL patterns
├── admin.py                # Admin interface
├── apps.py                 # App configuration
├── tests.py                # Unit tests
└── migrations/
    ├── __init__.py
    └── 0001_initial.py
```

**Models in Library:**
- Book
- BookIssue
- LibraryResource

---

### 📝 News Management

```
news/
├── __init__.py
├── models.py               # 3 models (NewsArticle, etc.)
├── views.py                # 3 view functions
├── urls.py                 # URL patterns
├── admin.py                # Admin interface
├── apps.py                 # App configuration
├── tests.py                # Unit tests
├── serializers.py          # (empty, for future REST API)
└── migrations/
    ├── __init__.py
    └── 0001_initial.py
```

**Models in News:**
- NewsCategory
- NewsArticle
- NewsComment

---

### 📧 Contact Management

```
contact/
├── __init__.py
├── models.py               # 3 models (ContactMessage, etc.)
├── views.py                # 4 view functions
├── urls.py                 # URL patterns
├── admin.py                # Admin interface
├── apps.py                 # App configuration
├── tests.py                # Unit tests
└── migrations/
    ├── __init__.py
    └── 0001_initial.py
```

**Models in Contact:**
- ContactMessage
- Department
- FAQ

---

### 🎨 Frontend Templates

```
templates/
├── base.html               # Main template (navbar, footer)
├── core/
│   ├── index.html          # Home page
│   ├── programs_list.html  # Programs listing
│   ├── program_detail.html # Program details
│   ├── faculty_list.html   # Faculty listing
│   ├── faculty_detail.html # Faculty profile
│   ├── announcements.html  # Announcements
│   ├── events_list.html    # Events
│   ├── event_detail.html   # Event details
│   ├── admissions.html     # Admissions page
│   ├── about.html          # About page
│   └── page_detail.html    # Generic page
├── contact/
│   ├── contact.html        # Contact form
│   ├── departments.html    # Department listing
│   └── faq.html            # FAQ
├── lms/
│   ├── dashboard.html      # LMS dashboard
│   ├── courses_list.html   # Courses
│   ├── course_detail.html  # Course details
│   ├── module_detail.html  # Module view
│   ├── lesson_detail.html  # Lesson content
│   └── assignments_list.html
├── student_portal/
│   ├── dashboard.html      # Student dashboard
│   ├── profile.html        # Student profile
│   ├── courses.html        # Enrolled courses
│   ├── transcript.html     # Academic transcript
│   └── payments.html       # Payment records
├── library/
│   ├── home.html           # Library home
│   ├── books_list.html     # Book catalog
│   ├── book_detail.html    # Book details
│   ├── resources_list.html # Digital resources
│   └── my_issues.html      # My book issues
└── news/
    ├── list.html           # News listing
    ├── detail.html         # Article details
    └── category.html       # Category view
```

---

### 🎨 Static Files

```
static/
├── css/
│   └── style.css           # Custom CSS (empty, ready to use)
├── js/
│   └── main.js             # Custom JavaScript (empty, ready to use)
└── images/
    └── (placeholder for images)
```

---

### 📦 Uploaded Files

```
media/
├── profiles/               # User profile pictures
├── news/                   # News article images
├── announcements/          # Announcement images
├── events/                 # Event images
├── programs/               # Program images
├── faculty/                # Faculty pictures
├── library/                # Book covers, resources
│   ├── covers/
│   ├── lessons/            # LMS lesson files
│   ├── assignments/        # Assignment files
│   ├── submissions/        # Student submissions
│   └── resources/          # Digital resources
└── pages/                  # Page images
```

---

### 📋 Documentation Files

| File | Purpose |
|------|---------|
| `START_HERE.txt` | First-time user guide (BEGIN HERE!) |
| `README.md` | Complete project documentation |
| `QUICK_START.md` | 2-minute quick setup |
| `DETAILED_SETUP.md` | Step-by-step installation guide |
| `PROJECT_SUMMARY.txt` | Project overview and statistics |
| `FEATURE_CHECKLIST.md` | Complete features list |
| `FILE_LISTING.md` | This file (directory structure) |

---

## 🔍 What Each File Does

### Setup & Deployment

- **setup.bat/setup.sh** - One-click setup (installs everything)
- **run.bat/run.sh** - Starts the development server
- **manage.py** - Django command-line tool
- **requirements.txt** - Python package list
- **.env.example** - Environment variables template

### Configuration

- **uaf_project/settings.py** - All Django settings
- **uaf_project/urls.py** - URL routing configuration
- **uaf_project/wsgi.py** - Production server config
- **uaf_project/asgi.py** - Async server config

### Applications

Each app folder contains:
- **models.py** - Database models/tables
- **views.py** - View functions/handlers
- **urls.py** - URL patterns
- **admin.py** - Admin interface
- **apps.py** - App configuration
- **tests.py** - Unit tests
- **migrations/** - Database changes

### Frontend

- **templates/** - HTML files for rendering
- **static/** - CSS, JavaScript, images
- **media/** - User uploaded files

---

## 📊 File Count Summary

| Category | Count |
|----------|-------|
| Python Files (.py) | 50+ |
| HTML Templates | 15+ |
| CSS Files | 1 |
| JavaScript Files | 1 |
| Documentation | 7 |
| Configuration | 4 |
| Setup Scripts | 4 |

---

## 🚀 Where to Start

1. **First time?** → Read `START_HERE.txt`
2. **Quick setup?** → Follow `QUICK_START.md`
3. **Detailed help?** → Use `DETAILED_SETUP.md`
4. **Want full info?** → Read `README.md`
5. **Feature overview?** → Check `FEATURE_CHECKLIST.md`

---

## 📁 Database Files

After setup, these files are created:

```
db.sqlite3              # SQLite database (all data stored here)
```

This is auto-created and contains all:
- Users and authentication
- Programs and courses
- News articles
- Student records
- Library books
- All other data

---

## 🔧 How to Add Files

### To Add Custom CSS:
1. Create: `static/css/custom.css`
2. Edit `base.html`
3. Add: `<link rel="stylesheet" href="/static/css/custom.css">`

### To Add Images:
1. Create folders in `static/images/`
2. Use in templates: `<img src="/static/images/myimage.jpg">`

### To Add New Templates:
1. Create in `templates/app_name/`
2. Extend base.html: `{% extends 'base.html' %}`

### To Add Files Uploaded by Users:
1. Files automatically save to `media/` folder
2. Configure in models with `FileField` or `ImageField`

---

## 🎯 File Organization Logic

```
Root Level
├── Setup & Run Scripts
├── Management (manage.py)
├── Configuration (requirements.txt, .env)
├── Documentation (README.md, etc.)
└── Database (db.sqlite3)

Django Project (uaf_project/)
├── Main configuration files
└── Project-wide settings

Applications (core/, lms/, etc.)
├── Business logic (models.py)
├── Request handlers (views.py)
├── URL patterns (urls.py)
├── Admin interface (admin.py)
├── Database changes (migrations/)
└── Tests (tests.py)

Frontend (templates/ & static/)
├── HTML files (templates/)
├── Styling (static/css/)
├── Scripts (static/js/)
└── Assets (static/images/)

User Content (media/)
├── Uploaded images
├── Uploaded documents
└── File submissions
```

---

## 📞 File Issues?

If you can't find a file:

1. **Check root folder** - Most important files are here
2. **Check app folder** - Each app has its own files
3. **Check templates/** - HTML files are here
4. **Check static/** - CSS and JS files are here
5. **Check migrations/** - Database changes are here

---

## ✅ Complete File Checklist

- [x] All Python files created
- [x] All models defined
- [x] All views implemented
- [x] All URLs configured
- [x] Admin interface setup
- [x] Base templates created
- [x] Static files ready
- [x] Documentation complete
- [x] Setup scripts working
- [x] Database migrations ready

---

**Status**: ✅ All Files Present and Ready  
**Version**: 1.0.0  
**Last Updated**: February 2026

---

See `START_HERE.txt` to begin! 🚀
