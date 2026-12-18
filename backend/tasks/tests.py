from io import StringIO
from django.contrib.auth import get_user_model
from django.core.management import call_command
from rest_framework import status
from rest_framework.test import APITestCase
from .models import Task


#Create your tests here.
User = get_user_model()

class TaskApiTests(APITestCase):
    def setUp(self):
        self.alice = User.objects.create_user('alice', 'alice@example.com', 'Str0ng-Pass-123')
        self.bob = User.objects.create_user('bob', 'bob@example.com', 'Str0ng-Pass-123')
        self.client.force_authenticate(user=self.alice)

    def test_requires_login(self):
        self.client.force_authenticate(user=None)
        response = self.client.get('/api/tasks/')
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_create_saves_task_for_the_logged_in_user(self):
        response = self.client.post(
            '/api/tasks/',
            {'title': 'Write docs', 'description': 'Draft', 'user': self.bob.id},
            format='json',
        )
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        task = Task.objects.get(id=response.data['id'])
        self.assertEqual(task.user, self.alice)  # the "user" in the body is ignored

    def test_title_is_required_with_a_friendly_message(self):
        response = self.client.post('/api/tasks/', {'title': ''}, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(str(response.data['title'][0]), 'Please enter a task title.')

    def test_list_returns_only_my_tasks(self):
        Task.objects.create(user=self.alice, title='Mine')
        Task.objects.create(user=self.bob, title='Not mine')
        response = self.client.get('/api/tasks/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        titles = [item['title'] for item in response.data]
        self.assertEqual(titles, ['Mine'])

    def test_cannot_read_update_or_delete_another_users_task(self):
        other = Task.objects.create(user=self.bob, title='Bob only')
        url = f'/api/tasks/{other.id}/'
        self.assertEqual(self.client.get(url).status_code, status.HTTP_404_NOT_FOUND)
        patch = self.client.patch(url, {'title': 'Hacked'}, format='json')
        self.assertEqual(patch.status_code, status.HTTP_404_NOT_FOUND)
        self.assertEqual(self.client.delete(url).status_code, status.HTTP_404_NOT_FOUND)
        other.refresh_from_db()
        self.assertEqual(other.title, 'Bob only')

    def test_patch_marks_task_completed(self):
        task = Task.objects.create(user=self.alice, title='Finish report')
        response = self.client.patch(
            f'/api/tasks/{task.id}/', {'is_completed': True}, format='json'
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        task.refresh_from_db()
        self.assertTrue(task.is_completed)

    def test_put_replaces_the_task_and_sets_a_due_date(self):
        task = Task.objects.create(user=self.alice, title='Old title')
        response = self.client.put(
            f'/api/tasks/{task.id}/',
            {
                'title': 'New title',
                'description': 'New text',
                'is_completed': False,
                'due_date': '2030-01-15',
            },
            format='json',
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        task.refresh_from_db()
        self.assertEqual(task.title, 'New title')
        self.assertEqual(str(task.due_date), '2030-01-15')

    def test_delete_removes_the_task(self):
        task = Task.objects.create(user=self.alice, title='Temporary')
        response = self.client.delete(f'/api/tasks/{task.id}/')
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Task.objects.filter(id=task.id).exists())
class SeedCommandTests(APITestCase):
    
    def test_seed_can_run_twice_without_duplicates(self):
        call_command('seed_tasks', stdout=StringIO())
        first_count = Task.objects.count()
        call_command('seed_tasks', stdout=StringIO())
        self.assertEqual(Task.objects.count(), first_count)
        self.assertEqual(first_count, 15)

    def test_seed_creates_expected_demo_numbers_for_jordan(self):
        call_command('seed_tasks', stdout=StringIO())
        jordan = User.objects.get(username='jordan')
        tasks = Task.objects.filter(user=jordan)
        self.assertEqual(tasks.count(), 12)
        self.assertEqual(tasks.filter(is_completed=True).count(), 7)
        self.assertEqual(tasks.filter(is_completed=False).count(), 5)