from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect
from creator import views as character_views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('creator/', include('creator.urls')),
    path('', lambda request: redirect('create_character')),
    path('register/', character_views.register, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='creator/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(template_name='creator/logout.html'), name='logout'),
]