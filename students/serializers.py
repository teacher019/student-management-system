import re

from rest_framework import serializers
from .models import Student


class StudentSerializer(serializers.ModelSerializer):

    class Meta:
        model = Student
        fields = [
            "id",
            "name",
            "email",
            "phone_number",
            "age",
            "department",
            "profile_picture",
        ]
        read_only_fields = ["id"]

    def validate_name(self, value):
        value = value.strip()

        if not value:
            raise serializers.ValidationError(
                "Student name is required."
            )

        return value

    def validate_email(self, value):
        return value.strip().lower()

    def validate_phone_number(self, value):
        value = value.strip()

        if not re.fullmatch(r"[0-9+()\-\s]{7,20}", value):
            raise serializers.ValidationError(
                "Enter a valid phone number."
            )

        digit_count = sum(character.isdigit() for character in value)

        if not 7 <= digit_count <= 15:
            raise serializers.ValidationError(
                "Phone number must contain 7 to 15 digits."
            )

        return value

    def validate_department(self, value):
        value = value.strip()

        if not value:
            raise serializers.ValidationError(
                "Department is required."
            )

        return value

    def validate_profile_picture(self, picture):
        if picture and picture.size > 5 * 1024 * 1024:
            raise serializers.ValidationError(
                "Profile picture must not exceed 5 MB."
            )

        return picture
