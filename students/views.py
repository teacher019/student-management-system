
from django.shortcuts import render, redirect, get_object_or_404
from .models import Student


def student_list(request):
    students = Student.objects.all().order_by('id')
    return render(request, 'students/student_list.html', {
        'students': students
    })


def student_create(request):
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        age = request.POST.get('age', '').strip()
        department = request.POST.get('department', '').strip()

        if name and email and age and department:
            Student.objects.create(
                name=name,
                email=email,
                age=age,
                department=department
            )
            return redirect('student_list')

    return render(request, 'students/student_form.html')


def student_update(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        age = request.POST.get('age', '').strip()
        department = request.POST.get('department', '').strip()

        if name and email and age and department:
            student.name = name
            student.email = email
            student.age = age
            student.department = department
            student.save()

            return redirect('student_list')

    return render(request, 'students/student_form.html', {
        'student': student
    })

def student_delete(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':
        student.delete()
        return redirect('student_list')

    return render(request, 'students/student_confirm_delete.html', {
        'student': student
    })
