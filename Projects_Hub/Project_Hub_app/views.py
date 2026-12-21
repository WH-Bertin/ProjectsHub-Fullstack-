from django.shortcuts import render,redirect,get_object_or_404
from django.http import HttpResponse 
from django.template import loader 
from .models import F_projects,Innovators,Investors
from django.contrib.auth.models import User 
from django.db import transaction
from django.contrib.auth import login
from .forms import RegistrationForm,InnovatorsForm,InvestorsForm,PostForm
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied

# Create your views here.

def  index (request):
    #projects = F_projects.objects.all().values()
    projects = F_projects.objects.all().select_related("authorName__user")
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

#student home page 
@login_required
def student_home(request):
    try:
        innovator = request.user.innovator
    except Innovators.DoesNotExist:
        return redirect("index") 

    context = {
        "innovator":innovator ,
        "post_count": innovator.posts.count()
    }
    return render(request,"index/student_home.html" , context)


#post views logic 

def post_list(request):
    posts = F_projects.objects.select_related("authorName")
    context = {"posts":posts}
    return render(request,"admin/admin.html",context)

def user_posts(request,innovators_id):
    authorName = get_object_or_404(Innovators ,pk = innovators_id)
    posts = authorName.posts.all()
    context = {
        "authorName":authorName ,
        "posts":posts,
        "is_owner": request.user.is_authenticated and authorName.user_id == request.user.id ,
    }
    return render(request,"index/user_posts.html",context)

def post_detail(request, pk):
    post = get_object_or_404(F_projects.objects.select_related("authorName__user") ,pk = pk)
    context = {
        "post":post,
        "is_owner": request.user.is_authenticated and post.authorName.user_id == request.user.id ,
    }
    return render(request ,"index/post_detail.html",context)

@login_required
def post_create(request):
    #authorName = get_object_or_404(Innovators , pk = innovators_id)
    try:
        authorName = request.user.innovator
    except Innovators.DoesNotExist:
        return redirect("index")

    if request.method =="POST":
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.authorName = authorName
            post.avatar = authorName.user.username[:2].upper()
            post.save()
            return redirect("post_detail",pk =post.pk)
    else:
        form = PostForm()

    context ={
        "form":form ,
        "action": "write" ,
        "authorName":authorName
    }
    return render(request,"index/post_form.html",context)


def get_own_post(request,pk):
    post = get_object_or_404(F_projects ,pk =pk)
    if post.authorName.user_id != request.user.id :
        raise PermissionDenied
    return post


@login_required
def post_update(request,pk):
    post = get_own_post(request,pk)

    if request.method == "POST":
        form = PostForm(request.POST , instance=post)
        if form.is_valid():
            form.save()
            return redirect("post_detail",pk = post.pk)
    else:
        form = PostForm(instance=post)

    context ={
            "form":form ,
            "action":"Update",
            "authorName": post.authorName
        }
    return render(request,"index/post_form.html",context)

@login_required
def post_delete(request,pk):
    post = get_own_post(request,pk)

    if request.method =="POST":
        author_id = post.authorName.pk
        post.delete()
        return redirect("user_posts",innovators_id=author_id)

    context = {
        "post":post
    }
    return render(request,"index/post_delete.html",context)

#Investors views 

@login_required
def investor_home(request):
    try:
        investor = request.user.investor 
    except Investors.DoesNotExist:
        return redirect('index')

    context ={
        "investor":investor,
        "posts": F_projects.objects.all(),
        "post_count":F_projects.objects.all().count(),
    }
    return render(request,"index/investor_home.html",context)
