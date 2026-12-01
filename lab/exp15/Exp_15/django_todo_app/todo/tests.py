from django.test import TestCase
from django.urls import reverse
from .models import Task


class TodoCRUDTests(TestCase):
    def test_create_read_toggle_delete_task(self):
        # Create
        response = self.client.post(reverse('add_task'), {'title': 'Finish Exp 15'})
        self.assertEqual(response.status_code, 302)
        task = Task.objects.get(title='Finish Exp 15')
        self.assertFalse(task.completed)

        # Read (verifies static CSS and included partials render)
        list_resp = self.client.get(reverse('task_list'))
        self.assertEqual(list_resp.status_code, 200)
        self.assertContains(list_resp, 'Finish Exp 15')
        self.assertContains(list_resp, '/static/todo/style.css')

        # Update (Toggle)
        self.client.get(reverse('toggle_task', args=[task.id]))
        task.refresh_from_db()
        self.assertTrue(task.completed)

        # Delete
        self.client.get(reverse('delete_task', args=[task.id]))
        self.assertEqual(Task.objects.count(), 0)
