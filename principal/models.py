from django.db import models

tipo_org = (
    ('Fundacion', 'Fundación'),
    ('JDV', 'Junta de Vecinos'),
    ('CD', 'Club Deportivo'),
)

# Create your models here.
class orgso(models.Model):
    nombre = models.CharField(max_length=200)
    tipo = models.CharField(max_length=50, choices=tipo_org, default='Fundacion')
    direccion = models.CharField(max_length=200)
    nombre_Encargado = models.CharField(max_length=200)
    descripcion = models.TextField(null=True, blank=True)

    def __str__(self):
        return self.nombre
