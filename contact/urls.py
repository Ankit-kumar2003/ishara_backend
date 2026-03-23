from django.urls import path
from . import views

urlpatterns = [
    path('',      views.send_contact_message, name='contact-submit'),
    path('info/', views.contact_info,         name='contact-info'),
]
