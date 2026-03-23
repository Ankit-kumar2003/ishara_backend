from django.urls import path
from . import views

urlpatterns = [
    # Home
    path('home/',                    views.home_summary,        name='home-summary'),

    # About
    path('about/',                   views.about_data,          name='about-data'),

    # Profile
    path('profile/',                 views.profile,             name='profile'),

    # Education
    path('education/',               views.education_list,      name='education-list'),

    # Experience
    path('experience/',              views.experience_list,     name='experience-list'),

    # Skills
    path('skills/',                  views.skills_list,         name='skills-list'),

    # Portfolio items
    path('items/',                   views.portfolio_list,      name='portfolio-list'),
    path('items/categories/',        views.portfolio_categories,name='portfolio-categories'),

    # Certifications
    path('certifications/',          views.certification_list,  name='certification-list'),
]
