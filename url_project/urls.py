from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),          # Routes http://127.0.0.1:8000/admin/
    path('', include('shortener.urls')),     # Routes http://127.0.0.1:8000/ (your homepage)
]