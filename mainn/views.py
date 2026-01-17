from django.shortcuts import render
from userprofile.models import userPost, userProfile
from mainn.models import contactUs
from django.contrib import messages
# Create your views here.

def homepage(request):
    user_is = None
    total_post = None
    
    if request.user.is_authenticated:
        user_is = userProfile.objects.get(userr = request.user)
        total_post = userPost.objects.filter(user = request.user).count()

    feed = userPost.objects.filter(is_private = False).order_by("-id")

    return render(request, "home.html", {"feed" : feed, "user_is" : user_is, "total_post" : total_post})

def aboutpage(request):
    return render(request, "about.html")
 
def contactpage(request):
    if request.method == "POST":
        f_name = request.POST.get("full_name")
        emial = request.POST.get("email")
        msg = request.POST.get("msg")

        contactUs.objects.create(full_name = f_name, email = emial, message = msg)
        messages.success(request, 'Your message recived sucessfuly ! will contact you asap..!')

    return render(request, "contact.html")

def servicespage(request):
    return render(request, "services.html")

def onepost(request, x):
    post = userPost.objects.get(id = x)
    return render(request, "onepost.html", {"post" : post})