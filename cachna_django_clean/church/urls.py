from django.urls import path
from . import views

urlpatterns = [
    path('', views.HomeView.as_view(), name='home'),
    path('about/', views.AboutView.as_view(), name='about'),
    path('services/', views.ServicesView.as_view(), name='services'),
    path('messages/', views.MessagesView.as_view(), name='messages'),
    path('contact/', views.ContactView.as_view(), name='contact'),
    path('prayer-inquiry/', views.PrayerInquiryView.as_view(), name='prayer_inquiry'),
]
