from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User


class RegistrationTests(TestCase):

    def setUp(self):
        self.register_url = reverse("register")

    def valid_registration_data(self):
        return {
            "username": "newuser",
            "email": "newuser@example.com",
            "password1": "StrongTestPassword123!",
            "password2": "StrongTestPassword123!",
        }

    def test_registration_page_loads(self):
        response = self.client.get(self.register_url)
        self.assertEqual(response.status_code, 200)
        self.assertIn("form", response.context)

    def test_valid_user_registration(self):
        response = self.client.post(
            self.register_url,
            self.valid_registration_data(),
        )

        self.assertRedirects(response, reverse("login"))
        self.assertTrue(User.objects.filter(username="newuser").exists())

        user = User.objects.get(username="newuser")
        self.assertEqual(user.email, "newuser@example.com")

    def test_duplicate_email_is_rejected_case_insensitively(self):
        User.objects.create_user(
            username="existinguser",
            email="existing@example.com",
            password="StrongTestPassword123!",
        )

        data = self.valid_registration_data()
        data["email"] = "EXISTING@example.com"

        response = self.client.post(self.register_url, data)

        self.assertEqual(response.status_code, 200)
        self.assertFalse(User.objects.filter(username="newuser").exists())
        self.assertEqual(User.objects.filter(email__iexact="existing@example.com").count(), 1)

    def test_password_mismatch_is_rejected(self):
        data = self.valid_registration_data()
        data["password2"] = "DifferentPassword123!"

        response = self.client.post(self.register_url, data)

        self.assertEqual(response.status_code, 200)
        self.assertFalse(User.objects.filter(username="newuser").exists())

    def test_authenticated_user_cannot_register_again(self):
        user = User.objects.create_user(
            username="loggeduser",
            password="StrongTestPassword123!",
        )
        self.client.force_login(user)

        response = self.client.get(self.register_url)

        self.assertRedirects(response, reverse("students:student_list"))


class LoginLogoutTests(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username="testuser",
            email="testuser@example.com",
            password="StrongTestPassword123!",
        )

    def test_valid_login(self):
        response = self.client.post(
            reverse("login"),
            {
                "username": "testuser",
                "password": "StrongTestPassword123!",
            },
        )

        self.assertEqual(response.status_code, 302)
        self.assertIn("_auth_user_id", self.client.session)

    def test_invalid_login(self):
        response = self.client.post(
            reverse("login"),
            {
                "username": "testuser",
                "password": "WrongPassword123!",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertNotIn("_auth_user_id", self.client.session)

    def test_logout(self):
        self.client.force_login(self.user)

        response = self.client.post(reverse("logout"))

        self.assertEqual(response.status_code, 302)
        self.assertNotIn("_auth_user_id", self.client.session)
