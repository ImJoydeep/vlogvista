from django.contrib import admin
from django.urls import path, include
from . import views
urlpatterns = [
    path('job/',views.jobsingle, name="job-single"),
    # path('job-listings/',views.joblistings, name="job-listings"),
    path('listings/',views.JobListView.as_view(), name="listings"),
    path("listings/type/<slug:employment_type>/", views.JobListView.as_view(), name="listings_employment_type"),
    path("listings/<slug:title>/", views.JobListView.as_view(), name="listings_title"),
    path("listings/<slug:title>/<slug:location>/", views.JobListView.as_view(), name="listings_title_location"),
    path('<slug:slug>/',views.JobDetailView.as_view(), name="job_detail"),

]