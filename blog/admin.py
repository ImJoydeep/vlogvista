from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView,
)
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse_lazy
from .models import BlogPost


class AdminRequiredMixin(LoginRequiredMixin, UserPassesTestMixin):
    """Allow only admin/staff users"""

    def test_func(self):
        return self.request.user.is_staff or self.request.user.is_superuser


class BlogPostListView(ListView):
    model = BlogPost
    template_name = "blog/blog_list.html"
    context_object_name = "posts"
    paginate_by = 10

    def get_queryset(self):
        qs = BlogPost.objects.select_related("category", "image")
        if self.request.user.is_staff or self.request.user.is_superuser:
            if self.kwargs.get("category_slug"):
                qs = qs.filter(category__slug=self.kwargs["category_slug"])
            return qs.order_by("-created_at")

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
        qs = BlogPost.objects.select_related("category", "image")
        if self.request.user.is_staff or self.request.user.is_superuser:
            return qs
        return qs.filter(status="published")


class BlogPostCreateView(AdminRequiredMixin, CreateView):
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


class BlogPostUpdateView(AdminRequiredMixin, UpdateView):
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


class BlogPostDeleteView(AdminRequiredMixin, DeleteView):
    model = BlogPost
    template_name = "blog/blog_confirm_delete.html"
    success_url = reverse_lazy("blog_list")
