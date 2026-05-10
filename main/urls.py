from django.urls import path
from . import views
from .views import course_students, student_detail

app_name = 'main'

urlpatterns = [
    path('', views.index, name='index'),
    path('course/<int:course_id>/', course_students, name='course_students'),
    path('student/<int:student_id>/', student_detail, name='student_detail'),
]