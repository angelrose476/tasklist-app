
from django.contrib.auth import get_user_model

from rest_framework import status
from rest_framework.test import APITestCase

User = get_user_model()

STRONG_PASSWORD = 'Str0ng-Pass-123'


class AccountsApiTests(APITestCase):

    def register_payload(self, **overrides):
        data = {
            'username': 'jordan',
            'email': 'jordan@example.com',
            'password': STRONG_PASSWORD,
            'password2': STRONG_PASSWORD,
        }

        data.update(overrides)
        return data

    def make_user(self, username='jordan'):
        return User.objects.create_user(
            username=username,
            email=f'{username}@example.com',
            password=STRONG_PASSWORD
        )

    # --- Registration Tests --------------------------------------------

    def test_register_creates_user_with_hashed_password(self):
        response = self.client.post(
            '/api/register/',
            self.register_payload(),
            format='json'
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_201_CREATED
        )

        user = User.objects.get(username='jordan')

        self.assertNotEqual(user.password, STRONG_PASSWORD)
        self.assertTrue(user.check_password(STRONG_PASSWORD))
        self.assertNotIn('password', response.data)

    def test_register_rejects_different_passwords(self):
        payload = self.register_payload(
            password2='Something-Else-123'
        )

        response = self.client.post(
            '/api/register/',
            payload,
            format='json'
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_400_BAD_REQUEST
        )

        self.assertIn('password2', response.data)

    def test_register_rejects_weak_password(self):
        payload = self.register_payload(
            password='12345678',
            password2='12345678'
        )

        response = self.client.post(
            '/api/register/',
            payload,
            format='json'
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_400_BAD_REQUEST
        )

        self.assertIn('password', response.data)

    def test_register_rejects_duplicate_username(self):
        self.make_user('jordan')

        payload = self.register_payload(
            email='other@example.com'
        )

        response = self.client.post(
            '/api/register/',
            payload,
            format='json'
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_400_BAD_REQUEST
        )

        self.assertIn('username', response.data)

    def test_register_rejects_duplicate_email(self):
        self.make_user('jordan')

        payload = self.register_payload(
            username='someone-else'
        )

        response = self.client.post(
            '/api/register/',
            payload,
            format='json'
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_400_BAD_REQUEST
        )

        self.assertIn('email', response.data)

    def test_register_works_even_with_a_stale_token_header(self):
        self.client.credentials(
            HTTP_AUTHORIZATION='Bearer not-a-real-token'
        )

        response = self.client.post(
            '/api/register/',
            self.register_payload(),
            format='json'
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_201_CREATED
        )

    # --- Login Tests ----------------------------------------------------

    def test_login_returns_access_and_refresh_tokens(self):
        self.make_user('jordan')

        response = self.client.post(
            '/api/login/',
            {
                'username': 'jordan',
                'password': STRONG_PASSWORD
            },
            format='json'
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

        self.assertIn('access', response.data)
        self.assertIn('refresh', response.data)

    def test_login_with_wrong_password_returns_401(self):
        self.make_user('jordan')

        response = self.client.post(
            '/api/login/',
            {
                'username': 'jordan',
                'password': 'wrong'
            },
            format='json'
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_401_UNAUTHORIZED
        )

    # --- Token Refresh Tests -------------------------------------------

    def test_token_refresh_returns_a_new_access_token(self):
        self.make_user('jordan')

        login = self.client.post(
            '/api/login/',
            {
                'username': 'jordan',
                'password': STRONG_PASSWORD
            },
            format='json'
        )

        response = self.client.post(
            '/api/token/refresh/',
            {
                'refresh': login.data['refresh']
            },
            format='json'
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

        self.assertIn('access', response.data)

    # --- User Profile Tests --------------------------------------------

    def test_me_requires_a_token(self):
        response = self.client.get('/api/me/')

        self.assertEqual(
            response.status_code,
            status.HTTP_401_UNAUTHORIZED
        )

    def test_me_returns_the_logged_in_user(self):
        user = self.make_user('jordan')

        user.first_name = 'Jordan'
        user.last_name = 'Lee'
        user.save()

        self.client.force_authenticate(user=user)

        response = self.client.get('/api/me/')

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

        self.assertEqual(response.data['username'], 'jordan')
        self.assertEqual(response.data['full_name'], 'Jordan Lee')
