from django.urls import path
from . import views

urlpatterns = [
    path('', views.mysql_view, name='mysql'),  
]