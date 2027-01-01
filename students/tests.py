from io import BytesIO

from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from django.core.files.uploadedfile import SimpleUploadedFile

from PIL import Image

from rest_framework.test import APIClient
from rest_framework import status

from .models import Student
from .forms import StudentForm


def make_test_image():
    """Create a valid in-memory PNG image for upload tests."""
    image = Image.new("RGB", (1, 1), color="red")
    buffer = BytesIO()
    image.save(buffer, format="PNG")
    buffer.seek(0)

    return SimpleUploadedFile(
        "test.png",
        buffer.read(),
        content_type="image/png",
    )


class StudentModelTests(TestCase):

    def test_student_creation(self):
        student = Student.objects.create(
            name="Rahim Ahmed",
            email="rahim@example.com",
            phone_number="01712345678",
            age=21,
            department="Computer Science",
        )

        self.assertEqual(student.name, "Rahim Ahmed")
        self.assertEqual(str(student), "Rahim Ahmed")

    def test_student_ordering_by_name(self):
        Student.objects.create(
            name="Zahid",
            email="zahid@example.com",
            phone_number="01712345678",
            age=22,
            department="Python",
        )

        Student.objects.create(
            name="Abir",
            email="abir@example.com",
            phone_number="01812345678",
            age=20,
            department="Django",
        )

        students = list(Student.objects.all())

        self.assertEqual(students[0].name, "Abir")
        self.assertEqual(students[1].name, "Zahid")

    def test_age_validation(self):
        student = Student(
            name="Test Student",
            email="test@example.com",
            phone_number="01712345678",
            age=0,
            department="Python",
        )

        with self.assertRaises(ValidationError):
            student.full_clean()


class StudentFormTests(TestCase):

    def setUp(self):
        self.valid_data = {
            "name": "  Rahim Ahmed  ",
            "email": "  RAHIM@EXAMPLE.COM  ",
            "phone_number": "01712345678",
            "age": 21,
            "department": "  Computer Science  ",
        }

    def test_valid_student_form(self):
        form = StudentForm(data=self.valid_data)

        self.assertTrue(form.is_valid(), form.errors)

    def test_form_normalizes_name_email_and_department(self):
        form = StudentForm(data=self.valid_data)

        self.assertTrue(form.is_valid(), form.errors)

        self.assertEqual(form.cleaned_data["name"], "Rahim Ahmed")
        self.assertEqual(
            form.cleaned_data["email"],
            "rahim@example.com",
        )
        self.assertEqual(
            form.cleaned_data["department"],
            "Computer Science",
        )

    def test_invalid_phone_number(self):
        data = self.valid_data.copy()
        data["phone_number"] = "invalid-phone"

        form = StudentForm(data=data)

        self.assertFalse(form.is_valid())
        self.assertIn("phone_number", form.errors)

    def test_duplicate_email_is_rejected(self):
        Student.objects.create(
            name="Existing Student",
            email="rahim@example.com",
            phone_number="01712345678",
            age=20,
            department="Python",
        )

        form = StudentForm(data=self.valid_data)

        self.assertFalse(form.is_valid())
        self.assertIn("email", form.errors)

    def test_valid_profile_picture(self):
        form = StudentForm(
            data=self.valid_data,
            files={"profile_picture": make_test_image()},
        )

        self.assertTrue(form.is_valid(), form.errors)


class StudentViewTests(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username="testuser",
            password="StrongTestPassword123!",
        )

        self.student = Student.objects.create(
            name="Rahim Ahmed",
            email="rahim@example.com",
            phone_number="01712345678",
            age=21,
            department="Computer Science",
        )

        self.client.force_login(self.user)

    def test_student_list_page(self):
        response = self.client.get(
            reverse("students:student_list")
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Rahim Ahmed")

    def test_student_detail_page(self):
        response = self.client.get(
            reverse(
                "students:student_detail",
                args=[self.student.pk],
            )
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Rahim Ahmed")

    def test_student_create(self):
        response = self.client.post(
            reverse("students:student_create"),
            {
                "name": "Karim Ahmed",
                "email": "karim@example.com",
                "phone_number": "01812345678",
                "age": 22,
                "department": "Python",
            },
        )

        self.assertRedirects(
            response,
            reverse("students:student_list"),
        )

        self.assertTrue(
            Student.objects.filter(
                email="karim@example.com"
            ).exists()
        )

    def test_student_update(self):
        response = self.client.post(
            reverse(
                "students:student_update",
                args=[self.student.pk],
            ),
            {
                "name": "Rahim Ahmed",
                "email": "rahim@example.com",
                "phone_number": "01712345678",
                "age": 23,
                "department": "Django",
            },
        )

        self.assertRedirects(
            response,
            reverse("students:student_list"),
        )

        self.student.refresh_from_db()

        self.assertEqual(self.student.age, 23)
        self.assertEqual(self.student.department, "Django")

    def test_student_delete(self):
        response = self.client.post(
            reverse(
                "students:student_delete",
                args=[self.student.pk],
            )
        )

        self.assertRedirects(
            response,
            reverse("students:student_list"),
        )

        self.assertFalse(
            Student.objects.filter(pk=self.student.pk).exists()
        )

    def test_student_pages_require_login(self):
        self.client.logout()

        urls = [
            reverse("students:student_list"),
            reverse("students:student_create"),
            reverse(
                "students:student_detail",
                args=[self.student.pk],
            ),
            reverse(
                "students:student_update",
                args=[self.student.pk],
            ),
            reverse(
                "students:student_delete",
                args=[self.student.pk],
            ),
        ]

        for url in urls:
            with self.subTest(url=url):
                response = self.client.get(url)

                self.assertRedirects(
                    response,
                    f"{reverse('login')}?next={url}",
                    fetch_redirect_response=False,
                )


class StudentAPITests(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username="apiuser",
            password="StrongTestPassword123!",
        )

        self.client = APIClient()
        self.client.force_authenticate(user=self.user)

        self.list_url = reverse("api-student-list")

        self.student = Student.objects.create(
            name="API Student",
            email="api@example.com",
            phone_number="01712345678",
            age=20,
            department="Python",
        )

        self.detail_url = reverse(
            "api-student-detail",
            args=[self.student.pk],
        )

    def test_api_get_student_list(self):
        response = self.client.get(self.list_url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]["name"], "API Student")

    def test_api_get_student_detail(self):
        response = self.client.get(self.detail_url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["email"], "api@example.com")

    def test_api_create_student(self):
        data = {
            "name": "New API Student",
            "email": "newapi@example.com",
            "phone_number": "01812345678",
            "age": 22,
            "department": "Django",
        }

        response = self.client.post(
            self.list_url,
            data,
            format="json",
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_201_CREATED,
        )

        self.assertTrue(
            Student.objects.filter(
                email="newapi@example.com"
            ).exists()
        )

    def test_api_update_student_with_put(self):
        data = {
            "name": "API Student Updated",
            "email": "api@example.com",
            "phone_number": "01712345678",
            "age": 23,
            "department": "Full Stack",
        }

        response = self.client.put(
            self.detail_url,
            data,
            format="json",
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)

        self.student.refresh_from_db()

        self.assertEqual(self.student.age, 23)
        self.assertEqual(self.student.department, "Full Stack")

    def test_api_partial_update_with_patch(self):
        response = self.client.patch(
            self.detail_url,
            {
                "age": 24,
                "department": "React",
            },
            format="json",
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)

        self.student.refresh_from_db()

        self.assertEqual(self.student.age, 24)
        self.assertEqual(self.student.name, "API Student")

    def test_api_delete_student(self):
        response = self.client.delete(self.detail_url)

        self.assertEqual(
            response.status_code,
            status.HTTP_204_NO_CONTENT,
        )

        self.assertFalse(
            Student.objects.filter(pk=self.student.pk).exists()
        )

    def test_api_rejects_invalid_phone_number(self):
        response = self.client.post(
            self.list_url,
            {
                "name": "Invalid Student",
                "email": "invalid@example.com",
                "phone_number": "invalid",
                "age": 20,
                "department": "Python",
            },
            format="json",
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_400_BAD_REQUEST,
        )

        self.assertIn("phone_number", response.data)

    def test_api_requires_authentication(self):
        self.client.force_authenticate(user=None)

        response = self.client.get(self.list_url)

        self.assertEqual(
            response.status_code,
            status.HTTP_403_FORBIDDEN,
        )
