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
    
    def test_add_empty_book_name(self):
        collector = BooksCollector()
        collector.add_new_book("")
        assert "" not in collector.books_genre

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
    
    def test_get_book_by_genre(self):
        collector = BooksCollector()
        collector.add_new_book("Наруто")
  
        collector.set_book_genre("Наруто", "Фантастика")
     
        assert collector.get_book_genre("Наруто") == "Фантастика"
      
    def test_get_books_with_specific_genre(self):
        collector = BooksCollector()
        collector.add_new_book("Наруто")
        collector.add_new_book("Монолог Фармацевта")
    
        collector.set_book_genre("Наруто", "Фантастика")
        collector.set_book_genre("Монолог фармацевта", "Комедии")
       
        fantasy_books = collector.get_books_with_specific_genre("Фантастика")
        assert sorted(fantasy_books) == ["Наруто"]
    
        comedy_books = collector.get_books_with_specific_genre("Комедии")
        assert comedy_books == ["Монолог фармацевта"] 
   
    def test_get_books_genre(self):
        collector = BooksCollector()
        collector.add_new_book("Наруто")
        collector.add_new_book("Монолог Фармацевта")
        collector.add_new_book("Доктор Стоун")   
       
        collector.set_book_genre("Наруто", "Фантастика")
        collector.set_book_genre("Монолог Фармацевта", "Детектив")
        collector.set_book_genre("Доктор Стоун", "Приключения")
    
        books_genre = collector.get_books_genre()
        assert isinstance(books_genre, dict)
  
        expected_result = {
            "Наруто": "Фантастика",
            "Монолог Фармацевта": "Детектив",
            "Доктор Стоун": "Приключения"
            }
        assert books_genre == expected_result
        assert len(books_genre) == 3
    
@pytest.mark.parametrize("books_data, expected_result",
        [   
                [
                    ("Книга1", "Мультфильмы"),  # Подходит для детей
                    ("Книга2", "Комедии"),      # Подходит для детей
                    ("Книга3", "Ужасы"),        # Не для детей
                    ("Книга4", "Детективы"),    # Не для детей
                    ("Книга5", "Фантастика"),   # Подходит для детей
                    ("Книга6", "Роман"),        # Неверный жанр
                ],
                ["Книга1", "Книга2", "Книга5"]  # Ожидаемый результат
            
        ])
    
def test_get_books_for_children(self, books_data, expected_result):
        for book_name, genre in books_data:
            self.add_new_book(book_name)
            self.set_book_genre(book_name, genre)
        result = self.bc.get_books_for_children()
        assert sorted(result) == sorted(expected_result) 

def test_add_book_in_favorites(self):
        collector = BooksCollector()
        book = "Преступление и наказание"
        collector.add_new_book(book)
        collector.add_book_in_favorites(book)
        assert book in collector.get_list_of_favorites_books()
    
def test_delete_book_from_favorites(self):
        collector = BooksCollector()
        collector.add_new_book("Каштанка")
        collector.add_new_book("Вишневый сад")
        collector.add_new_book("Дама с собачкой")

        collector.add_book_in_favorites("Каштанка")
        collector.add_book_in_favorites("Вишневый сад")
        collector.add_book_in_favorites("Дама с собачкой")

        collector.delete_book_from_favorites("Вишневый сад")

        assert "Каштанка" in collector.favorites
        assert "Вишневый сад" not in collector.favorites
        assert "Дама с собачкой" in collector.favorites

def test_get_book_from_favorites(self):
        collector = BooksCollector()
        collector.add_new_book("Каштанка")
        collector.add_new_book("Вишневый сад")
        collector.add_new_book("Дама с собачкой")
        
        collector.add_book_in_favorites("Каштанка")
        collector.add_book_in_favorites("Вишневый сад")
        
        favorites_list = collector.get_list_of_favorites_books()
        assert len(favorites_list) == 2
        assert "Дама с собачкой" not in favorites_list


 
        
