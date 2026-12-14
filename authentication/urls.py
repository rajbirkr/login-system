from django.urls import path
from . import views

urlpatterns = [
   path('',views.home,name="home"),
   path('signup/', views.signup,name="signup"),
   path('signin/', views.signin,name="signin"),
   path('signout/', views.signout,name="signout"),
   path('welcome/<str:name>/', views.welcome,name="welcome"),

   path('api/v1/register', views.RegisterAPI.as_view()),
]