from django.shortcuts import render, redirect, get_object_or_404
from .models import Student

def student_list(request):
    students = Student.objects.all()
    return render(request, 'students/student_list.html', {'students': students})

def student_create(request):
    if request.method == 'POST':
        Student.objects.create(
            name=request.POST['name'],
            register_number=request.POST['register_number'],
            department=request.POST['department'],
            email=request.POST['email'],
            phone=request.POST['phone']
        )
        return redirect('student_list')
    return render(request, 'students/student_form.html')

def student_update(request, id):
    student = get_object_or_404(Student, id=id)
    if request.method == 'POST':
        student.name = request.POST['name']
        student.register_number = request.POST['register_number']
        student.department = request.POST['department']
        student.email = request.POST['email']
        student.phone = request.POST['phone']
        student.save()
        return redirect('student_list')
    return render(request, 'students/student_form.html', {'student': student})

def student_delete(request, id):
    student = get_object_or_404(Student, id=id)
    if request.method == 'POST':
        student.delete()
        return redirect('student_list')
    return render(request, 'students/student_confirm_delete.html', {'student': student})