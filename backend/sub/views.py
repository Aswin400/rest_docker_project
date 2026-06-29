from django.shortcuts import render
from rest_framework.response import Response


def testing(request,*args,**kwargs) : 
    return Response('testing the home page') 
