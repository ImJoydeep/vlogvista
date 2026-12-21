from django.urls import reverse_lazy
from blog.models import BlogPost, BlogCategory
from jobs.models import Job, JobImage, Company_logo
from django.shortcuts import render

# Create your views here.

def faq(request):
   return render(request, 'faq.html', {})

def gallery(request):
   return render(request, 'gallery.html', {})

def blog(request):
   return render(request, 'blogs/blog.html', {})

def blogsingle(request):
   return render(request, 'blogs/blog-single.html', {})

def services(request):
   return render(request, 'services.html', {})


from django.views.generic import (
    ListView,
    DetailView,
)

class BlogPostListView(ListView):
    model = BlogPost
    template_name = "blogs/blog.html"
    context_object_name = "posts"
    paginate_by = 4

    def get_queryset(self):
        qs = BlogPost.objects.select_related("category", "image")

        # Only published posts for public users
        if not self.request.user.is_staff:
            qs = qs.filter(status="published")

        return qs.order_by("-created_at")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["categories"] = BlogCategory.objects.all()
        return context



class BlogPostDetailView(DetailView):
    model = BlogPost
    template_name = "blogs/blog-single.html"
    context_object_name = "post"

    def get_queryset(self):
        qs = BlogPost.objects.select_related("category", "image")

        # Draft visible only to admin
        if not self.request.user.is_staff:
            qs = qs.filter(status="published")

        return qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["categories"] = BlogCategory.objects.all()
        return context








