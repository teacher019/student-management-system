import re

from django import forms
from .models import Student


class StudentForm(forms.ModelForm):

    class Meta:
        model = Student
        fields = [
            "name",
            "email",
            "phone_number",
            "age",
            "department",
            "profile_picture",
        ]

        widgets = {
            "name": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Enter student name",
            }),
            "email": forms.EmailInput(attrs={
                "class": "form-control",
                "placeholder": "Enter email address",
            }),
            "phone_number": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Enter phone number",
            }),
            "age": forms.NumberInput(attrs={
                "class": "form-control",
                "min": 1,
                "max": 120,
            }),
            "department": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Enter department",
            }),
            "profile_picture": forms.ClearableFileInput(attrs={
                "class": "form-control",
                "accept": "image/*",
            }),
        }

    def clean_name(self):
        name = self.cleaned_data["name"].strip()

        if not name:
            raise forms.ValidationError("Student name is required.")

        return name

    def clean_email(self):
        return self.cleaned_data["email"].strip().lower()

    def clean_phone_number(self):
        phone = self.cleaned_data["phone_number"].strip()

        if not re.fullmatch(r"[0-9+()\-\s]{7,20}", phone):
            raise forms.ValidationError(
                "Enter a valid phone number."
            )

        digit_count = sum(character.isdigit() for character in phone)

        if not 7 <= digit_count <= 15:
            raise forms.ValidationError(
                "Phone number must contain 7 to 15 digits."
            )

        return phone

    def clean_department(self):
        department = self.cleaned_data["department"].strip()

        if not department:
            raise forms.ValidationError("Department is required.")

        return department

    def clean_profile_picture(self):
        picture = self.cleaned_data.get("profile_picture")

        if picture and picture.size > 5 * 1024 * 1024:
            raise forms.ValidationError(
                "Profile picture must not exceed 5 MB."
            )

        return picture
