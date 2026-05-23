from django.urls import path
from lome.views import new, get_students, home

urlpatterns = [
    path('', home, name='home'),
    path('students', get_students, name='get-students'), 
    path('new', new, name='create-new'),
]

# http://127.0.0.1:8000/api/lome/
# http://127.0.0.1:8000/api/lome/students
# http://127.0.0.1:8000/api/lome/new