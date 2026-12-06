from django.test import Client, TestCase
from django.urls import reverse

from .models import ContactMessage


class PortfolioViewsTest(TestCase):
    def setUp(self):
        self.client = Client()
        self.url = reverse('portfolio:home')

    def test_homepage_renders_with_all_required_content(self):
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'portfolio/home.html')

        content = response.content.decode('utf-8')
        # Core identity & contact details
        self.assertIn('Linaysa P. Kasim', content)
        self.assertIn('09267411662', content)
        self.assertIn('kasimlinaysa@gmail.com', content)
        self.assertIn('https://rence23.pythonanywhere.com/', content)

        # Preserved original texts
        self.assertIn('Hello! Welcome to my', content)
        self.assertIn('playing online games, singing, dancing, watching movies, sleeping, and reading Wattpad stories', content)
        self.assertIn('Being a student teaches me patience, time management, and perseverance.', content)
        self.assertIn('My Favorite', content)
        self.assertIn('Playing Online Games', content)
        self.assertIn('Watching Movies and Sleeping', content)
        self.assertIn('Reading Wattpad', content)

        # Toolkit tools
        for tool in ('Figma', 'Photoshop', 'Video Editing', 'Django', 'JavaScript', 'HTML', 'CSS'):
            self.assertIn(tool, content)

    def test_contact_form_valid_submission_saves_to_sqlite(self):
        payload = {
            'full_name': 'Maria Clara',
            'email': 'maria@example.com',
            'subject': 'Portfolio Feedback',
            'message': 'Hello Linaysa! Your portfolio looks wonderful and very inspiring.',
        }
        response = self.client.post(self.url, data=payload)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(ContactMessage.objects.count(), 1)

        saved = ContactMessage.objects.first()
        self.assertEqual(saved.full_name, 'Maria Clara')
        self.assertEqual(saved.email, 'maria@example.com')
        self.assertEqual(saved.subject, 'Portfolio Feedback')
        self.assertFalse(saved.is_read)

    def test_contact_form_ajax_valid_submission(self):
        payload = {
            'full_name': 'Sofia Reyes',
            'email': 'sofia@example.com',
            'subject': 'Collaboration Inquiry',
            'message': 'Hi Linaysa, I would love to collaborate on a creative student project!',
        }
        response = self.client.post(
            self.url,
            data=payload,
            HTTP_X_REQUESTED_WITH='XMLHttpRequest',
        )
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertTrue(data['success'])
        self.assertEqual(ContactMessage.objects.count(), 1)

    def test_contact_form_ajax_invalid_submission_returns_errors(self):
        payload = {
            'full_name': 'A',
            'email': 'not-an-email',
            'subject': 'Hi',
            'message': 'Short',
        }
        response = self.client.post(
            self.url,
            data=payload,
            HTTP_X_REQUESTED_WITH='XMLHttpRequest',
        )
        self.assertEqual(response.status_code, 400)
        data = response.json()
        self.assertFalse(data['success'])
        self.assertIn('full_name', data['errors'])
        self.assertIn('email', data['errors'])
        self.assertIn('subject', data['errors'])
        self.assertIn('message', data['errors'])
        self.assertEqual(ContactMessage.objects.count(), 0)
