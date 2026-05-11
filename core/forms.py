from django import forms
from .models import Student

class StudentForm(forms.ModelForm):

    class Meta:
        model = Student

        fields = '__all__'

        widgets = {

            'first_name': forms.TextInput(attrs={
                'class':'form-control'
            }),

            'last_name': forms.TextInput(attrs={
                'class':'form-control'
            }),

            'admission_number': forms.TextInput(attrs={
                'class':'form-control'
            }),

            'grade': forms.TextInput(attrs={
                'class':'form-control'
            }),

            'parent_name': forms.TextInput(attrs={
                'class':'form-control'
            }),

            'parent_phone': forms.TextInput(attrs={
                'class':'form-control'
            }),

            'parent_email': forms.EmailInput(attrs={
                'class':'form-control'
            }),

            'gender': forms.Select(attrs={
                'class':'form-control'
            }),

        }
