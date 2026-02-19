from django import forms
from .models import ContactSubmission, PrayerRequest, Inquiry


class ContactForm(forms.ModelForm):
    """Form for general contact inquiries"""
    class Meta:
        model = ContactSubmission
        fields = ['name', 'whatsapp_number', 'email', 'message']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Your Name',
                'required': True
            }),
            'whatsapp_number': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'WhatsApp Number',
                'required': True
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Email (optional)',
                'required': False
            }),
            'message': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Your Message',
                'rows': 5,
                'required': True
            }),
        }


class PrayerRequestForm(forms.ModelForm):
    """Form for prayer requests"""
    class Meta:
        model = PrayerRequest
        fields = ['name', 'email', 'message']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Your Name (optional)',
                'required': False
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Email (optional)',
                'required': False
            }),
            'message': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Your Prayer Request',
                'rows': 5,
                'required': True
            }),
        }


class InquiryForm(forms.ModelForm):
    """Form for general inquiries"""
    class Meta:
        model = Inquiry
        fields = ['name', 'whatsapp_number', 'email', 'message', 'inquiry_type']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Your Name',
                'required': True
            }),
            'whatsapp_number': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'WhatsApp Number',
                'required': True
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Email (optional)',
                'required': False
            }),
            'inquiry_type': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Type of Inquiry (optional)',
                'required': False
            }),
            'message': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Your Inquiry',
                'rows': 5,
                'required': True
            }),
        }
