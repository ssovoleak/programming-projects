# accounts/urls.py
from django.urls import path
from . import views
from .views import register, login_view, home

urlpatterns = [
    path('', views.home, name='home'),
    path('login/', views.login_view, name='login'),
    path('register/', views.register, name='register'),
    path('logout/', views.user_logout, name='logout'),
    path('browse_pets/', views.browse_pets, name='browse_pets'),
    path("pets/<int:pk>/", views.pet_detail, name="pet_detail"),
]