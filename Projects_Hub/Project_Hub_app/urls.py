from django.urls import path 
from .views import index,login,register,student_home,user_posts,post_detail,post_create


urlpatterns = [
    path('', index ,name = 'index'),
    path('register/', register , name='register'),
    path('student/', student_home , name = 'student_home'),
    path('innovators/<int:innovators_id>/posts',user_posts , name='user_posts'),
    path('posts/<int:pk>',post_detail , name ='post_detail'),
    path('posts/new/',post_create, name ='post_create'),

    
]