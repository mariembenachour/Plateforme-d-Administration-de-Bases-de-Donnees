from django.db import models
from authentification.models import Login

class History(models.Model):
    username = models.CharField(max_length=50)  # Remplacez ForeignKey par CharField
    system = models.CharField(max_length=50)
    query = models.TextField()
    operation = models.CharField(max_length=50)
    timestamp = models.DateTimeField(auto_now_add=True)
