from django.db import models
from django.urls import reverse
from django.utils.text import slugify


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

class JobImage(models.Model):
    name = models.CharField(max_length=150)
    image = models.ImageField(upload_to='Joblibrary/')

    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name_plural = "Job Image Library"

# Image Library Model

class SEOBase(models.Model):
    seo_title = models.CharField(max_length=70)
    seo_description = models.CharField(max_length=255)
    slug = models.SlugField(unique=True,max_length=300)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    class Meta:
        abstract = True


class BlogCategory(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    seo_title = models.CharField(max_length=70)
    seo_description = models.CharField(max_length=170)

    def __str__(self):
        return self.name
    
class BlogPost(SEOBase):
    title = models.CharField(max_length=255)
    content = models.TextField()
    category = models.ForeignKey(BlogCategory, on_delete=models.CASCADE, related_name='posts')
    image = models.ForeignKey(BlogImage, on_delete=models.CASCADE)
    image_alt = models.CharField(max_length=255)
    status = models.CharField(max_length=10, choices=BLOG_CHOICE, default = "draft")
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
            super().save(*args, **kwargs)

    def get_absolute_url(self):
        return f"/blog/{self.category.slug}/{self.slug}"

    def __str__(self):
        return self.title
    




# class Job(models.Model):
#     title = models.CharField(max_length=550, blank=True)
#     company = models.CharField(max_length=255, blank=True)
#     image = models.ForeignKey(JobImage, on_delete=models.CASCADE, blank=True)
#     location = models.CharField(max_length=150, blank=True)
#     description = models.TextField()
#     education_experience = models.CharField(max_length=255, blank=True)
#     apply_link = models.URLField()
#     vacancy = models.CharField(max_length=255, blank=True)
#     employment_status = models.CharField(max_length=150, blank=True)
#     salary = models.CharField(max_length=200, blank=True)
#     application_deadline  = models.CharField(max_length=150, blank=True)
#     responsibilities = models.TextField()
#     other_benifits = models.TextField(blank=True)
#     slug = models.SlugField(unique=True, blank=True)
#     posted_date = models.DateTimeField(auto_now_add=True)

#     def __str__(self):
#         return self.title
    
#     def get_absolute_url(self):
#         return reverse('job_detail', kwargs={'pk': self.pk})
    

        