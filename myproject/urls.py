"""
URL configuration for myproject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from myapp import views


urlpatterns = [
    path('admin/', admin.site.urls),
    
    path('',views.home),
    path('reg/',views.register,name='reg'),
    path('all_client/', views.all_client, name = 'all_client'),
    path('search_client/', views.search_client, name = 'search_client'),
    path('delete_client', views.delete_client, name = 'delete_client'),
    path('delete_client/<int:client_id>', views.delete_client, name = 'delete_client'), #stud_id from views.py using variable rules
    path('update_client', views.update_client, name='update_client'),
    path('update_client/<int:id>', views.update_client, name='update_client'), #id from views.py
    path('Client/Update', views.CLIENT_UPDATE, name='client_update'),
    
    
]