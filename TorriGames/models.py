from django.db import models

class Juego(models.Model):
    Nombre = models.CharField(max_length=50)
    Genero = models.CharField(max_length=30)
    Lanzamiento = models.IntegerField()
    Guia = models.TextField()

    def __str__(self):
        return self.Nombre