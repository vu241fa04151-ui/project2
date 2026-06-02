from django.shortcuts import render
from .models import student
def homepage(request):
    students=student.objects.all()
    return render(request,"home.html",{"students":students})
def about(request):
    return render(request, 'about.html')
def contact(request):
    return render(request,'contact.html')
def services(request):
    return render(request,'services.html')
def studentcreate(request):
    if request.method=="POST":
        name=request.POST.get("name")
        rollno=request.POST.get("rollno")
        dept=request.POST.get("dept")
        age=request.POST.get("age")
        print(name)
        print(rollno)
        print(dept)
        print(age)
        s=student(name=name,rollno=rollno,dept=dept,age=age)
        s.save()
    return render(request,'studentcreate.html')
