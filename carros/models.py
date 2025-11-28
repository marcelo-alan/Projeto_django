from django.db import models

# Create your models here.

class Carro(models.Model):
    marca = models.CharField('Marca', max_length=50)
    modelo = models.CharField('Modelo', max_length=50)
    ano = models.PositiveIntegerField('ano')

    def __str__(self):
        return f"{self.marca} {self.modelo} ({self.ano})"