from django.db import models
from django.urls import reverse
from django.utils.text import slugify

# Create your models here.



class JobImage(models.Model):
    name = models.CharField(max_length=150)
    # image = models.ImageField(upload_to='Joblibrary/')

    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name_plural = "Job Image Library"

class Job(models.Model):
    title = models.CharField(max_length=550, blank=True)
    company = models.CharField(max_length=255, blank=True)
    image = models.ForeignKey(JobImage, on_delete=models.CASCADE, blank=True)
    location = models.CharField(max_length=150, blank=True)
    description = models.TextField()
    education_experience = models.CharField(max_length=255, blank=True)
    apply_link = models.URLField()
    vacancy = models.CharField(max_length=255, blank=True)
    employment_status = models.CharField(max_length=150, blank=True)
    salary = models.CharField(max_length=200, blank=True)
    application_deadline  = models.CharField(max_length=150, blank=True)
    responsibilities = models.TextField()
    other_benifits = models.TextField(blank=True)
    slug = models.SlugField(unique=True, blank=True)
    posted_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
    
    def get_absolute_url(self):
        return reverse('job_detail', kwargs={'pk': self.pk})
    

        