from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.decorators import api_view
from . models import Studentmanagement
import json
from django.forms.models import model_to_dict
from . serilizers import data_detail
from rest_framework import generics

@api_view(['GET'])
def testing(request,*args,**kwargs) : 
    student = Studentmanagement
    Detail = student.objects.all().order_by("?").first()
    data = {}
    data['name'] = Detail.name
    data['age'] = Detail.age
    data['department'] = Detail.department
    data['gmail'] = Detail.gmail
    data['id'] = Detail.id
    return Response(data)

@api_view(['GET'])
def testing_model(request,*args,**kwargs) : 
    student = Studentmanagement
    Detail = student.objects.all().order_by("?").first()
    model_data = model_to_dict(Detail)
    return Response(model_data)

@api_view(['GET']) 
def model_serilizers(request,*args,**kwargs) : 
    student = Studentmanagement
    detail_data = student.objects.all().order_by('?').first()
    serilizers = data_detail(detail_data)
    return Response(serilizers.data)

class generics_view(generics.ListAPIView) : 
    queryset = Studentmanagement.objects.all()
    serializer_class = data_detail

class get_view_(generics.RetrieveAPIView) : 
    queryset = Studentmanagement.objects.all()
    serializer_class = data_detail

class update_view(generics.RetrieveAPIView,generics.UpdateAPIView) : 
    queryset = Studentmanagement.objects.all()
    serializer_class = data_detail


class create_view(generics.CreateAPIView) : 
    queryset = Studentmanagement.objects.all()
    serializer_class = data_detail

    def perform_create(self, serializer):
        depart = serializer.validated_data.get('department')

        if depart is None : 
            depart = 'arts and science'
            serializer.save(department=depart)

class delete_view(generics.RetrieveAPIView,generics.DestroyAPIView) : 
    queryset = Studentmanagement.objects.all()
    serializer_class = data_detail
