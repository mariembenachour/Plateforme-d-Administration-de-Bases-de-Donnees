from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required, user_passes_test
from .models import History

def is_admin(user):
    return user.is_authenticated and user.is_superuser

@login_required(login_url='/admin/login/') 
@user_passes_test(is_admin, login_url='/access-denied/')   
def history(request):
    return render(request, 'history/history.html', {
        'history': History.objects.all()
    })
def access_denied(request):
    return render(request, 'access/access_denied.html')