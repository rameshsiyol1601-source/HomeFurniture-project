from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import authenticate, login, logout

from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login,logout


def login_view(request):
    context = {}
    if request.method == "POST":  # Fixed casing from "Post" to "POST"
        u = request.POST.get("uname")
        p = request.POST.get("pw")
        user = authenticate(username=u, password=p)
        if user is not None:
            login(request, user)
            return redirect('/furni/add/')
        else:
             context["error"] = "Invalid username or password."
    template_name = "AuthAPP/login.html"
    return render(request, template_name, context)


def register_view(request):
   form = UserCreationForm()
   if request.method == "POST":
       form = UserCreationForm(request.POST)
       if form.is_valid():
           form.save()
           return redirect("/login/")
   template_name = "AuthAPP/register.html"
   context = {'form':form}
   return render(request, template_name, context)

def logout_view(request):
    logout(request)
    return redirect("/furni/show/")

def home(request):
    return render(request,'HomeAPP/home.html')

def about(request):
    return render(request,'HomeAPP/about.html')
def contact(request):
    return render(request,'HomeAPP/contact.html')
def categories(request):
    return render(request,'HomeAPP/categories.html')
def services(request):
    return render(request,'HomeAPP/services.html')
def terms(request):
    return render(request,'HomeAPP/terms.html')

# Create your views here.
