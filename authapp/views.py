from django.shortcuts import render, HttpResponse, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.contrib.auth import login, logout, authenticate

# Create your views here.

def signup_view(request):
   if request.method=="POST":
       user=request.POST.get("username")
       email=request.POST.get("email")
       pass1=request.POST.get("password1")
       pass2=request.POST.get("password2")

       if pass1 !=pass2:
           return render(request, "register.html", {"msg": "Passwords do not match"})
       else:
            myuser=User.objects.create_user(user,email,pass1)
            myuser.save()
            return redirect('login')
       
            print(email,user,pass1,pass2)
   return render(request,'register.html')


def login_view(request):
    if request.method=="POST":
       user=request.POST.get("username")
       pass1=request.POST.get("password")
       myuser=authenticate(request,username=user, password=pass1)
       if myuser is not None:
           login(request, myuser)
           return redirect("home")
       else:
           return render(request,'login.html',{"msg": "Invalid username or password"})
    
    return render(request,"login.html")



def logout_view(request):
    logout(request)
    return redirect('login')
    


def home_view(request):
    return render(request,'home.html')
    