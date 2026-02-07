from django.contrib import admin
from django.urls import path, include
from . import views
urlpatterns = [
    path('blog/',views.blog, name="blog"),
    path('blog-single/',views.blogsingle, name="blog-single"),

]