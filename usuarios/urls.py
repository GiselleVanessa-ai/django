from django.urls import path 
from . import views 
from django.contrib import admin

urlpatterns = [ 
    path('saludar/', views.saludar, name='saludo'), 
    path('admin/', admin.site.urls),
    path('usuarios/', views.usuarios, name='usuarios'),
]