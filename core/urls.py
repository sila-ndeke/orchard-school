from django.urls import path
from . import views

urlpatterns = [

    path('', views.dashboard),

    path('students/', views.students_list),
    path('add-student/', views.add_student),
    path('edit-student/<int:pk>/', views.edit_student),
    path('delete-student/<int:pk>/', views.delete_student),

    path('add-payment/', views.add_payment),

    path('attendance/', views.attendance_page),

    path('receipt/<int:pk>/', views.generate_receipt),

    path('parent-login/', views.parent_login),
    path('parent-dashboard/', views.parent_dashboard),

]
