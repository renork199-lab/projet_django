from django.db import models

# Creation de model
class Locataires(models.Model):
    nom = models.CharField(max_length=50)
    somme = models.DecimalField(max_digits=10,decimal_places=2)
    
    def __str__(self):
        return self.nom,self.somme
