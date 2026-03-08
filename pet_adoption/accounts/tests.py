from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse

class AuthTests(TestCase):

    def test_login_success(self):
        User.objects.create_user(username="test@test.com", password="pass123")
        response = self.client.post(reverse("login"), {
            "email": "test@test.com",
            "password": "pass123"
        })
        self.assertEqual(response.status_code, 302)

