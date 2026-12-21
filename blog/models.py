from django.db import models
from django.utils.html import strip_tags
from django.urls import reverse
from django.utils.text import slugify
from ckeditor_uploader.fields import RichTextUploadingField
import uuid

BLOG_CHOICE = (
    ("draft", "Draft"),
    ("published", "Published"),
    )

class BlogImage(models.Model):
    name = models.CharField(max_length=150)
    image = models.ImageField(upload_to='Bloglibrary/')

    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name_plural = "Blog Image Library"


class SEOBase(models.Model):
    seo_title = models.CharField(max_length=70, blank=True)
    seo_description = models.CharField(max_length=255, blank=True)
    slug = models.SlugField(max_length=300, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    class Meta:
        abstract = True


class BlogCategory(models.Model):
    name = models.CharField(max_length=100, unique=True)

    class Meta:
        ordering = ("name",)
    
class BlogPost(SEOBase):
    title = models.CharField(max_length=255)
    content = RichTextUploadingField()
    category = models.ForeignKey(BlogCategory, on_delete=models.SET_NULL, null=True, blank=True, related_name='posts')
    image = models.ForeignKey(BlogImage, on_delete=models.SET_NULL, null=True, blank=True)
    image_alt = models.CharField(max_length=255, blank=True)
    status = models.CharField(max_length=10, choices=BLOG_CHOICE, default = "draft")
    
    def save(self, *args, **kwargs):
        # SLUG
        if not self.slug:
            base_slug = slugify(self.title)[:300]
            self.slug = f"{base_slug}-{uuid.uuid4().hex[:6]}"


        # SEO TITLE (Google sweet spot ≈ 55–60 chars)
        if not self.seo_title:
            self.seo_title = self.title.strip()[:70]

        # SEO DESCRIPTION
        if not self.seo_description:
            plain_text = strip_tags(self.content).strip()
            self.seo_description = plain_text[:160]

        super().save(*args, **kwargs)


    def get_absolute_url(self):
        return f"/blog/{self.slug}/"

    def __str__(self):
        return self.title
    

