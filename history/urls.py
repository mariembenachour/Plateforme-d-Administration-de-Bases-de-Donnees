from django.urls import path
from . import views

urlpatterns = [
    path('', views.history, name='history'),  
    path('access-denied/', views.access_denied, name='access_denied'),  
]
