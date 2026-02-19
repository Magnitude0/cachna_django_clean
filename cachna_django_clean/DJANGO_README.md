# CACHNA Church Website - Django Implementation

A complete, production-ready Django-based church website for CACHNA with dynamic content management, responsive design, and comprehensive admin functionality.

## Features

### Pages & Content
- **Homepage**: Hero banner, welcome message with pastor photos, testimonial carousel, daily Scripture verse, and call-to-salvation note
- **About Page**: Church history, mission/vision statements, and leadership team profiles with photos
- **Services/Programmes**: Calendar/tabular layout of weekly, monthly, quarterly programs with Scripture-based encouragement
- **Messages/Media**: Sermon archive with YouTube/audio links and shared thumbnails
- **Contact Page**: Inquiry form, church location map, contact information, service days, and social media links
- **Prayer & Inquiry Page**: Dual-form functionality for prayer requests and general inquiries

### Design
- **Color Scheme**: Deep navy blue (#1D2D50), off-white (#F8F8F8), subtle gold (#D4AF37), dark gray (#333333)
- **Typography**: Clean sans-serif fonts (Inter) for body text, serif fonts (Lora) for headings
- **Responsive Design**: Mobile-first approach, fully responsive across all devices
- **Accessibility**: Clean, readable design with proper contrast and semantic HTML

### Admin Features
- Complete Django admin panel for managing all content
- Easy-to-use interface for non-technical staff
- Manage testimonials, programmes, sermons, prayer requests, and inquiries
- Edit church information, leadership profiles, and Scripture verses
- No coding required for content updates

### Email Notifications
- Automatic email notifications for form submissions
- Contact submissions sent to admin email
- Prayer requests and inquiries logged in database
- Console email backend for development (configure SMTP for production)

## Project Structure

```
cachna_church_website/
├── church/                          # Main Django app
│   ├── migrations/                  # Database migrations
│   ├── models.py                    # Database models
│   ├── views.py                     # View logic
│   ├── forms.py                     # Form definitions
│   ├── admin.py                     # Admin configuration
│   ├── urls.py                      # App URL routing
│   └── apps.py                      # App configuration
├── church_config/                   # Django project settings
│   ├── settings.py                  # Project settings
│   ├── urls.py                      # Main URL routing
│   ├── wsgi.py                      # WSGI configuration
│   └── asgi.py                      # ASGI configuration
├── templates/                       # HTML templates
│   └── church/
│       ├── base.html                # Base template with header/footer
│       ├── home.html                # Homepage
│       ├── about.html               # About page
│       ├── services.html            # Services/Programmes page
│       ├── messages.html            # Messages/Media page
│       ├── contact.html             # Contact page
│       └── prayer_inquiry.html      # Prayer & Inquiry page
├── static/                          # Static files (CSS, JS, images)
│   ├── css/
│   ├── js/
│   └── images/
├── media/                           # User-uploaded files
├── manage.py                        # Django management script
├── db.sqlite3                       # SQLite database
└── DJANGO_README.md                 # This file
```

## Installation & Setup

### Prerequisites
- Python 3.8+
- pip (Python package manager)

### Step 1: Install Dependencies

```bash
cd /home/ubuntu/cachna_church_website
pip install django django-cors-headers pillow
```

### Step 2: Database Setup

The database has already been initialized with migrations applied. If you need to reset:

```bash
python manage.py migrate
```

### Step 3: Create Admin User (Already Done)

Admin credentials are pre-configured:
- **Username**: admin
- **Password**: admin123
- **Email**: admin@cachnachurch.com

To change the password:

```bash
python manage.py changepassword admin
```

### Step 4: Run Development Server

```bash
python manage.py runserver 0.0.0.0:8000
```

The website will be available at: `http://localhost:8000`
Admin panel: `http://localhost:8000/admin`

## Usage Guide

### Accessing the Admin Panel

1. Navigate to `http://localhost:8000/admin`
2. Log in with username: `admin` and password: `admin123`
3. You'll see the admin dashboard with all manageable content

### Managing Church Information

1. Go to Admin → Church Info
2. Click on "Church Info" to edit:
   - Church name, address, phone, email
   - Logo and hero banner
   - Welcome message and pastor information
   - Church history, mission, and vision
   - Social media links
   - Google Maps embed code

### Managing Testimonials

1. Go to Admin → Testimonials
2. Click "Add Testimonial" to create new testimonies
3. Set the order (lower numbers appear first in carousel)
4. Mark as anonymous if needed
5. Toggle active status to show/hide on homepage

### Managing Programmes

1. Go to Admin → Programmes
2. Add weekly, monthly, quarterly, or special event programmes
3. Set day, time, and location
4. Add descriptions and images
5. Toggle active status

### Managing Sermons

1. Go to Admin → Sermons
2. Add sermon title, speaker, and date
3. Add YouTube URL and/or audio URL
4. Upload thumbnail image
5. Add description (optional)

### Managing Leadership Profiles

1. Go to Admin → Leadership Profiles
2. Add team members with:
   - Name, position, bio
   - Photo, email, phone
   - Order (for display sequence)

### Managing Scripture Verses

1. Go to Admin → Scripture Verses
2. Add verse text and reference
3. Mark as active to display on homepage

### Managing Form Submissions

**Contact Submissions**:
1. Go to Admin → Contact Submissions
2. View all contact inquiries
3. Mark as read when processed
4. Cannot be deleted (read-only for audit trail)

**Prayer Requests**:
1. Go to Admin → Prayer Requests
2. View prayer requests (name/email optional)
3. Mark as read and toggle privacy status
4. Cannot be deleted (read-only)

**Inquiries**:
1. Go to Admin → Inquiries
2. View general inquiries
3. Filter by inquiry type
4. Mark as read when processed

## Email Configuration

### Development (Current)
Currently uses console email backend (emails printed to console).

### Production Configuration

Edit `church_config/settings.py`:

```python
# For Gmail
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'your-email@gmail.com'
EMAIL_HOST_PASSWORD = 'your-app-password'
DEFAULT_FROM_EMAIL = 'noreply@cachnachurch.com'

# For other SMTP servers, adjust accordingly
```

## Database Models

### ChurchInfo
Stores editable church information (name, address, contact, logos, social media, etc.)

### ScriptureVerse
Daily Scripture verses displayed on homepage

### Testimonial
Member testimonies with optional photos, displayed in carousel

### Programme
Church services and programmes (weekly, monthly, quarterly, special events)

### Sermon
Sermon archive with YouTube/audio links and thumbnails

### LeadershipProfile
Leadership team members with photos and contact information

### ContactSubmission
General contact form submissions

### PrayerRequest
Prayer request submissions (name/email optional)

### Inquiry
General inquiry submissions

## Customization

### Changing Colors

Edit the CSS variables in `templates/church/base.html`:

```css
:root {
    --primary: #1D2D50;      /* Deep navy blue */
    --accent: #D4AF37;       /* Subtle gold */
    --bg-light: #F8F8F8;     /* Off-white */
    --text-dark: #333333;    /* Dark gray */
    --text-light: #FFFFFF;   /* White */
}
```

### Adding New Pages

1. Create a new template in `templates/church/`
2. Add a view in `church/views.py`
3. Add URL pattern in `church/urls.py`
4. Add navigation link in `templates/church/base.html`

### Modifying Forms

Edit `church/forms.py` to customize form fields and validation.

## Troubleshooting

### Database Issues
```bash
# Reset database (WARNING: deletes all data)
rm db.sqlite3
python manage.py migrate
python manage.py createsuperuser
```

### Static Files Not Loading
```bash
python manage.py collectstatic --noinput
```

### Port Already in Use
```bash
python manage.py runserver 0.0.0.0:8001  # Use different port
```

## Security Notes

⚠️ **Important for Production**:

1. Change `SECRET_KEY` in `church_config/settings.py`
2. Set `DEBUG = False` in production
3. Configure proper `ALLOWED_HOSTS`
4. Use environment variables for sensitive settings
5. Enable HTTPS
6. Set up proper email backend
7. Use a production database (PostgreSQL recommended)
8. Change default admin password
9. Configure CORS settings appropriately

## Support & Documentation

- Django Documentation: https://docs.djangoproject.com/
- Django Admin: https://docs.djangoproject.com/en/stable/ref/contrib/admin/
- Django Forms: https://docs.djangoproject.com/en/stable/topics/forms/

## License

This project is created for CACHNA Church. All rights reserved.

---

**Last Updated**: February 2026
**Django Version**: 5.2.11
**Python Version**: 3.11.0
