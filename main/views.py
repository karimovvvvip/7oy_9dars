from django.shortcuts import render, get_object_or_404
from .models import Course, Student


def index(request):
    courses = Course.objects.all()
    students = Student.objects.all()

    context = {
        'courses':courses,
        'students': students
    }

    return render(request, 'index.html', context)

def course_students(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    students = Student.objects.filter(course=course)

    context = {
        'course':course,
        'students': students
    }

    return render(request,'course_students.html' ,context)

def student_detail(request, student_id ):
    student = get_object_or_404(Student, id=student_id)

    context = {
        'student': student,
    }

    return render(request, 'detail.html', context)
