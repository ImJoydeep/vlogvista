from django.urls import reverse_lazy
from .models import BlogPost, BlogCategory
from django.shortcuts import render

# Create your views here.

def blog(request):
   return render(request, 'blog.html', {})

def blogsingle(request):
   return render(request, 'blog-single.html', {})


from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView,
)


class BlogPostListView(ListView):
    model = BlogPost
    template_name = "blog/blog_list.html"
    context_object_name = "posts"
    paginate_by = 10

    def get_queryset(self):
        qs = BlogPost.objects.select_related("category", "image")
        if self.kwargs.get("category_slug"):
            qs = qs.filter(
                category__slug=self.kwargs["category_slug"],
                status="published",
            )
        return qs.filter(status="published").order_by("-created_at")


class BlogPostDetailView(DetailView):
    model = BlogPost
    template_name = "blog/blog_detail.html"
    context_object_name = "post"

    def get_queryset(self):
        return BlogPost.objects.select_related("category", "image").filter(
            status="published"
        )


class BlogPostCreateView(CreateView):
    model = BlogPost
    template_name = "blog/blog_form.html"
    fields = [
        "title",
        "content",
        "category",
        "image",
        "image_alt",
        "status",
        "seo_title",
        "seo_description",
    ]

    def get_success_url(self):
        return self.object.get_absolute_url()


class BlogPostUpdateView(UpdateView):
    model = BlogPost
    template_name = "blog/blog_form.html"
    fields = [
        "title",
        "content",
        "category",
        "image",
        "image_alt",
        "status",
        "seo_title",
        "seo_description",
    ]

    def get_success_url(self):
        return self.object.get_absolute_url()


class BlogPostDeleteView(DeleteView):
    model = BlogPost
    template_name = "blog/blog_confirm_delete.html"
    success_url = reverse_lazy("blog_list")







