from django.shortcuts import render
from myapp.models import *
from myapp.serializers import *
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework.views import APIView
# Create your views here.

# using with function

@api_view(['GET'])
def get_student(request,id):
    stu = Stud.objects.all()
    ser = Studentser(stu,many=True)
    return Response({"data":ser.data})

@api_view(['POST'])
def post_student(request):
    ser =Studentser(data=request.data)
    if ser.is_valid():
        ser.save()
        return Response({"data":ser.data,"message":"data successfully inserted"})
    else:
        return Response({"errors":ser.errors,"message":"somthing went wrong"})


@api_view(['PUT'])
def put_student(request,id):
    stu = Stud.objects.get(id=id)
    ser = Studentser(stu,request.data,partial=True)
    if ser.is_valid():
        ser.save()
        return Response({"data":ser.data,"message":"data successfully update"})
    else:
        return Response({"errors":ser.errors,"message":"Somthing went wrong"})
    

@api_view(['DELETE'])
def delete_student(request,id):
    stu = Stud.objects.get(id=id)
    stu.delete()
    return Response({"message":"data deleted successfully"})