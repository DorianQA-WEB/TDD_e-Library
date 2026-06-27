from django.test import TestCase, SimpleTestCase
from django.urls import reverse
from django.urls.base import resolve

from .models import Catalog
from .views import home
from .forms import AddBookForm


class CatalogViewTests(TestCase):
    """    Тест для представлений    """
    def test_books_list_view(self):
        """
        Проверяет, что при запросе домашней страницы отображаются
        созданные книги с корректными данными (название, автор, доступность).
        """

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
        """Выполняется перед каждым тестом в классе: делает GET-запрос к домашней странице."""
        url = reverse('home')
        self.response = self.client.get(url)

    def test_homepage_template(self):
        """Проверяет, что используется шаблон 'home.html'."""
        self.assertTemplateUsed(self.response, 'home.html')

    def test_homepage_contains_correct_html(self):
        """Убеждается, что на странице присутствует заголовок 'E-library'."""
        self.assertContains(self.response, 'E-library')

    def test_homepage_does_not_contain_incorrect_html(self):
        """Проверяет, что страница не содержит текста, который там быть не должен."""
        self.assertNotContains(self.response, 'Hi there! I should not be on the page.')

class CatalogFormTests(TestCase):
    """    Тесты для форм    """
    def setUp(self):
        """Выполняется перед каждым тестом в классе: делает GET-запрос к домашней странице."""
        url = reverse('home')
        self.response = self.client.get(url)

    def test_book_form(self):
        """Проверяет, что форма add_book_form передаётся в контекст и содержит CSRF-токен."""
        form = self.response.context.get('add_book_form')
        self.assertIsInstance(form, AddBookForm)
        self.assertContains(self.response, 'csrfmiddlewaretoken')

    def test_bootstrap_class_used_for_default_styling(self):
        """Проверяет, что форма использует Bootstrap-класс 'form-control'."""
        form = self.response.context.get('add_book_form')
        self.assertIn('class="form-control"', form.as_p())

    def test_book_form_validation_for_blank_items(self):
        """
        Проверяет, что форма не проходит валидацию при отправке пустых данных.
        Ожидается, что is_valid() вернёт False.
        """
        add_book_form = AddBookForm(
            data={'title': '', 'ISBN': '', 'author': '', 'price': '', 'availability': ''}
        )
        self.assertFalse(add_book_form.is_valid())


class ElibraryURLsTest(TestCase):
    """    Тестируем URLs    """

    def test_homepage_url_name(self):
        """Проверяет, что URL `/` возвращает статус 200 (страница загружается)."""
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)

    def test_root_url_resolves_to_homepage_view(self):
        """Проверяет, что маршрут `/` разрешается в функцию home из views."""
        found = resolve('/')
        self.assertEqual(found.func, home)


class CatalogModelTests(TestCase):
    """    Тест модели каталога    """

    def setUp(self):
        """Подготовка тестового объекта Catalog (без сохранения в БД)."""
        self.book = Catalog(
            title='Test Book',
            ISBN='978-1-60309-3',
            author='Vladimir Okhrimenko',
            price='9.99',
            availability='True'
        )

    def test_create_book(self):
        """Проверяет, что экземпляр Catalog — это действительно объект модели."""
        self.assertIsInstance(self.book, Catalog)

    def test_str_representation(self):
        """
        Проверяет строковое представление объекта Catalog.
        Ожидается, что str(book) вернёт его заголовок (title).
        """
        self.assertEqual(str(self.book), 'Test Book')

    def test_saving_and_retrieving_book(self):
        """
        Проверяет, что две книги корректно сохраняются в БД и извлекаются в правильном порядке.
        Проверяются заголовок первой и автор второй книги.
        """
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


