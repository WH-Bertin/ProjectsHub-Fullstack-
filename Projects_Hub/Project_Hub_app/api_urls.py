from django.urls import path,include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import (TokenObtainPairView,TokenRefreshView)
from . import api_views


router = DefaultRouter()
router.register("posts",api_views.F_projectsViewSet,basename ="posts")

urlpatterns ={
    path("",include(router.urls)),
    path("me",api_views.me ,name = "me"),
    path("token/",TokenObtainPairView.as_view() ,name="token"),
    path("token/refresh", TokenRefreshView.as_view(),name ="token_refresh"),
}