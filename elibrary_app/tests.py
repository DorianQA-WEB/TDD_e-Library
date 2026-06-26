from django.test import TestCase, SimpleTestCase
from django.urls import reverse
from django.urls.base import resolve

from .models import Catalog
from .views import home
from .forms import AddBookForm


class CatalogViewTests(TestCase):
    """    Тест для представлений    """
    def test_books_list_view(self):

        Book_1 = Catalog.objects.create(
                title='Test Book',
                ISBN='978-1-60309-3',
                author='Vladimir Okhrimenko',
                price='9.99',
                availability='True'
        )

        Book_2 = Catalog.objects.create(
                title='Test Book 2',
                ISBN='978-1-60309-4',
                author='Vlad Ogr',
                price='19.99',
                availability='False'
        )
        response = self.client.get(reverse('home'))

        self.assertIn('Test Book 2', response.content.decode())
        self.assertIn('Vladimir Okhrimenko', response.content.decode())
        self.assertIn('True', response.content.decode())

class CatalogTemplateTests(TestCase):
    """    Тест шаблона    """

    def setUp(self):
        url = reverse('home')
        self.response = self.client.get(url)

    def test_homepage_template(self):
        self.assertTemplateUsed(self.response, 'home.html')

    def test_homepage_contains_correct_html(self):
        self.assertContains(self.response, 'E-library')

    def test_homepage_does_not_contain_incorrect_html(self):
        self.assertNotContains(self.response, 'Hi there! I should not be on the page.')

class CatalogFormTests(TestCase):
    """    Тесты для форм    """
    def setUp(self):
        url = reverse('home')
        self.response = self.client.get(url)

    def test_book_form(self):
        form = self.response.context.get('add_book_form')
        self.assertIsInstance(form, AddBookForm)
        self.assertContains(self.response, 'csrfmiddlewaretoken')

    def test_bootstrap_class_used_for_default_styling(self):
        form = self.response.context.get('add_book_form')
        self.assertIn('class="form-control"', form.as_p())

    def test_book_form_validation_for_blank_items(self):
        add_book_form = AddBookForm(
            data={'title': '', 'ISBN': '', 'author': '', 'price': '', 'availability': ''}
        )
        self.assertFalse(add_book_form.is_valid())


class ElibraryURLsTest(TestCase):
    """    Тестируем URLs    """

    def test_homepage_url_name(self):
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)

    def test_root_url_resolves_to_homepage_view(self):
        found = resolve('/')
        self.assertEqual(found.func, home)


class CatalogModelTests(TestCase):
    """    Тест модели каталога    """

    def setUp(self):
        self.book = Catalog(
            title='Test Book',
            ISBN='978-1-60309-3',
            author='Vladimir Okhrimenko',
            price='9.99',
            availability='True'
        )

    def test_create_book(self):
        self.assertIsInstance(self.book, Catalog)

    def test_str_representation(self):
        self.assertEqual(str(self.book), 'Test Book')

    def test_saving_and_retrieving_book(self):
        first_book = Catalog()
        first_book.title = 'Test Book'
        first_book.ISBN = '978-1-60309-3'
        first_book.author = 'Vladimir Okhrimenko'
        first_book.price = '9.99'
        first_book.availability = 'True'
        first_book.save()

        second_book = Catalog()
        second_book.title = 'Test Book 2'
        second_book.ISBN = '978-1-60309-4'
        second_book.author = 'Vlad Ogr'
        second_book.price = '19.99'
        second_book.availability = 'False'
        second_book.save()

        saved_books = Catalog.objects.all()
        self.assertEqual(saved_books.count(), 2)

        first_saved_book = saved_books[0]
        second_saved_book = saved_books[1]
        self.assertEqual(first_saved_book.title, 'Test Book')
        self.assertEqual(second_saved_book.author, 'Vlad Ogr')


