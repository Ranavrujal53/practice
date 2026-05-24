from django.shortcuts import render
from class_based.models import *
from class_based.serializer import *
from rest_framework.response import Response
from rest_framework.views import APIView
# Create your views here.

class empview(APIView):
    def get(self,request,id):
        emp = Emp.objects.all()
        ser = Empser(emp,many=True,partial=True)
        return Response({"data":ser.data})
    
    def post(self,request):
        ser = Empser(data=request.data)
        if ser.is_valid():
            ser.save()
            return Response({"data":ser.data,"message":"data successfully inserted"})
        else:
            return Response({"errors":ser.errors,"message":"Somthing went wrong"})
        
class empupdate(APIView):
    def put(self,request,id):
        emp = Emp.objects.get(id=id)
        ser = Empser(emp,data=request.data,partial=True)
        if ser.is_valid():
            ser.save()
            return Response({"data":ser.data,"message":"Data successfully update"})
        else:
            return Response({"errors":ser.errors,"message":"somthinf went wrong"})
        

    def delete(self,request,id):
        emp = Emp.objects.get(id=id)
        emp.delete()
        return Response({"message":"data successfully deleted"})

