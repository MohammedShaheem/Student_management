from django.shortcuts import render,HttpResponse,redirect
from django.http import HttpResponse, HttpResponseBadRequest
from django.views import View
from .models import Students
# Create your views here.

class Homeview(View):
    def get(self,request):
        data = Students.objects.all()
        return render(request,'home.html',{'data':data})
        
class AddStudent(View):
    def get(self,request):
        return render(request,'addstudent.html')
    
    def post(self,request):
            data = request.POST
       
            first_name = data.get('first_name').strip()
            last_name = data.get('last_name').strip()
            age = data.get('age').strip()
            roll_no = data.get('roll_no').strip()
            
            error = []
            if not first_name:
                error.append('first_name is required')
            if not first_name.isalpha():
                error.append("first_name wants to be only characters")
                
            if not last_name:
                error.append('last_name is required')
            if not last_name.isalpha():
                error.append("last_name wants to be only characters")
                
            if not age or not age.isdigit() or not int(age) > 0:
                error.append("age must be an positive number")
            
            if not roll_no or not roll_no.isdigit():
                error.append("roll number wants to be numeric")
            
            if error:
                return render(request, 'addstudent.html',{'error':error})
        
            Students.objects.create(
                first_name=first_name,
                last_name = last_name,
                age=int(age),
                roll_no=int(roll_no)
            )
            
            return redirect("Home")
     
            
            
class EditStudent(View):
    def get(self,request,id):
            student = Students.objects.get(id=id)
            return render(request,'editstudent.html',{'student':student})
    
    def post(self,request,id):
        student = Students.objects.get(id=id)
        data = request.POST
        first_name = data.get('first_name').strip()
        last_name = data.get('last_name').strip()
        age = data.get('age').strip()
        roll_no = data.get('roll_no').strip()
            
        error = []
        if not first_name:
            error.append('first_name is required')
        if not first_name.isalpha():
            error.append("first_name wants to be only characters")
        print(first_name)
        if not last_name:
            error.append('last_name is required')
        if not last_name.isalpha():
            error.append("last_name wants to be only characters")
                
        if not age or not age.isdigit() or not int(age) > 0:
            error.append("age must be an positive number")
            
        if not roll_no or not roll_no.isdigit():
            error.append("roll number wants to be numeric")
            
        if error:
            return render(request, 'editstudent.html',{'error':error,'student':student})
        
        student.first_name = first_name
        student.last_name =last_name
        student.age = int(age)
        student.roll_no = int(roll_no)
        student.save()
        
        return redirect("Home")
                
                
    
class Deletestudent(View):
    def post(self,request,id):
        student = Students.objects.get(id=id)
        student.delete()
        return redirect("Home")


    