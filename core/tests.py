from django.test import TestCase
from django.contrib.auth.models import User
from .models import Page, Program


class PageTestCase(TestCase):
    def setUp(self):
        self.page = Page.objects.create(
            title="Test Page",
            slug="test-page",
            content="Test content"
        )
    
    def test_page_creation(self):
        self.assertTrue(isinstance(self.page, Page))
        self.assertEqual(self.page.title, "Test Page")
    
    def test_page_slug_generation(self):
        page = Page.objects.create(title="Another Page", content="Content")
        self.assertEqual(page.slug, "another-page")


class ProgramTestCase(TestCase):
    def setUp(self):
        self.program = Program.objects.create(
            name="Computer Science",
            degree_level="bachelor",
            description="CS Program",
            duration="4 years",
            department="Engineering"
        )
    
    def test_program_creation(self):
        self.assertTrue(isinstance(self.program, Program))
        self.assertEqual(self.program.name, "Computer Science")
