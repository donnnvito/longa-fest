from django.db import models

# Create your models here.
class Vendedor(models.Model):
    nombre = models.CharField(max_length = 30)
    rut = models.CharField(max_length = 15)

    def toJSON(self):
        return {
            "nombre": self.nombre,
            "rut": self.rut
        }