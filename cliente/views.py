from django.shortcuts import render
from django.http import HttpResponse, JsonResponse

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .models import Cliente
from .serializers import ClienteSerializer

import json

# Create your views here.
@api_view(['GET'])
def getClientes(request):
    if request.method == 'GET':
        clientes = Cliente.objects.all()  # get all objects from the model (it returns a queryset)

        serializer = ClienteSerializer(clientes, many=True)  # serialize the queryset to json (Has a many parameter because it's a queryset)
        return Response(serializer.data)   # return the json(serialized data) data
    
    return Response(status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET', 'PUT'])
def get_by_id(request, id):

    try:
        id = Cliente.objects.get(id=id)
    except:
        return Response(status=status.HTTP_404_NOT_FOUND)
    
    if request.method == 'GET':

        serializer = ClienteSerializer(id)  # serialize the object to json (Has a many parameter because it's a queryset)
        return Response(serializer.data)   # return the json(serialized data) data
    
    if request.method == 'PUT':
        serializer = ClienteSerializer(id, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
    
        return Response(status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET','POST', 'PUT', 'DELETE'])
def client_manager(request):
    if request.method == 'GET':
        cliente_id = request.GET.get('id')
        if cliente_id:
            try:
                cliente = Cliente.objects.get(id=cliente_id)
            except Cliente.DoesNotExist:
                return Response(status=status.HTTP_404_NOT_FOUND)
            
            serializer = ClienteSerializer(cliente)
            return Response(serializer.data)
        else:
            return Response(status=status.HTTP_400_BAD_REQUEST)

    if request.method == 'POST':
        new_client = request.data
        serializer = ClienteSerializer(data=new_client)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    if request.method == 'PUT':
        cliente_id = request.data['id']
        update_client = Cliente.objects.get(id=cliente_id)
        serializer = ClienteSerializer(update_client, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    if request.method == 'DELETE':      
        try:
            delete_client = Cliente.objects.get(id=request.data['id'])
            delete_client.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        except:
            return Response(status=status.HTTP_400_BAD_REQUEST)


# def databaseEmDjango():

#     # funcões de manipulação de dados
#     data = Cliente.objects.get(id=1)  # retorna um objeto
#     data = Cliente.objects.all()  # retorna um queryset
#     data = Cliente.objects.filter(nome='José')  # retorna um queryset
#     data = Cliente.objects.exclude(nome='José')  # retorna um queryset
#     data.save()  # salva um objeto
#     data.delete()  # deleta um objeto


   
