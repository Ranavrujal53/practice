from django.shortcuts import render,redirect
from myapp.models import *
from django.contrib import messages
import os
# Create your views here.


#inserted data funtion 
def add(request):
    all = Emp.objects.all()
    if request.method == "POST":
        data = request.POST
        name = data.get("name")
        email = data.get("email")
        age = data.get("age")
        dept = data.get("dept")
        image = request.FILES.get("file")

        Emp.objects.create(name=name,email=email,age=age,dept=dept,image=image)

        messages.success(request,"emp data insert successfully")
        
        return redirect("add")

    return render(request,"index.html",{"emps":all})


#delete data function
def delete(request):
    dele = request.GET['dele']
    em = Emp.objects.get(id=dele)
    os.remove(em.image.path)
    em.delete()
    return redirect("add")


#update data function
def update(request):
    u = Emp.objects.all()
    if request.method =="POST":
        data = request.POST
        id = data.get("id")
        name = data.get("name")
        email = data.get("email")
        age = data.get("age")
        dept = data.get("dept")
        image = request.FILES.get("file")
        

        em = Emp.objects.get(id=id)
        em.name = name
        em.email = email
        em.age = age
        em.dept = dept
        if request.FILES:
            image = request.FILES.get("file")
            os.remove(em.image.path)
            em.image = image
        em.save()

        messages.success(request, "Employee data updated successfully")
        return redirect("add")
    
    uid = request.GET['uid']
    em = Emp.objects.get(id=uid)
    return render(request,"index.html",{"emp":em,"emps":u})