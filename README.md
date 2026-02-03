# UAF University Website Replica

A complete Django-based replica of the University of Agriculture Fawara Jhang (uaf.edu.pk) website with multi-subdomain support, learning management system, student portal, and more.

## Features

### Core Features
- **Home Page**: Main landing page with announcements and featured content
- **Programs**: Browse and view undergraduate, graduate, and PhD programs
- **Faculty Directory**: List of faculty members with profiles
- **Events & Announcements**: University events and important announcements
- **Admissions**: Admission requirements and procedures
- **Contact Management**: Contact forms and department information

### Subdomain Support
- **Main Domain** (uaf.edu.pk): Main website
- **LMS** (lms.uaf.edu.pk): Learning Management System for online courses
- **Student Portal** (student.uaf.edu.pk): Student dashboard and records
- **Library** (library.uaf.edu.pk): Library management system
- **API** (api.uaf.edu.pk): RESTful API endpoints

### LMS Features
- Course management with modules and lessons
- Video lesson support
- Assignment submission and grading
- Course announcements
- Student progress tracking

### Student Portal Features
- Student dashboard with quick stats
- Enrolled courses view
- Academic transcript
- Payment records
- Course history

### Library System
- Book catalog with search and filtering
- Digital resources (journals, research papers, e-books)
- Book issue and return tracking
- Fine management
- Reading history

### Admin Panel
- Comprehensive Django admin interface
- User and role management
- Content management
- Analytics and reporting

## Project Structure

```
uaf_replica/
├── uaf_project/              # Main project settings
│   ├── settings.py           # Django settings
│   ├── urls.py               # URL configuration with subdomain routing
│   ├── wsgi.py               # WSGI application
│   └── asgi.py               # ASGI application
├── core/                      # Core app (main website)
├── lms/                       # Learning Management System
├── student_portal/            # Student Portal
├── library/                   # Library Management
├── contact/                   # Contact & Support
├── news/                      # News & Updates
├── templates/                 # HTML templates
├── static/                    # Static files (CSS, JS, images)
├── media/                     # User-uploaded media
├── manage.py                  # Django management script
├── requirements.txt           # Python dependencies
├── setup.bat / setup.sh       # Setup scripts
├── run.bat / run.sh           # Run scripts
└── README.md                  # This file
```

## Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Virtual environment support

### Windows Setup

1. Navigate to the project directory:
```bash
cd uaf_replica
```

2. Run the setup script:
```bash
setup.bat
```

This will:
- Create a Python virtual environment
- Install all dependencies
- Run database migrations
- Create a superuser account
- Collect static files

3. Run the development server:
```bash
run.bat
```

### Linux/Mac Setup

1. Navigate to the project directory:
```bash
cd uaf_replica
```

2. Make scripts executable:
```bash
chmod +x setup.sh run.sh
```

3. Run the setup script:
```bash
./setup.sh
```

4. Run the development server:
```bash
./run.sh
```

## Manual Setup (Optional)

If you prefer to set up manually:

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On Linux/Mac:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Make migrations
python manage.py makemigrations

# Run migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Collect static files
python manage.py collectstatic --noinput

# Run development server
python manage.py runserver
```

## Access Points

Once the server is running:

- **Home**: http://localhost:8000/
- **Admin Panel**: http://localhost:8000/admin/
- **Programs**: http://localhost:8000/programs/
- **Faculty**: http://localhost:8000/faculty/
- **News**: http://localhost:8000/news/
- **Library**: http://localhost:8000/library/
- **Admissions**: http://localhost:8000/admissions/
- **Contact**: http://localhost:8000/contact/
- **LMS**: http://localhost:8000/lms/ (login required)
- **Student Portal**: http://localhost:8000/student/ (login required)

## Subdomain Configuration

For local development with subdomains, add these to your hosts file:

```
127.0.0.1 uaf.edu.pk
127.0.0.1 www.uaf.edu.pk
127.0.0.1 lms.uaf.edu.pk
127.0.0.1 student.uaf.edu.pk
127.0.0.1 library.uaf.edu.pk
127.0.0.1 api.uaf.edu.pk
```

### Windows Hosts File
`C:\Windows\System32\drivers\etc\hosts`

### Linux/Mac Hosts File
`/etc/hosts`

## Database Models

### Core App
- `UserProfile`: User roles and profiles
- `Page`: CMS pages
- `Program`: Degree programs
- `Faculty`: Faculty members
- `Announcement`: University announcements
- `Event`: University events
- `AdmissionRequirement`: Program admission requirements
- `ContactSubmission`: Contact form submissions

### LMS App
- `Course`: Courses with instructor and semester info
- `CourseModule`: Course modules/chapters
- `Lesson`: Individual lessons with content
- `Assignment`: Course assignments
- `Submission`: Student assignment submissions
- `Announcement`: Course announcements

### Student Portal
- `StudentRegistration`: Student enrollment info
- `EnrolledCourse`: Student's enrolled courses
- `Transcript`: Academic transcript
- `StudentPayment`: Fee payments and dues

### Library
- `Book`: Book catalog
- `BookIssue`: Book issue and return tracking
- `LibraryResource`: Digital resources

### Contact
- `ContactMessage`: Contact form messages
- `Department`: Department information
- `FAQ`: Frequently asked questions

## Default Admin Credentials

Create a superuser during setup. The default superuser creation can be done with:

```bash
python manage.py createsuperuser
```

## Technologies Used

- **Django 4.2**: Python web framework
- **Django REST Framework**: REST API development
- **SQLite3**: Default database (easily switchable to PostgreSQL)
- **Pillow**: Image processing
- **Crispy Forms**: Bootstrap form rendering
- **CORS Headers**: Cross-origin resource sharing
- **Python Decouple**: Environment variable management

## Environment Variables

Create a `.env` file in the project root:

```
DEBUG=True
SECRET_KEY=your-secret-key-here
EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
DEFAULT_FROM_EMAIL=noreply@uaf.edu.pk
```

## Testing

Run tests with:

```bash
python manage.py test
```

Run tests for a specific app:

```bash
python manage.py test core
python manage.py test lms
python manage.py test student_portal
```

## Production Deployment

For production deployment:

1. Set `DEBUG=False` in settings.py or environment
2. Use a proper database (PostgreSQL recommended)
3. Use Gunicorn as WSGI server
4. Configure proper email backend
5. Set up HTTPS with SSL certificates
6. Use environment variables for sensitive data
7. Configure allowed hosts properly
8. Set up static files serving with Nginx/Apache
9. Use WhiteNoise for static files (optional)

## Future Enhancements

- [ ] Email notifications
- [ ] SMS alerts for students
- [ ] Payment gateway integration
- [ ] Mobile app integration
- [ ] Video streaming with adaptive bitrate
- [ ] Advanced reporting and analytics
- [ ] Exam management system
- [ ] Hostel management
- [ ] Visitor management system
- [ ] Job portal
- [ ] Alumni portal

## Support

For issues or questions, please contact the development team or file an issue in the project repository.

## License

This project is created for educational purposes.

---

**Version**: 1.0.0  
**Last Updated**: February 2026
