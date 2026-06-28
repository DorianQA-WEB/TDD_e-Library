from django.db import models


class Catalog(models.Model):
    """
    Модель каталога книг в библиотеке.

    Представляет информацию о книге: название, ISBN, автор, цену и доступность.
    Используется для хранения и отображения данных в приложении E-library.

    Поля:
        title (CharField): Название книги (обязательное, до 255 символов)
        ISBN (CharField): ISBN книги (обязательное, ровно 13 символов)
        author (CharField): Имя автора (обязательное, до 255 символов)
        price (DecimalField): Цена книги (макс. 9999.99, 2 знака после запятой)
        availability (BooleanField): Доступность книги (по умолчанию True)
    """
    STATUS_CHOICES = (
        (True, 'True'),
        (False, 'False'),
    )

    title = models.CharField(max_length=255)
    ISBN = models.CharField(max_length=13)
    author = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=6, decimal_places=2)
    availability = models.BooleanField(choices=STATUS_CHOICES, default=True)

    def __str__(self):
        """
        Возвращает строковое представление объекта Catalog.

        Используется в админке, shell и шаблонах для отображения книги.
        Возвращает значение поля title.
        """
        return self.title