from django.contrib import admin
from django.urls import path, include
from . import views
urlpatterns = [
    path('',views.homepage, name="index"),
    path('about/',views.about, name="about"),
    path('blog/',views.blog, name="blog"),
    path('blog-single/',views.blogsingle, name="blog-single"),
    path('faq/',views.faq, name="faq"),
    path('contact/',views.contact, name="contact"),
    path('gallery/',views.gallery, name="gallery"),
    path('login/',views.login, name="login"),
    path('post-job/',views.jobpost, name="post-job"),
    path('job-single/',views.jobsingle, name="job-single"),
    path('job-listings/',views.joblistings, name="job-listings"),
    path('services/',views.services, name="services"),
    path('service-single/',views.servicesingle, name="service-single"),
    path('portfolio/',views.portfolio, name="portfolio"),
    path('portfolio-single/',views.portfoliosingle, name="portfolio-single"),
    path('testimonials/',views.testimonials, name="testimonials"),
]