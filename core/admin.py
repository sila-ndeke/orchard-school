from django.contrib import admin
from .models import Student, Parent, Payment, Attendance

admin.site.register(Student)
admin.site.register(Parent)
admin.site.register(Payment)
admin.site.register(Attendance)
