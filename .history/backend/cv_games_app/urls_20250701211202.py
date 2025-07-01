from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('auth/signup/', views.signup, name='signup'),
    path('auth/login/', views.signin, name='login'),
    path('auth/logout/', views.signout, name='logout'),
]