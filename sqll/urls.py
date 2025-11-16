from django.urls import path
from . import views

urlpatterns = [
    path('', views.sql_view, name='sql'),  
]
