from django.db import models
from django.utils import timezone
from django.core.validators import URLValidator

class ChurchInfo(models.Model):
    """Store editable church information"""
    name = models.CharField(max_length=255, default="CACHNA Church")
    address = models.TextField()
    phone = models.CharField(max_length=20)
    email = models.EmailField()
    logo = models.ImageField(upload_to='church/', null=True, blank=True)
    hero_banner = models.ImageField(upload_to='banners/', null=True, blank=True)
    hero_title = models.CharField(max_length=255, blank=True)
    hero_subtitle = models.TextField(blank=True)
    welcome_message = models.TextField(blank=True)
    overseer_name = models.CharField(max_length=255, blank=True)
    overseer_photo = models.ImageField(upload_to='leadership/', null=True, blank=True)
    overseer_wife_name = models.CharField(max_length=255, blank=True)
    overseer_wife_photo = models.ImageField(upload_to='leadership/', null=True, blank=True)
    church_history = models.TextField(blank=True)
    mission_statement = models.TextField(blank=True)
    vision_statement = models.TextField(blank=True)
    facebook_url = models.URLField(blank=True)
    twitter_url = models.URLField(blank=True)
    instagram_url = models.URLField(blank=True)
    youtube_url = models.URLField(blank=True)
    google_map_embed = models.TextField(blank=True, help_text="Google Maps embed code")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = "Church Info"

    def __str__(self):
        return self.name


class ScriptureVerse(models.Model):
    """Store daily Scripture verses"""
    verse_text = models.TextField()
    reference = models.CharField(max_length=100)
    date = models.DateField(auto_now_add=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-date']

    def __str__(self):
        return f"{self.reference} - {self.date}"


class Testimonial(models.Model):
    """Store church testimonials for carousel"""
    name = models.CharField(max_length=255)
    message = models.TextField()
    photo = models.ImageField(upload_to='testimonials/', null=True, blank=True)
    is_anonymous = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    order = models.IntegerField(default=0, help_text="Order in carousel (lower numbers appear first)")

    class Meta:
        ordering = ['order', '-created_at']

    def __str__(self):
        return f"{self.name if not self.is_anonymous else 'Anonymous'} - Testimonial"


class Programme(models.Model):
    """Store church programmes and services"""
    FREQUENCY_CHOICES = [
        ('weekly', 'Weekly'),
        ('monthly', 'Monthly'),
        ('quarterly', 'Quarterly'),
        ('special', 'Special Event'),
    ]

    title = models.CharField(max_length=255)
    description = models.TextField()
    frequency = models.CharField(max_length=20, choices=FREQUENCY_CHOICES)
    day_of_week = models.CharField(max_length=20, blank=True, help_text="e.g., Sunday, Monday")
    time = models.TimeField(null=True, blank=True)
    location = models.CharField(max_length=255, blank=True)
    start_date = models.DateField(null=True, blank=True)
    end_date = models.DateField(null=True, blank=True)
    image = models.ImageField(upload_to='programmes/', null=True, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['day_of_week', 'time']

    def __str__(self):
        return self.title


class Sermon(models.Model):
    """Store sermon information with media links"""
    title = models.CharField(max_length=255)
    speaker = models.CharField(max_length=255, blank=True)
    date = models.DateField()
    description = models.TextField(blank=True)
    youtube_url = models.URLField(blank=True, help_text="YouTube video URL")
    audio_url = models.URLField(blank=True, help_text="Audio file URL")
    thumbnail = models.ImageField(upload_to='sermons/', null=True, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-date']

    def __str__(self):
        return f"{self.title} - {self.date}"


class LeadershipProfile(models.Model):
    """Store leadership team profiles"""
    name = models.CharField(max_length=255)
    position = models.CharField(max_length=255)
    bio = models.TextField(blank=True)
    photo = models.ImageField(upload_to='leadership/')
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=20, blank=True)
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['order']
        verbose_name_plural = "Leadership Profiles"

    def __str__(self):
        return f"{self.name} - {self.position}"


class ContactSubmission(models.Model):
    """Store contact form submissions"""
    name = models.CharField(max_length=255)
    whatsapp_number = models.CharField(max_length=20)
    email = models.EmailField(blank=True)
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Contact from {self.name} - {self.created_at.strftime('%Y-%m-%d')}"


class PrayerRequest(models.Model):
    """Store prayer requests"""
    name = models.CharField(max_length=255, blank=True)
    email = models.EmailField(blank=True)
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    is_private = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Prayer Request - {self.created_at.strftime('%Y-%m-%d')}"


class Inquiry(models.Model):
    """Store general inquiries"""
    name = models.CharField(max_length=255)
    whatsapp_number = models.CharField(max_length=20)
    email = models.EmailField(blank=True)
    message = models.TextField()
    inquiry_type = models.CharField(max_length=100, blank=True)
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Inquiry from {self.name} - {self.created_at.strftime('%Y-%m-%d')}"
