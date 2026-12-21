from django.contrib import admin
from .models import Job, JobImage, Company_logo
# Register your models here.


@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "company",
        "location",
        "employment_type",
        "application_deadline",
        "posted_date",
    )
    list_filter = ("employment_type", "location", "posted_date")
    search_fields = ("title", "company", "location", "description")
    prepopulated_fields = {"slug": ("title",)}  # slug auto-fills while typing the title
    readonly_fields = ("posted_date",)
    date_hierarchy = "posted_date"
    ordering = ("-posted_date",)
    list_per_page = 20
    save_on_top = True

    fieldsets = (
        ("Basic info", {
            "fields": ("title", "slug", "company", "company_logo", "location"),
        }),
        ("Image", {
            "fields": ("image", "image_alt"),
        }),
        ("Job details", {
            "fields": (
                "employment_type",
                "vacancy",
                "salary",
                "education",
                "experience",
                "application_deadline",
                "apply_link",
            ),
        }),
        ("Content", {
            "fields": ("description", "responsibilities"),
        }),
        ("Meta", {
            "fields": ("posted_date",),
        }),
    )


admin.site.register(JobImage)
admin.site.register(Company_logo)