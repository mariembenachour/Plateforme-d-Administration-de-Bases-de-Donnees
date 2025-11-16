from django.shortcuts import render
from authentification.models import Login
from history.models import History
from .models import Comptes
from django.db import connection

def mysql_view(request):
    query = '' 
    result = ''  

    if request.method == 'POST' and 'execute_mysql' in request.POST:
        table = 'mysqll_comptes'  
        column = request.POST.get('column') 
        operation = request.POST.get('operation')  
        where_field = request.POST.get('where')  
        where_condition = request.POST.get('where_condition')  
        new_value = request.POST.get('new') 
        username = request.session.get('username')
        user = Login.objects.filter(username=username).first()

        
   
        try:
            with connection.cursor() as cursor:
                if operation == "select":
                    query = f"SELECT {column} FROM {table}"
                    if where_field and where_condition: 
                        query += f" WHERE {where_field} = {where_condition}"
                        cursor.execute(query)
                    else:
                        cursor.execute(query)
                    result = cursor.fetchall()

                elif operation == "insert":
                    query = f"INSERT INTO {table} (code_compte, code_gouvernorat, code_client, email, mdp, type_compte, rue, ville,  localite, delegation, code_postal, tel_fixe, actif, date_ajout, date_modification, guid, type_operation, sms, image, num_carte_fidelite,etat_carte_fidelite, isweb, sla) VALUES ({new_value})"
                    cursor.execute(query)
                    result = "Insertion réussie !"

                elif operation == "update":
                    query = f"UPDATE {table} SET {column} ={new_value} WHERE {where_field} = {where_condition}"
                    cursor.execute(query)
                    result = "Mise à jour réussie !"

                elif operation == "delete":
                    query = f"DELETE FROM {table} WHERE {where_field} = {where_condition}"
                    cursor.execute(query)
                    result = "Suppression réussie !"

                History.objects.create(
                    username=user.username,
                    system="MYSQL",
                    query=query,
                    operation=operation
                )

        except Exception as e:
            result = f"Erreur : {str(e)}"

    return render(request, 'mysql/mysql.html', {
        'query': query,
        'result': result,
        'comptes': Comptes.objects.all(),
    })