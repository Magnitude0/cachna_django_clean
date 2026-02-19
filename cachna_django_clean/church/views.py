from django.shortcuts import render, redirect
from django.views.generic import TemplateView, ListView, DetailView
from django.core.mail import send_mail
from django.conf import settings
from django.contrib import messages
from .models import (
    ChurchInfo, ScriptureVerse, Testimonial, Programme, 
    Sermon, LeadershipProfile, ContactSubmission, PrayerRequest, Inquiry
)
from .forms import ContactForm, PrayerRequestForm, InquiryForm


def get_church_info():
    """Get or create default church info"""
    church_info, _ = ChurchInfo.objects.get_or_create(pk=1)
    return church_info


def get_latest_scripture():
    """Get latest active scripture verse"""
    return ScriptureVerse.objects.filter(is_active=True).first()


class HomeView(TemplateView):
    template_name = 'church/home.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['church_info'] = get_church_info()
        context['scripture'] = get_latest_scripture()
        context['testimonials'] = Testimonial.objects.filter(is_active=True)[:5]
        return context


class AboutView(TemplateView):
    template_name = 'church/about.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['church_info'] = get_church_info()
        context['leadership'] = LeadershipProfile.objects.filter(is_active=True)
        return context


class ServicesView(TemplateView):
    template_name = 'church/services.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['church_info'] = get_church_info()
        context['programmes'] = Programme.objects.filter(is_active=True)
        context['scripture'] = get_latest_scripture()
        return context


class MessagesView(TemplateView):
    template_name = 'church/messages.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['church_info'] = get_church_info()
        context['sermons'] = Sermon.objects.filter(is_active=True)
        return context


class ContactView(TemplateView):
    template_name = 'church/contact.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['church_info'] = get_church_info()
        context['form'] = ContactForm()
        return context

    def post(self, request, *args, **kwargs):
        form = ContactForm(request.POST)
        if form.is_valid():
            contact = form.save()
            # Send email to admin
            try:
                send_mail(
                    subject=f'New Contact Submission from {contact.name}',
                    message=f'Name: {contact.name}\\nWhatsApp: {contact.whatsapp_number}\\nEmail: {contact.email}\\n\\nMessage:\\n{contact.message}',
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=['admin@cachnachurch.com'],
                    fail_silently=True,
                )
            except Exception as e:
                print(f'Email sending error: {e}')
            
            messages.success(request, 'Thank you for contacting us. We will get back to you soon.')
            return redirect('contact')
        
        context = self.get_context_data(**kwargs)
        context['form'] = form
        return render(request, self.template_name, context)


class PrayerInquiryView(TemplateView):
    template_name = 'church/prayer_inquiry.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['church_info'] = get_church_info()
        context['prayer_form'] = PrayerRequestForm()
        context['inquiry_form'] = InquiryForm()
        return context

    def post(self, request, *args, **kwargs):
        form_type = request.POST.get('form_type')
        
        if form_type == 'prayer':
            form = PrayerRequestForm(request.POST)
            if form.is_valid():
                prayer = form.save()
                # Send email to admin
                try:
                    send_mail(
                        subject='New Prayer Request',
                        message=f'Name: {prayer.name or "Anonymous"}\\nEmail: {prayer.email or "Not provided"}\\n\\nPrayer Request:\\n{prayer.message}',
                        from_email=settings.DEFAULT_FROM_EMAIL,
                        recipient_list=['admin@cachnachurch.com'],
                        fail_silently=True,
                    )
                except Exception as e:
                    print(f'Email sending error: {e}')
                
                messages.success(request, 'Your prayer request has been submitted. Thank you for trusting us with your prayers.')
                return redirect('prayer_inquiry')
        
        elif form_type == 'inquiry':
            form = InquiryForm(request.POST)
            if form.is_valid():
                inquiry = form.save()
                # Send email to admin
                try:
                    send_mail(
                        subject=f'New Inquiry from {inquiry.name}',
                        message=f'Name: {inquiry.name}\\nWhatsApp: {inquiry.whatsapp_number}\\nEmail: {inquiry.email or "Not provided"}\\nType: {inquiry.inquiry_type or "General"}\\n\\nInquiry:\\n{inquiry.message}',
                        from_email=settings.DEFAULT_FROM_EMAIL,
                        recipient_list=['admin@cachnachurch.com'],
                        fail_silently=True,
                    )
                except Exception as e:
                    print(f'Email sending error: {e}')
                
                messages.success(request, 'Your inquiry has been received. We will respond shortly.')
                return redirect('prayer_inquiry')
        
        context = self.get_context_data(**kwargs)
        if form_type == 'prayer':
            context['prayer_form'] = form
        else:
            context['inquiry_form'] = form
        return render(request, self.template_name, context)
