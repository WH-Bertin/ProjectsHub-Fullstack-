from django.shortcuts import render,redirect,get_object_or_404
from django.http import HttpResponse 
from django.template import loader 
from .models import F_projects,Innovators,Investors
from django.contrib.auth.models import User 
from django.db import transaction
from django.contrib.auth import login
from .forms import RegistrationForm,InnovatorsForm,InvestorsForm

# Create your views here.

def  index (request):
    projects = F_projects.objects.all().values()
    template = loader.get_template('index/index.html')
    context = {
        'projects': projects ,
    }
    return HttpResponse(template.render(context,request))

#def login(request):
  #  return render(request,'login/login.html')

def Users_list(request):
    users = User.objects.select_related("innovator","investor").order_by("username")
    context ={
        "users":users ,
    }
    return render(request, "admin/admin.html", context)


#create user and profile either innovator or investor 
def register(request):
    if request.method=="POST":
        user_form = RegistrationForm(request.POST)
        innovator_form = InnovatorsForm(request.POST ,prefix="innovator")
        investor_form = InvestorsForm(request.POST ,prefix="investor")

        if user_form.is_valid():
            role = user_form.cleaned_data["role"]
            profile_form = innovator_form if role == "innovator" else investor_form
            
            if profile_form.is_valid():
                with transaction.atomic():
                    user = user_form.save()
                    profile = profile_form.save(commit=False)
                    profile.user = user 
                    profile.save()
                    login(request,user)
                    return redirect("/")
    else:
        user_form = RegistrationForm()
        innovator_form = InnovatorsForm(prefix="innovator")
        investor_form = InvestorsForm(prefix="investor")

    context ={
        "user_form":user_form ,
        "innovator_form": innovator_form,
        "investor_form" :investor_form
    }
    return render(request , "login/register.html" , context)