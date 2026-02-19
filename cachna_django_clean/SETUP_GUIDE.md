# CACHNA Church Website - Complete Local Setup Guide

This comprehensive guide will help you set up and run the Django church website on your local desktop.

## Prerequisites

Before starting, ensure you have:
- **Python 3.8 or higher** installed ([Download Python](https://www.python.org/downloads/))
- **pip** (comes with Python - installed automatically)
- A text editor or IDE (VS Code, PyCharm, Sublime Text, etc.)
- A web browser (Chrome, Firefox, Safari, Edge)

### Verify Python Installation

Open Command Prompt (Windows) or Terminal (Mac/Linux) and run:

```bash
python --version
pip --version
```

You should see version numbers like `Python 3.11.0` and `pip 23.0.1`. If not, reinstall Python.

---

## Step 1: Extract the Project

1. Download the `cachna_django_clean.zip` file to your computer
2. Right-click and select "Extract All" (Windows) or double-click (Mac/Linux)
3. Choose a location (Desktop or Documents recommended)
4. Open Command Prompt/Terminal and navigate to the extracted folder:

```bash
cd path/to/cachna_django_clean
```

Example on Windows:
```bash
cd C:\Users\YourName\Desktop\cachna_django_clean
```

Example on Mac/Linux:
```bash
cd ~/Desktop/cachna_django_clean
```

---

## Step 2: Create a Virtual Environment

A virtual environment keeps project dependencies isolated from your system Python.

### On Windows:
scr
```bash
python -m venv venv
venv\Scripts\activate
```

### On Mac/Linux:

```bash
python3 -m venv venv
source venv/bin/activate
```

**Success indicator**: You should see `(venv)` at the beginning of your terminal prompt, like:
```
(venv) C:\Users\YourName\Desktop\cachna_django_clean>
```

---

## Step 3: Install Dependencies

With the virtual environment activated, install required packages:

```bash
pip install -r requirements.txt
```

Or manually install:

```bash
pip install django django-cors-headers pillow
```

This installs:
- **Django 5.2.11**: The web framework
- **django-cors-headers**: For handling cross-origin requests
- **Pillow**: For image handling

---

## Step 4: Run the Development Server

Start the Django development server:

```bash
python manage.py runserver
```

Youcd
 should see output like:

```
Watching for file changes with StatReloader
Performing system checks...

System check identified no issues (0 silenced).
February 11, 2026 - 16:00:00
Django version 5.2.11, using settings 'church_config.settings'
Starting development server at http://127.0.0.1:8000/
Quit the server with CONTROL-C.
```

---

## Step 5: Access the Website

Open your web browser and visit:

### Main Website Pages

| Page | URL |
|------|-----|
| Homepage | http://localhost:8000 |
| About | http://localhost:8000/about/ |
| Services & Programmes | http://localhost:8000/services/ |
| Messages & Media | http://localhost:8000/messages/ |
| Contact | http://localhost:8000/contact/ |
| Prayer & Inquiry | http://localhost:8000/prayer-inquiry/ |

### Admin Panel

- **Admin Dashboard**: http://localhost:8000/admin/
- **Username**: `admin`
- **Password**: `HNAftAyomide`

---

## Step 6: Add Sample Content

The website is now running but appears empty because there's no content yet. Let's add sample data through the admin panel.

### Login to Admin Panel

1. Go to http://localhost:8000/admin/
2. Enter username: `admin`
3. Enter password: `HNAftAyomide`
4. Click "Sign in"

### Add Church Information

1. Click **"Church Info"** in the admin menu
2. Click **"Add Church Info"** button
3. Fill in the following fields:

| Field | Example Value |
|-------|----------------|
| Name | CACHNA Church |
| Address | 123 Church Street, Your City, State 12345 |
| Phone | +1-555-0123 |
| Email | info@cachnachurch.com |
| Hero Title | Welcome to CACHNA Church |
| Hero Subtitle | A place of faith, hope, and community |
| Welcome Message | We are delighted to have you here. Our church is a community of believers dedicated to serving God and spreading His love. |
| Overseer Name | Pastor John Smith |
| Overseer Wife Name | Mrs. Jane Smith |
| Church History | CACHNA Church was founded in 2010 with a vision to serve God and our community... |
| Mission Statement | To proclaim the Gospel of Jesus Christ and make disciples of all nations... |
| Vision Statement | To be a thriving, spirit-filled church that transforms lives... |
| Facebook URL | https://facebook.com/cachnachurch |
| Twitter URL | https://twitter.com/cachnachurch |
| Instagram URL | https://instagram.com/cachnachurch |
| YouTube URL | https://youtube.com/cachnachurch |

4. Click **"Save"** button

### Add a Scripture Verse

1. Click **"Scripture Verses"** in the admin menu
2. Click **"Add Scripture Verse"** button
3. Fill in:
   - **Verse Text**: "For God so loved the world that he gave his one and only Son, that whoever believes in him shall not perish but have eternal life."
   - **Reference**: "John 3:16"
   - **Is Active**: Check this box
4. Click **"Save"**

### Add Testimonials

1. Click **"Testimonials"** in the admin menu
2. Click **"Add Testimonial"** button
3. Fill in:
   - **Name**: "John Doe"
   - **Message**: "This church has changed my life. The love and support from the community is incredible. I've grown so much in my faith here."
   - **Is Anonymous**: Uncheck
   - **Is Active**: Check
   - **Order**: 0
4. Click **"Save"**

Repeat to add 3-5 testimonials (they will rotate in the carousel on the homepage).

### Add Programmes

1. Click **"Programmes"** in the admin menu
2. Click **"Add Programme"** button
3. Fill in:
   - **Title**: "Sunday Service"
   - **Description**: "Join us for our weekly Sunday worship service with prayer, worship, and preaching."
   - **Frequency**: "Weekly"
   - **Day of Week**: "Sunday"
   - **Time**: "09:00"
   - **Location**: "Main Sanctuary"
   - **Is Active**: Check
4. Click **"Save"**

Add more programmes:
- Wednesday Prayer (7:00 PM)
- Friday Vigil (10:00 PM)
- Youth Group (Saturday, 5:00 PM)

### Add Sermons

1. Click **"Sermons"** in the admin menu
2. Click **"Add Sermon"** button
3. Fill in:
   - **Title**: "The Power of Faith"
   - **Speaker**: "Pastor John"
   - **Date**: (Today's date)
   - **Description**: "A powerful message about having faith in God during difficult times."
   - **YouTube URL**: "https://www.youtube.com/embed/dQw4w9WgXcQ" (example - use real sermon URL)
   - **Is Active**: Check
4. Click **"Save"**

### Add Leadership Profiles

1. Click **"Leadership Profiles"** in the admin menu
2. Click **"Add Leadership Profile"** button
3. Fill in:
   - **Name**: "Pastor John Smith"
   - **Position**: "Senior Pastor"
   - **Bio**: "Pastor John has been serving in ministry for over 20 years. He is passionate about discipleship and community outreach."
   - **Email**: "pastor@cachnachurch.com"
   - **Phone**: "+1-555-0100"
   - **Order**: 0
   - **Is Active**: Check
4. Click **"Save"**

---

## Testing the Website

### Test 1: Navigation

1. Go to http://localhost:8000
2. Click each menu item:
   - Home
   - About
   - Services
   - Messages
   - Contact
   - Prayer & Inquiry
3. Verify all pages load correctly and display your content

### Test 2: Homepage Features

1. Check if hero banner displays
2. Verify welcome message appears
3. Check if testimonials carousel works (should auto-rotate every 8 seconds)
4. Verify Scripture verse displays
5. Check call-to-salvation section at bottom

### Test 3: Forms

#### Contact Form:
1. Go to http://localhost:8000/contact/
2. Fill in:
   - Full Name: "Test User"
   - WhatsApp Number: "+1-555-9999"
   - Email: "test@example.com"
   - Message: "This is a test message"
3. Click "Send Message"
4. You should see a success message
5. Go to Admin → Contact Submissions to verify it was saved

#### Prayer Request:
1. Go to http://localhost:8000/prayer-inquiry/
2. Click "Prayer Request" tab
3. Fill in:
   - Message: "Please pray for my family"
4. Click "Submit Prayer Request"
5. Go to Admin → Prayer Requests to verify

#### Inquiry:
1. Go to http://localhost:8000/prayer-inquiry/
2. Click "General Inquiry" tab
3. Fill in:
   - Full Name: "Test User"
   - WhatsApp Number: "+1-555-9999"
   - Message: "What time is Sunday service?"
4. Click "Submit Inquiry"
5. Go to Admin → Inquiries to verify

### Test 4: Responsive Design

1. Open any page in your browser
2. Press **F12** to open Developer Tools
3. Click the **mobile/responsive icon** (top-left of DevTools panel)
4. Test different screen sizes:
   - **Mobile**: 375px (iPhone)
   - **Tablet**: 768px (iPad)
   - **Desktop**: 1200px+
5. Verify:
   - Text is readable
   - Images scale properly
   - Navigation works on mobile (hamburger menu)
   - Forms are usable on mobile

### Test 5: Admin Panel Features

1. Go to http://localhost:8000/admin/
2. Test each section:
   - **Church Info**: Edit and save changes
   - **Testimonials**: Add, edit, mark inactive
   - **Programmes**: Create multiple, test filtering
   - **Sermons**: Add with YouTube links
   - **Leadership**: Add team members
   - **Scripture Verses**: Add multiple verses
   - **Contact Submissions**: View submissions (read-only)
   - **Prayer Requests**: View requests, mark as read
   - **Inquiries**: View inquiries, mark as read

---

## Troubleshooting

### Issue: "Port 8000 already in use"

**Solution**: Use a different port:
```bash
python manage.py runserver 8001
```

Then access at http://localhost:8001

### Issue: "ModuleNotFoundError: No module named 'django'"

**Solution**: Ensure virtual environment is activated and reinstall:
```bash
pip install -r requirements.txt
```

### Issue: "No such table: church_churchinfo"

**Solution**: Run migrations:
```bash
python manage.py migrate
```

### Issue: Database errors or corrupted data

**Solution**: Reset database (WARNING: deletes all data):
```bash
rm db.sqlite3
python manage.py migrate
python manage.py createsuperuser
```

Then create new admin user:
- Username: admin
- Password: admin123

### Issue: Can't login to admin

**Solution**: Reset admin password:
```bash
python manage.py changepassword admin
```

### Issue: Static files not loading (CSS looks broken)

**Solution**: Collect static files:
```bash
python manage.py collectstatic --noinput
```

### Issue: Images not displaying

**Solution**: Ensure media folder exists and has proper permissions:
```bash
mkdir -p media
```

---

## Project Structure

```
cachna_django_clean/
├── church/                          # Main Django app
│   ├── migrations/                  # Database migrations
│   │   ├── 0001_initial.py
│   │   └── __init__.py
│   ├── models.py                    # Database models (ChurchInfo, Testimonial, etc.)
│   ├── views.py                     # View logic for each page
│   ├── forms.py                     # Contact, Prayer, Inquiry forms
│   ├── admin.py                     # Admin panel configuration
│   ├── urls.py                      # URL routing for church app
│   ├── apps.py                      # App configuration
│   └── __init__.py
├── church_config/                   # Django project settings
│   ├── settings.py                  # Main settings file
│   ├── urls.py                      # Main URL routing
│   ├── wsgi.py                      # WSGI configuration
│   ├── asgi.py                      # ASGI configuration
│   └── __init__.py
├── templates/                       # HTML templates
│   └── church/
│       ├── base.html                # Base template (header, footer, nav)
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
├── media/                           # User-uploaded files (photos, banners)
├── manage.py                        # Django management script
├── db.sqlite3                       # SQLite database (pre-populated)
├── requirements.txt                 # Python dependencies
├── SETUP_GUIDE.md                   # This file
└── DJANGO_README.md                 # Detailed technical documentation
```

---

## Key Features

✅ **Responsive Design**: Works perfectly on desktop, tablet, and mobile
✅ **Dynamic Content**: All content managed via admin panel
✅ **Testimonial Carousel**: Auto-rotating testimonies on homepage
✅ **Form Handling**: Contact, prayer requests, and inquiries
✅ **Email Notifications**: Forms send notifications (console in dev)
✅ **Leadership Profiles**: Display team members with photos
✅ **Sermon Archive**: YouTube and audio links
✅ **Programme Calendar**: Weekly, monthly, quarterly events
✅ **Scripture Verses**: Daily verse display
✅ **Social Media Links**: Facebook, Twitter, Instagram, YouTube
✅ **Mobile Menu**: Hamburger menu on mobile devices
✅ **Clean Design**: Professional, reverent aesthetic

---

## Customization

### Change Colors

Edit `templates/church/base.html` and find the CSS variables section:

```css
:root {
    --primary: #1D2D50;      /* Deep navy blue */
    --accent: #D4AF37;       /* Subtle gold */
    --bg-light: #F8F8F8;     /* Off-white */
    --text-dark: #333333;    /* Dark gray */
    --text-light: #FFFFFF;   /* White */
}
```

Change these hex codes to your preferred colors.

### Change Fonts

In `templates/church/base.html`, find the Google Fonts import and change:

```html
<link href="https://fonts.googleapis.com/css2?family=Lora:wght@400;600&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
```

Visit [Google Fonts](https://fonts.google.com) to choose different fonts.

### Add New Pages

1. Create a new template in `templates/church/new_page.html`
2. Add a view in `church/views.py`
3. Add URL pattern in `church/urls.py`
4. Add navigation link in `templates/church/base.html`

---

## Next Steps

After testing locally, you can:

1. **Add More Content**: Use the admin panel to add more testimonials, programmes, sermons
2. **Customize Design**: Change colors, fonts, and layout in templates
3. **Configure Email**: Set up SMTP in `church_config/settings.py` for real email notifications
4. **Deploy**: Upload to hosting services like:
   - Heroku (free tier available)
   - PythonAnywhere (free tier available)
   - AWS
   - DigitalOcean
   - Render

5. **Add Features**: Implement:
   - Event registration
   - Donation system
   - Photo gallery
   - Blog/news section
   - Member directory

---

## Support & Documentation

- **Django Official Docs**: https://docs.djangoproject.com/
- **Django Admin Guide**: https://docs.djangoproject.com/en/stable/ref/contrib/admin/
- **Django Forms**: https://docs.djangoproject.com/en/stable/topics/forms/
- **Django Models**: https://docs.djangoproject.com/en/stable/topics/db/models/

For detailed technical documentation, see `DJANGO_README.md` in the project folder.

---

## Deactivating Virtual Environment

When you're done working on the project, deactivate the virtual environment:

```bash
deactivate
```

To work on the project again later, just activate the virtual environment again:

```bash
# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

---

**Congratulations! Your CACHNA Church website is ready to test locally! 🎉**

If you encounter any issues, refer to the Troubleshooting section above or check `DJANGO_README.md` for more detailed information.

Last Updated: February 2026
