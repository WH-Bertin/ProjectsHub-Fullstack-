from django.urls import path 
from .views import index,login,register,student_home


urlpatterns = [
    path('', index ,name = 'index'),
    path('register/', register , name='register'),
    path('student/', student_home , name = 'student_home')

    
]