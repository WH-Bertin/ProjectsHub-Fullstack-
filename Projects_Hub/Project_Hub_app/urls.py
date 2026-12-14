from django.urls import path 
from .views import index,login
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', index ,name = 'index'),
    path('login/', auth_views.LoginView.as_view(
        template_name = "login/login.html",
        redirect_autheticated_user= True 
    ) ,name='login'),
    path('logout',auth_views.LogoutView.as_view(),name='logout')
    
]