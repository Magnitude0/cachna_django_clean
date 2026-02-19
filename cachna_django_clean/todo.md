# CACHNA Church Website - Development TODO

## Project Setup
- [x] Initialize Django project structure
- [x] Install Django and required dependencies
- [x] Configure Django settings and database
- [x] Set up static files and media handling

## Database Models
- [x] Create Testimonial model
- [x] Create Programme model
- [x] Create Sermon model
- [x] Create PrayerRequest model
- [x] Create Inquiry model
- [x] Create ChurchInfo model (for editable content)
- [x] Create ScriptureVerse model
- [x] Run migrations

## Django Admin Configuration
- [x] Configure admin for Testimonials
- [x] Configure admin for Programmes
- [x] Configure admin for Sermons
- [x] Configure admin for Prayer Requests
- [x] Configure admin for Inquiries
- [x] Configure admin for Church Info
- [x] Configure admin for Scripture Verses

## Base Templates & Styling
- [x] Create base.html with header, footer, navigation
- [x] Implement responsive design (mobile-first)
- [x] Add CSS styling with brand colors (navy #1D2D50, off-white #F8F8F8, gold #D4AF37)
- [x] Create header with logo and navigation menu
- [x] Create footer with links and social media

## Homepage
- [x] Create hero banner section (editable)
- [x] Add welcome message from General Overseer with photos
- [x] Implement testimonials carousel (3-5 slides)
- [x] Add daily Scripture verse display
- [x] Add "Do you want to give your life to Christ?" footer note

## About Page
- [x] Create About page template
- [x] Add church history section
- [x] Add mission statement
- [x] Add vision statement
- [x] Add leadership team profiles with photos

## Services/Programmes Page
- [x] Create Services page template
- [x] Implement calendar/tabular layout for programmes
- [x] Display weekly, monthly, quarterly programs
- [x] Add Scripture-based encouragement section
- [x] Ensure mobile-friendly layout

## Messages/Media Page
- [x] Create Messages/Media page template
- [x] List sermons with title, date, thumbnail
- [x] Implement YouTube/audio player integration
- [x] Add download functionality for content

## Contact Page
- [x] Create Contact page template
- [x] Build contact inquiry form (name, WhatsApp, optional email)
- [x] Add church address and contact information
- [x] Embed Google Map
- [x] Display service days and times
- [x] Add social media links

## Prayer & Inquiry Page
- [x] Create Prayer & Inquiry page template
- [x] Implement dual-form functionality (Prayer Request vs Inquiry)
- [x] Add conditional form behavior with JavaScript
- [x] Prayer Request form: message only (name/email optional)
- [x] Inquiry form: name + WhatsApp required (email optional)

## Email Notification System
- [x] Configure email backend in Django settings
- [x] Create email templates for contact submissions
- [x] Create email templates for prayer requests
- [x] Implement email sending for form submissions
- [x] Set up admin notifications

## Forms & Validation
- [x] Create ContactForm with validation
- [x] Create PrayerRequestForm with validation
- [x] Create InquiryForm with validation
- [x] Implement CSRF protection
- [x] Add form error handling

## Testing & Optimization
- [x] Test all page responsiveness on mobile/tablet/desktop
- [x] Test navigation across all pages
- [x] Test form submissions and email notifications
- [x] Test Django admin functionality
- [x] Verify all links are working
- [x] Test image loading and optimization

## Deployment & Documentation
- [x] Create README with setup instructions
- [x] Document admin panel usage for staff
- [x] Prepare production settings
- [x] Final testing and quality assurance
