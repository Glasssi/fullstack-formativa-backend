from wsgiref import validate
from rest_framework import serializers
from .models import Alumno,Tarea

        
class TareaSerializer(serializers.ModelSerializer):
    class Meta:
        model =Tarea
        fields = '__all__'

class AlumnoSerializer(serializers.ModelSerializer):
    tarea = TareaSerializer(many=True)
    class Meta:
        model = Alumno
        fields = '__all__'


class AlumnoWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Alumno
        fields = '__all__'
    
    def create(self,validated_data):
        tareas = validated_data.pop('tarea',[])
        alumno =Alumno.objects.create(**validated_data)
        alumno.tarea.set(tareas)
        return alumno
    
    def update(self,instance,validated_data):
        tareas = validated_data.pop('tarea',[])
        for attr, value in validated_data.items():
            setattr(instance,attr,value)
            instance.save()
        if tareas:
            instance.tarea.set(tareas)
        return instance