from django.shortcuts import render

# Create your views here.
myfamily = {
  "child1" : {
    "name" : "Emil",
    "year" : 2004,
    "Education": {
          "10th": ['Math','Eng'],
          "12th": ['Physics','Math']
  }},
"child2" : {
    "name" : "Amit",
    "year" : 2007,
    "Education": {
          "10th": ['Math','Eng', 'History'],
          "12th": ['Physics','Math','English']
}}}
#Fetch Amits 10th and 13th  subjects
#([''Math','Eng', 'History'],None)
 
I =[1,2,3,4,5,6,7,8,9,0]
# O= [[1,2,3],[4,5,6],[7,8,9],[0]]

out_li = []
temp_li = []

for i in I:
    temp_li.append(i)
    if len(temp_li) >= 3:
        out_li.append(temp_li)
        temp_li = []

# print(out_li)

class A:
   def __init__(self):
    self.name = 'ABC'
class B:
   def __init__(self):
    self.name = 'CBA'
class C:
  def __init__(self):
    self.name = 'BCA'

class T(B,C,A):
     pass 
 
t = T()
print(t.name)


def homepage(request):
   return render(request, 'index.html', {})

def about(request):
   return render(request, 'about.html', {})

def contact(request):
   return render(request, 'contact.html', {})

def faq(request):
   return render(request, 'faq.html', {})

def gallery(request):
   return render(request, 'gallery.html', {})

def blog(request):
   return render(request, 'blog.html', {})

def blogsingle(request):
   return render(request, 'blog-single.html', {})


def login(request):
   return render(request, 'login.html', {})

def jobpost(request):
   return render(request, 'post-job.html', {})

def jobsingle(request):
   return render(request, 'job-single.html', {})


def joblistings(request):
   return render(request, 'job-listings.html', {})


def services(request):
   return render(request, 'services.html', {})

def servicesingle(request):
   return render(request, 'service-single.html', {})

def portfolio(request):
   return render(request, 'portfolio.html', {})

def portfoliosingle(request):
   return render(request, 'portfolio-single.html', {})

def testimonials(request):
   return render(request, 'testimonials.html', {})