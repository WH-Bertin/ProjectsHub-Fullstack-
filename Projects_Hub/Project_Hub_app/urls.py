from django.urls import path 
from .views import index,login,post_update,register,student_home,user_posts,post_detail,post_create,post_delete,investor_home


urlpatterns = [
    path('', index ,name = 'index'),
    path('register/', register , name='register'),
    path('student/', student_home , name = 'student_home'),
    path('innovators/<int:innovators_id>/posts',user_posts , name='user_posts'),
    path('posts/<int:pk>',post_detail , name ='post_detail'),
    path('posts/new/',post_create, name ='post_create'),
    path('posts/<int:pk>/edit/',post_update ,name='post_update'),
    path('posts/<int:pk>/delete/',post_delete ,name='post_delete'),
    path('investor/', investor_home ,name ='investor_home'),

    
]