"""
URL configuration for blogvista project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.conf.urls.static import static
from django.urls import path, include
from django.contrib import admin
from django.conf import settings
from django.views.generic import TemplateView
from jobs.views import JobListView, terms_conditions, privacy

urlpatterns = [
    path('admin/', admin.site.urls),
    # path("<slug:title>/", JobListView.as_view(), name="listings_title"),
    # path("<slug:title>/<slug:location>/", JobListView.as_view(), name="listings_title_location"),
    # path('', TemplateView.as_view(template_name="index.html"), name='index'),
    path("", JobListView.as_view(), name="index"),
    path("jobs/", include("jobs.urls")),
    path('about/', TemplateView.as_view(template_name="about.html"), name='about'),
    path('contact/', TemplateView.as_view(template_name="contact.html"), name='contact'),
    path('termsconditions/', terms_conditions, name="terms-conditions"),
    path('privacy/', privacy, name="privacy"),
    path('blogs/', include('blog.urls')),
    path("ckeditor/", include("ckeditor_uploader.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
