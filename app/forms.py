from app.models import Student
from django import forms


class AddStudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = '__all__'
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter student name'
            }),
            'dob': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date',
                'placeholder': 'Select date of birth'
            }),
            'mobileno': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter mobile number'
            }),
            'rollno': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter roll number'
            }),
            'course': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter course name'
            }),
            'standard': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter standard/class'
            }),
        }
        