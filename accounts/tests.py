from django.test import TestCase

# Create your tests here.
from django.test import TestCase

from .views import add_numbers
from rest_framework.test import APITestCase

from .serializers import UserRegistrationSerializer
from rest_framework.test import APITestCase
from unittest.mock import Mock
from .views import get_payment_status
from unittest.mock import patch
from .views import get_user_data
from django.contrib.auth.models import User
from rest_framework.test import APITestCase
from rest_framework_simplejwt.tokens import RefreshToken

class HelloAPIViewTest(APITestCase):

    def test_hello_api(self):
        response = self.client.get("/oauth/hello/")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["message"], "Hello from API")


class AddNumbersTest(TestCase):

    def test_add_numbers(self):
        result = add_numbers(10, 20)

        self.assertEqual(result, 30)
  

    def test_add_zero(self):
        result = add_numbers(10, 0)
        self.assertEqual(result, 10)


    def test_add_negative_number(self):
        result = add_numbers(10, -5)
        self.assertEqual(result, 5)
#class UserRegistrationSerializerTest(APITestCase):

    #def test_valid_user_data(self):
       # data = {
       #     "username": "venki",
           # "email": "venki@example.com",
           # "password": "123456789"
       # }
       # serializer = UserRegistrationSerializer(data=data)
       # self.assertTrue(serializer.is_valid())
class UserRegistrationSerializerTest(APITestCase):

    def setUp(self):
        self.data = {
            "username": "venki",
            "email": "venki@example.com",
            "password": "123456789"
        }

    def test_valid_user_data(self):
        serializer = UserRegistrationSerializer(data=self.data)

        self.assertTrue(serializer.is_valid())

    def test_username_exists(self):
        serializer = UserRegistrationSerializer(data=self.data)

        self.assertEqual(serializer.initial_data["username"], "venki")
class PaymentServiceTest(TestCase):

    def test_payment_success(self):
        mock_payment_service = Mock()

        mock_payment_service.check_payment.return_value = "success"

        result = get_payment_status(mock_payment_service)

        self.assertEqual(result, "success")
        mock_payment_service.check_payment.assert_called_once()
class UserDataTest(TestCase):

    @patch("accounts.views.fetch_user_from_api")
    def test_get_user_data(self, mock_fetch):
        mock_fetch.return_value = {
            "name": "Test User",
            "email": "test@example.com"
        }

        result = get_user_data()

        self.assertEqual(result["name"], "Test User")
        self.assertEqual(result["email"], "test@example.com")

        mock_fetch.assert_called_once()
class ProfileAPIViewTest(APITestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username="testuser",
            password="password123"
        )

    def test_authenticated_user_can_access_profile(self):
        self.client.force_authenticate(user=self.user)

        response = self.client.get("/oauth/profile/")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["username"], "testuser")
    def test_unauthenticated_user_cannot_access_profile(self):
        response = self.client.get("/oauth/profile/")
        self.assertEqual(response.status_code, 401)
class UserRegistrationIntegrationTest(APITestCase):

    def test_user_registration(self):
        data = {
            "username": "integrationuser",
            "email": "integration@example.com",
            "password": "password123"
        }

        response = self.client.post(
            "/oauth/register/",
            data,
            format="json"
        )

        self.assertEqual(response.status_code, 201)

        self.assertEqual(
            response.data["username"],
            "integrationuser"
        )

        self.assertTrue(
            User.objects.filter(
                username="integrationuser"
            ).exists()
        )
    def test_user_registration_invalid_email(self):
        data = {
        "username": "invaliduser",
        "email": "not-an-email",
        "password": "password123"
    }
        response = self.client.post(
        "/oauth/register/",
        data,
        format="json"
    )
        self.assertEqual(response.status_code, 400)
        self.assertFalse(
        User.objects.filter(
            username="invaliduser"
        ).exists()
    )
class UserListIntegrationTest(APITestCase):

    def setUp(self):
        User.objects.create_user(
            username="user1",
            email="user1@example.com",
            password="password123"
        )

        User.objects.create_user(
            username="user2",
            email="user2@example.com",
            password="password123"
        )

    def test_user_list(self):
        response = self.client.get("/oauth/users/")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 2)
        self.assertEqual(response.data[0]["username"], "user1")
        self.assertEqual(response.data[1]["username"], "user2")
class UserListJWTIntegrationTest(APITestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username="jwtuser",
            email="jwt@example.com",
            password="password123"
        )

        self.target_user = User.objects.create_user(
            username="targetuser",
            email="target@example.com",
            password="password123"
        )

    def test_authenticated_user_can_get_users(self):
        refresh = RefreshToken.for_user(self.user)
        access_token = str(refresh.access_token)

        self.client.credentials(
            HTTP_AUTHORIZATION=f"Bearer {access_token}"
        )

        response = self.client.get("/oauth/users/")

        self.assertEqual(response.status_code, 200)
    def test_unauthenticated_user_cannot_get_users(self):
        response = self.client.get("/oauth/users/")
        self.assertEqual(response.status_code, 401)
class UserListIntegrationTest(APITestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username="testuser",
            email="test@example.com",
            password="password123"
        )

        User.objects.create_user(
            username="user1",
            email="user1@example.com",
            password="password123"
        )

        User.objects.create_user(
            username="user2",
            email="user2@example.com",
            password="password123"
        )

    def test_user_list(self):
        self.client.force_authenticate(user=self.user)

        response = self.client.get("/oauth/users/")

        self.assertEqual(response.status_code, 200)
