from django.urls import path
from . import views

urlpatterns = [
    # Maps http://127.0.0.1:8000/ to the homepage
    path('', views.home_launcher, name='home'),

    # Maps http://127.0.0.1:8000/<code/ to the redirect view
    path('<str:code>/', views.redirect_launcher, name='redirect'),
]