from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from userprofile.models import userProfile
# Create your views here.

def loginpage(request):
    return render(request, "login.html")

def signuppage(request):
    return render(request, "signup.html")

def signupurl(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        ful_nm = request.POST.get("f_name")
        last_nm = request.POST.get("l_name")
        passw = request.POST.get("password")

        user = User.objects.create_user(username = username, email = email, first_name = ful_nm, last_name = last_nm, password = passw)

        userProfile.objects.create(userr = user)

        messages.success(request, "Signup Done, Please Login to Continue..")

        return redirect("/auth/login")


def loginurl(request):
    if request.method == "POST":
        usern = request.POST.get("username")
        passw = request.POST.get("password")

        check = authenticate(username = usern, password = passw)

        if check:
            login(request, check)
            messages.success(request, "Login Sucessfully done..")

        else:
            messages.warning(request, "Please enter vaild credentials..")
        
        return redirect("/auth/login")
    
def logouturl(request):
    logout(request)
    return redirect("/auth/login")