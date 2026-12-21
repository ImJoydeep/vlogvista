from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView,
)

from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse_lazy
from django.contrib import admin
from django.utils.html import format_html
from .models import BlogPost, BlogImage, BlogCategory



@admin.action(description="Publish selected posts")
def make_published(modeladmin, request, queryset):
    qs = queryset.filter(status="draft")
    updated = qs.update(status="published")
    modeladmin.message_user(
        request,
        f"{updated} draft post(s) were published."
    )

@admin.action(description="Unpublish (move to draft)")
def make_draft(modeladmin, request, queryset):
    qs = queryset.filter(status="published")
    updated = qs.update(status="draft")
    modeladmin.message_user(
        request,
        f"{updated} post(s) were moved to draft."
    )


@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    list_display = ("title", "status", "created_at")
    list_filter = ("status",)
    search_fields = ("title",)
    readonly_fields = ("created_at", "updated_at")
    actions = [make_published, make_draft]

    fieldsets = (
        ("Content", {
            "fields": (
                "title",
                "content",
                "category",
                "image",
                "image_alt",
                "status",
            )
        }),
        ("SEO (Advanced)", {
            "classes": ("collapse",),
            "fields": (
                "seo_title",
                "seo_description",
                "slug",
            )
        }),
        ("Timestamps", {
            "classes": ("collapse",),
            "fields": ("created_at", "updated_at"),
        }),
    )
    
@admin.register(BlogCategory)
class BlogCategoryAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)




@admin.register(BlogImage)
class BlogImageAdmin(admin.ModelAdmin):
    list_display = ("name", "image_preview")
    search_fields = ("name",)

    def image_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="height:50px;border-radius:4px;" />',
                obj.image.url
            )
        return "—"

    image_preview.short_description = "Preview"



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
