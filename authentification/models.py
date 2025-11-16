from django.db import models

class Login(models.Model):
    username = models.CharField(max_length=255)
    password = models.CharField(max_length=255)  # Ne pas stocker en clair, utilise le hachage.
