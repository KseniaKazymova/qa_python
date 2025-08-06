import pytest
from main import BooksCollector

# класс TestBooksCollector объединяет набор тестов, которыми мы покрываем наше приложение BooksCollector
# обязательно указывать префикс Test
class TestBooksCollector:

    # пример теста:
    # обязательно указывать префикс test_
    # дальше идет название метода, который тестируем add_new_book_
    # затем, что тестируем add_two_books - добавление двух книг
    def test_add_new_book_add_two_books(self):
        # создаем экземпляр (объект) класса BooksCollector
        collector = BooksCollector()

        # добавляем две книги
        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_new_book('Что делать, если ваш кот хочет вас убить')

        # проверяем, что добавилось именно две
        # словарь books_rating, который нам возвращает метод get_books_rating, имеет длину 2
        assert len(collector.add_new_book()) == 2

    # напиши свои тесты ниже
    # чтобы тесты были независимыми в каждом из них создавай отдельный экземпляр класса BooksCollector()
    def test_add_long_book_name(self):
        collector = BooksCollector() 
        long_name = 'a'*41
        
        collector.add_new_book_with_long_name(long_name)
        assert long_name not in self.books_genre

    def test_set_genre_success(self):
        collector = BooksCollector()
        collector.add_new_book("Гарри Поттер")
        assert "Гарри Поттер" in collector.books_genre
        collector.set_book_genre("Гарри Поттер", "Фантастика")
        assert collector.books_genre["Гарри Поттер"] == "Фантастика"

    def test_set_invalid_genre(self):
       collector = BooksCollector()
       collector.add_new_book("Евгений Онегин")
       collector.set_book_genre("Евгений Онегин", "Роман в стихах")
       assert collector.books_genre["Евгений Онегин"] == ""

    def test_get_book_genre_existing_book_with_genre(self):
        collector = BooksCollector()
        collector.add_new_book("Война и мир")
        collector.set_book_genre("Война и мир", "Фантастика")
        assert collector.get_book_genre("Война и мир") == "Фантастика"
