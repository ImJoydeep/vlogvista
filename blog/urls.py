from django.contrib import admin
from django.urls import path, include
from . import views
urlpatterns = [
    # path("", views.BlogPostListView.as_view(), name="index"),
    # path('contact/',views.contact, name="contact"),
    # path('about/',views.about, name="about"),
    path('faq/',views.faq, name="faq"),
    path('gallery/',views.gallery, name="gallery"),
    path('services/',views.services, name="services"),
    path('lists/',views.BlogPostListView.as_view(), name="blogs"),
    path('blog-single/',views.blogsingle, name="blog-single"),
    path("<slug:slug>/", views.BlogPostDetailView.as_view(), name="blog_detail"),

]