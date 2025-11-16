from django.db import models


class Compte(models.Model):
    id = models.AutoField(primary_key=True)  
    guid = models.UUIDField( null=True, blank=True) 
    code_delegation = models.IntegerField()
    code_localite = models.IntegerField()
    code_gouvernorat = models.IntegerField(null=True, blank=True)
    code_client = models.CharField(max_length=50, null=True, blank=True)
    email = models.EmailField(max_length=255, null=True, blank=True)
    mdp = models.CharField(max_length=255, null=True, blank=True)
    type_compte = models.CharField(max_length=10, null=True, blank=True)
    code_postal = models.CharField(max_length=10, null=True, blank=True)
    tel_fixe = models.CharField(max_length=50, null=True, blank=True)
    Origine = models.IntegerField(default=1, null=True, blank=True)
    typeOperation = models.IntegerField(default=1, null=True, blank=True)
    etat = models.IntegerField(default=1, null=True, blank=True)
    dateInsertion = models.DateTimeField(auto_now_add=True)  # Date d'insertion
    dateSynchronisation = models.DateTimeField(null=True, blank=True)
    ModifiedOn = models.DateTimeField(null=True, blank=True)
    Rue = models.CharField(max_length=1000, null=True, blank=True)
    Ville = models.CharField(max_length=255, null=True, blank=True)
    num_carte_fidelite = models.CharField(max_length=40, null=True, blank=True)
    etat_carte_fidelite = models.IntegerField(default=0, null=True, blank=True)

   