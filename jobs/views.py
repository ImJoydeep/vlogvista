from django.shortcuts import render
from jobs.models import Job, JobImage, Company_logo, TYPE_CHOICE
from django.views.generic import (
    ListView,
    DetailView,
)
from django.urls import reverse
from django.utils.text import slugify
from django.shortcuts import redirect
from django.db.models import Q


# Create your views here.
def joblistings(request):
   return render(request, 'jobs/job-listings.html', {})

def jobsingle(request):
   return render(request, 'jobs/job-single.html', {})

def terms_conditions(request):
   return render(request, 'terms_conditions.html', {})

def privacy(request):
   return render(request, 'privacy.html', {})


# class JobListView(ListView):
#     model = Job
#     template_name = "jobs/job-listings.html"
#     context_object_name = "jobs"
#     paginate_by = 4

#     def get_queryset(self):
#         qs = Job.objects.select_related("title")

#         # Only published jobs for public users
#         if not self.request.user.is_staff:
#             qs = qs.filter(status="published")

#         return qs.order_by("-created_at")

#     def get_context_data(self, **kwargs):
#         context = super().get_context_data(**kwargs)
#         context["title"] = "Job Listings"
#         return context

############# NEW CODE  #######################


def job_search(request):
    """Search form target: turns ?title=&location=&employment_type= into a clean URL."""
    title = slugify(request.GET.get("title", ""))
    location = slugify(request.GET.get("location", ""))
    emp_type = request.GET.get("employment_type", "").strip()

    if title and location:
        url = reverse("listings_title_location", args=[title, location])
    elif title:
        url = reverse("listings_title", args=[title])
    elif location:
        url = reverse("listings_location", args=[location])
    else:
        url = reverse("listings")

    if emp_type:
        url += f"?type={emp_type}"
    return redirect(url)

class JobListView(ListView):
    model = Job
    template_name = "index.html"
    context_object_name = "jobs"
    paginate_by = 2

    def _get_filters(self):
        """URL kwargs (e.g. /jobs/python/) first, then fall back to ?query params."""
        get = self.request.GET
        title = (self.kwargs.get("title", "").replace("-", " ") or get.get("title", "")).strip()
        location = (self.kwargs.get("location", "").replace("-", " ") or get.get("location", "")).strip()
        employment_type = (self.kwargs.get("employment_type", "")or get.get("employment_type", "")).strip()
        return title, location, employment_type

    def get_queryset(self):
        qs = Job.objects.select_related("company_logo", "image").order_by("-posted_date")
        title, location, employment_type = self._get_filters()

        if title:
            qs = qs.filter(Q(title__icontains=title) | Q(company__icontains=title))
        if location:
            qs = qs.filter(location__icontains=location)
        if employment_type:
            qs = qs.filter(employment_type=employment_type)
        return qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        title, location, employment_type = self._get_filters()

        params = self.request.GET.copy()
        params.pop("page", None)

        context.update({
            "query_string": params.urlencode(),
            "employment_types": TYPE_CHOICE,
            "title": title,
            "location": location,
            "selected_type": employment_type,
            "locations": (
                Job.objects.exclude(location="")
                .values_list("location", flat=True)
                .distinct()
                .order_by("location")
            ),
        })
        return context


class JobDetailView(DetailView):
    model = Job
    template_name = "jobs/job-single.html"
    context_object_name = "job"
    # uses the "slug" from the URL automatically

    def get_queryset(self):
        return Job.objects.select_related("company_logo", "image")
