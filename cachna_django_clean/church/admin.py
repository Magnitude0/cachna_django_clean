from django.contrib import admin
from .models import (
    ChurchInfo, ScriptureVerse, Testimonial, Programme, 
    Sermon, LeadershipProfile, ContactSubmission, PrayerRequest, Inquiry
)


@admin.register(ChurchInfo)
class ChurchInfoAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone', 'updated_at')
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'address', 'phone', 'email', 'logo')
        }),
        ('Hero Banner', {
            'fields': ('hero_banner', 'hero_title', 'hero_subtitle')
        }),
        ('Welcome Message', {
            'fields': ('welcome_message', 'overseer_name', 'overseer_photo', 'overseer_wife_name', 'overseer_wife_photo')
        }),
        ('Church Details', {
            'fields': ('church_history', 'mission_statement', 'vision_statement')
        }),
        ('Social Media & Map', {
            'fields': ('facebook_url', 'twitter_url', 'instagram_url', 'youtube_url', 'google_map_embed')
        }),
    )
    readonly_fields = ('created_at', 'updated_at')


@admin.register(ScriptureVerse)
class ScriptureVerseAdmin(admin.ModelAdmin):
    list_display = ('reference', 'date', 'is_active')
    list_filter = ('is_active', 'date')
    search_fields = ('reference', 'verse_text')
    readonly_fields = ('created_at',)


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ('name', 'is_anonymous', 'is_active', 'order', 'created_at')
    list_filter = ('is_anonymous', 'is_active')
    list_editable = ('order', 'is_active')
    search_fields = ('name', 'message')
    readonly_fields = ('created_at',)
    fieldsets = (
        ('Testimonial Information', {
            'fields': ('name', 'is_anonymous', 'message', 'photo')
        }),
        ('Settings', {
            'fields': ('is_active', 'order')
        }),
    )


@admin.register(Programme)
class ProgrammeAdmin(admin.ModelAdmin):
    list_display = ('title', 'frequency', 'day_of_week', 'time', 'is_active')
    list_filter = ('frequency', 'is_active', 'day_of_week')
    list_editable = ('is_active',)
    search_fields = ('title', 'description')
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('Programme Details', {
            'fields': ('title', 'description', 'frequency', 'image')
        }),
        ('Schedule', {
            'fields': ('day_of_week', 'time', 'start_date', 'end_date')
        }),
        ('Location', {
            'fields': ('location',)
        }),
        ('Settings', {
            'fields': ('is_active',)
        }),
    )


@admin.register(Sermon)
class SermonAdmin(admin.ModelAdmin):
    list_display = ('title', 'speaker', 'date', 'is_active')
    list_filter = ('is_active', 'date')
    list_editable = ('is_active',)
    search_fields = ('title', 'speaker', 'description')
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('Sermon Information', {
            'fields': ('title', 'speaker', 'date', 'description', 'thumbnail')
        }),
        ('Media Links', {
            'fields': ('youtube_url', 'audio_url')
        }),
        ('Settings', {
            'fields': ('is_active',)
        }),
    )


@admin.register(LeadershipProfile)
class LeadershipProfileAdmin(admin.ModelAdmin):
    list_display = ('name', 'position', 'order', 'is_active')
    list_filter = ('is_active',)
    list_editable = ('order', 'is_active')
    search_fields = ('name', 'position', 'bio')
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('Personal Information', {
            'fields': ('name', 'position', 'bio', 'photo')
        }),
        ('Contact Information', {
            'fields': ('email', 'phone')
        }),
        ('Settings', {
            'fields': ('order', 'is_active')
        }),
    )


@admin.register(ContactSubmission)
class ContactSubmissionAdmin(admin.ModelAdmin):
    list_display = ('name', 'whatsapp_number', 'created_at', 'is_read')
    list_filter = ('is_read', 'created_at')
    list_editable = ('is_read',)
    search_fields = ('name', 'email', 'whatsapp_number', 'message')
    readonly_fields = ('created_at', 'name', 'whatsapp_number', 'email', 'message')
    fieldsets = (
        ('Contact Information', {
            'fields': ('name', 'whatsapp_number', 'email')
        }),
        ('Message', {
            'fields': ('message',)
        }),
        ('Status', {
            'fields': ('is_read', 'created_at')
        }),
    )

    def has_add_permission(self, request):
        return False

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(PrayerRequest)
class PrayerRequestAdmin(admin.ModelAdmin):
    list_display = ('name', 'is_private', 'is_read', 'created_at')
    list_filter = ('is_private', 'is_read', 'created_at')
    list_editable = ('is_read', 'is_private')
    search_fields = ('name', 'email', 'message')
    readonly_fields = ('created_at', 'message')
    fieldsets = (
        ('Requester Information', {
            'fields': ('name', 'email')
        }),
        ('Prayer Request', {
            'fields': ('message',)
        }),
        ('Status', {
            'fields': ('is_private', 'is_read', 'created_at')
        }),
    )

    def has_add_permission(self, request):
        return False

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(Inquiry)
class InquiryAdmin(admin.ModelAdmin):
    list_display = ('name', 'inquiry_type', 'whatsapp_number', 'created_at', 'is_read')
    list_filter = ('is_read', 'created_at', 'inquiry_type')
    list_editable = ('is_read',)
    search_fields = ('name', 'email', 'whatsapp_number', 'message')
    readonly_fields = ('created_at', 'name', 'whatsapp_number', 'email', 'message')
    fieldsets = (
        ('Contact Information', {
            'fields': ('name', 'whatsapp_number', 'email', 'inquiry_type')
        }),
        ('Message', {
            'fields': ('message',)
        }),
        ('Status', {
            'fields': ('is_read', 'created_at')
        }),
    )

    def has_add_permission(self, request):
        return False

    def has_delete_permission(self, request, obj=None):
        return False
