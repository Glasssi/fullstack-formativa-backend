from django.db import models

# Create your models here.

class Tarea(models.Model):
    nombre = models.CharField(max_length=150)
    descripcion = models.TextField()
    estado = models.BooleanField(default=False)
    
    def __str__(self):
        return self.nombre
    
class Alumno(models.Model):
    rut = models.CharField(primary_key=True, max_length=150)
    nombre_completo = models.CharField(max_length=150)
    tarea = models.ManyToManyField(Tarea, blank=True)
    
    def __str__(self):
        return self.nombre_completo
    