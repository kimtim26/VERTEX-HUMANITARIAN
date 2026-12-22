from django.test import TestCase
from django.urls import reverse

from .models import Enquiry


class PublicPageTests(TestCase):
    def test_main_pages_load(self):
        for name in (
            "home",
            "about",
            "expertise",
            "capabilities",
            "projects",
            "research",
            "people",
            "where-we-work",
            "news",
            "policies",
            "contact",
            "robots",
            "sitemap",
        ):
            with self.subTest(name=name):
                response = self.client.get(reverse(name))
                self.assertEqual(response.status_code, 200)

    def test_contact_submission_is_stored(self):
        response = self.client.post(reverse("contact"), {
            "full_name": "Test Visitor",
            "organisation": "Test Organisation",
            "email": "visitor@example.org",
            "telephone": "+256000000000",
            "country": "Uganda",
            "category": "general",
            "subject": "General information",
            "message": "Please provide information about the consultancy services.",
            "website": "",
        })
        self.assertEqual(response.status_code, 200)
        self.assertTrue(Enquiry.objects.filter(email="visitor@example.org").exists())
        self.assertContains(response, "Thank you")

    def test_contact_honeypot_and_short_message_are_rejected(self):
        response = self.client.post(reverse("contact"), {
            "full_name": "Spam Bot",
            "organisation": "",
            "email": "spam@example.org",
            "telephone": "",
            "country": "",
            "category": "general",
            "subject": "Spam",
            "message": "Short",
            "website": "filled",
        })
        self.assertEqual(response.status_code, 200)
        self.assertFalse(Enquiry.objects.filter(email="spam@example.org").exists())
