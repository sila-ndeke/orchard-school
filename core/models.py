from django.db import models
from django.contrib.auth.models import User


# =========================
# STUDENT
# =========================
class Student(models.Model):

    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    admission_number = models.CharField(max_length=50, unique=True)
    grade = models.CharField(max_length=50)
    parent_phone = models.CharField(max_length=20)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


# =========================
# PARENT
# =========================
class Parent(models.Model):

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    students = models.ManyToManyField(Student)
    phone = models.CharField(max_length=20)

    def __str__(self):
        return self.user.username


# =========================
# PAYMENT
# =========================
class Payment(models.Model):

    student = models.ForeignKey(Student, on_delete=models.CASCADE)

    amount = models.DecimalField(max_digits=10, decimal_places=2)
    method = models.CharField(max_length=50, default="Cash")
    reference = models.CharField(max_length=100, blank=True, null=True)

    date_paid = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student.first_name} - {self.amount}"


# =========================
# ATTENDANCE
# =========================
class Attendance(models.Model):

    STATUS_CHOICES = (
        ('Present', 'Present'),
        ('Absent', 'Absent'),
    )

    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    date = models.DateField(auto_now_add=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES)

    def __str__(self):
        return f"{self.student.first_name} - {self.status}"
