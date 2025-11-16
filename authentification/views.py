from django.shortcuts import render, redirect
from .models import Login

def authentification(request):
    if request.method == 'POST':
        username = request.POST.get('user')
        mp = request.POST.get('mp')
        system = request.POST.get('system')  

        if username and mp and system:
            user = Login(username=username, password=mp)  
            user.save()  
            request.session['username'] = username

            if system == 'MYSQL':
                return redirect('sysmysql')  
            elif system == 'SQL':
                return redirect('sysql')  
        else:
          
            error_message = "Veuillez remplir tous les champs."
            return render(request, 'authentification/authentification.html', {'error_message': error_message})

    return render(request, 'authentification/authentification.html')
