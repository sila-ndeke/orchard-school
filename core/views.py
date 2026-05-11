from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout

from django.http import HttpResponse
from reportlab.pdfgen import canvas

from .models import Student, Parent, Payment, Attendance


# =========================
# DASHBOARD
# =========================
@login_required
def dashboard(request):

    students = Student.objects.all()

    return render(request, 'dashboard/index.html', {
        'students': students,
        'total_students': Student.objects.count(),
    })


# =========================
# STUDENTS
# =========================
@login_required
def students_list(request):

    return render(request, 'dashboard/students.html', {
        'students': Student.objects.all()
    })


# =========================
# ADD STUDENT
# =========================
@login_required
def add_student(request):

    if request.method == 'POST':

        Student.objects.create(
            first_name=request.POST.get('first_name'),
            last_name=request.POST.get('last_name'),
            admission_number=request.POST.get('admission_number'),
            grade=request.POST.get('grade'),
            parent_phone=request.POST.get('parent_phone'),
        )

        return redirect('/students/')

    return render(request, 'dashboard/add_student.html')


# =========================
# EDIT STUDENT
# =========================
@login_required
def edit_student(request, pk):

    student = get_object_or_404(Student, id=pk)

    if request.method == 'POST':

        student.first_name = request.POST.get('first_name')
        student.last_name = request.POST.get('last_name')
        student.admission_number = request.POST.get('admission_number')
        student.grade = request.POST.get('grade')
        student.parent_phone = request.POST.get('parent_phone')

        student.save()

        return redirect('/students/')

    return render(request, 'dashboard/add_student.html', {
        'student': student
    })


# =========================
# DELETE STUDENT
# =========================
@login_required
def delete_student(request, pk):

    student = get_object_or_404(Student, id=pk)

    if request.method == 'POST':
        student.delete()
        return redirect('/students/')

    return render(request, 'dashboard/delete_student.html', {
        'student': student
    })


# =========================
# PAYMENT
# =========================
@login_required
def add_payment(request):

    students = Student.objects.all()

    if request.method == 'POST':

        student = Student.objects.get(id=request.POST.get('student'))

        Payment.objects.create(
            student=student,
            amount=request.POST.get('amount'),
            method=request.POST.get('method'),
            reference=request.POST.get('reference'),
        )

        return redirect('/')

    return render(request, 'dashboard/add_payment.html', {
        'students': students
    })


# =========================
# ATTENDANCE
# =========================
@login_required
def attendance_page(request):

    students = Student.objects.all()

    if request.method == 'POST':

        for student in students:

            Attendance.objects.create(
                student=student,
                status=request.POST.get(f'student_{student.id}')
            )

        return redirect('/attendance/')

    return render(request, 'dashboard/attendance.html', {
        'students': students
    })


# =========================
# RECEIPT
# =========================
@login_required
def generate_receipt(request, pk):

    payment = get_object_or_404(Payment, id=pk)

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="receipt_{payment.id}.pdf"'

    p = canvas.Canvas(response)

    p.drawString(200, 800, "THE ORCHARD SCHOOL")
    p.drawString(100, 760, f"Receipt: {payment.id}")
    p.drawString(100, 740, f"Student: {payment.student.first_name}")
    p.drawString(100, 720, f"Amount: {payment.amount}")

    p.showPage()
    p.save()

    return response


# =========================
# PARENT LOGIN
# =========================
def parent_login(request):

    if request.method == 'POST':

        user = authenticate(
            request,
            username=request.POST.get('username'),
            password=request.POST.get('password')
        )

        if user:
            login(request, user)
            return redirect('/parent-dashboard/')

    return render(request, 'parent/login.html')


# =========================
# PARENT DASHBOARD
# =========================
@login_required
def parent_dashboard(request):

    parent = Parent.objects.get(user=request.user)

    students = parent.students.all()

    payments = Payment.objects.filter(student__in=students)
    attendance = Attendance.objects.filter(student__in=students)

    total_paid = sum(p.amount for p in payments)

    return render(request, 'parent/dashboard.html', {
        'students': students,
        'payments': payments,
        'attendance': attendance,
        'total_paid': total_paid
    })


# =========================
# LOGIN / LOGOUT
# =========================
def login_view(request):
    return render(request, 'auth/login.html')

def logout_view(request):
    logout(request)
    return redirect('/login/')
