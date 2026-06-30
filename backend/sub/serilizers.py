from rest_framework import serializers
from .models import Studentmanagement
student = Studentmanagement

class data_detail(serializers.ModelSerializer) : 
    class Meta : 
        model = student
        fields = ['id','name','age','department','gmail']
