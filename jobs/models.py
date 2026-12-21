from django.db import models
from django.urls import reverse
from django.utils.text import slugify

# Create your models here.
TYPE_CHOICE = (
    ("full-time", "Full-Time"),
    ("part-time", "Part-Time"),
    ("contractual", "Contractual"),
    )


class JobImage(models.Model):
    name = models.CharField(max_length=150)
    image = models.ImageField(upload_to='Joblibrary/')

    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name_plural = "Job Image Library"

class Company_logo(models.Model):
    name = models.CharField(max_length=150)
    image = models.ImageField(upload_to='Company_logo/')

    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name_plural = "Company Logo Library"


class Job(models.Model):
    title = models.CharField(max_length=550, blank=True)
    company = models.CharField(max_length=255, blank=True)
    image = models.ForeignKey(JobImage, on_delete=models.CASCADE, blank=True)
    company_logo = models.ForeignKey(Company_logo, on_delete=models.CASCADE,null=True, blank=True)
    image_alt = models.CharField(max_length=255, blank=True)
    location = models.CharField(max_length=150, blank=True)
    description = models.TextField()
    education = models.CharField(max_length=90, blank=True)
    experience = models.CharField(max_length=90, blank=True)
    apply_link = models.URLField()
    vacancy = models.CharField(max_length=255, blank=True)
    employment_type = models.CharField(max_length=90, choices=TYPE_CHOICE, default = "full-time")
    salary = models.CharField(max_length=200, blank=True)
    responsibilities = models.TextField()
    other_benifits = models.TextField(blank=True)
    slug = models.SlugField(max_length=255, unique=True, blank=True)
    application_deadline  = models.CharField(max_length=150, default = "-")
    posted_date = models.DateTimeField(auto_now_add=True)


    def save(self, *args, **kwargs):
        if not self.slug:  # only set once, so URLs never change when you edit a title
            base = slugify(f"{self.title} {self.company} {self.location}")[:240]
            slug, n = base, 2
            while Job.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f"{base}-{n}"
                n += 1
            self.slug = slug
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title
    
    def get_absolute_url(self):
        return reverse("job_detail", kwargs={"slug": self.slug})


    # def get_absolute_url(self):
    #     return reverse('job_detail', kwargs={'pk': self.pk})

        