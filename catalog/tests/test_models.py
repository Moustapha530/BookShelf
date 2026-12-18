from decimal import Decimal
from django.test import TestCase
from django.db import IntegrityError, transaction

from catalog.models import Author, Book

class AuthorTests(TestCase):
    author: Author

    @classmethod
    def setUpTestData(cls) -> None:
        Author.objects.create(name='Hodon Ntela')
        Author.objects.create(name='Djessy Kadikeka')
        Author.objects.create(name='Reo Ntumwa')
        
        cls.author = Author.objects.create(name='John Lokosa')
        
        
    def test_author_name_must_be_unique(self) -> None:
        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                Author.objects.create(name='Hodon Ntela')
            
        count = Author.objects.filter(name='Hodon Ntela').count()
        self.assertEqual(count, 1)
            
    def test_str_returns_name(self) -> None:
        self.assertEqual(self.author.__str__(), self.author.name)
    

class BookReduceStockTests(TestCase):
    author: Author
    book: Book
    
    @classmethod
    def setUpTestData(cls) -> None:
        cls.author = Author.objects.create(name='Lalengua forever')
        cls.book = Book.objects.create(
            title="Things Fall Apart",
            author=cls.author,
            price=Decimal("12.50"),
            stock=5,
        )
        
    def test_reduce_stock_decreases_stock(self) -> None:
        self.book.reduce_stock(2)
        
        self.book.refresh_from_db()
        self.assertEqual(self.book.stock, 3, 'Reduce stock got an unexcepted behavior.')
        
    def test_reduce_stock_more_than_avaible_raises_error(self) -> None:
        with self.assertRaises(ValueError):
            self.book.reduce_stock(10)
            
        self.book.refresh_from_db()
        self.assertEqual(self.book.stock, 5, 'Assert  didn\'t  raise.')
        
    def test_reduce_stock_with_zero_raises_error(self) -> None:
        with self.assertRaises(ValueError):
            self.book.reduce_stock(0)
            
        self.book.refresh_from_db()
        self.assertEqual(self.book.stock, 5, 'Assert  didn\'t  raise.')
        
    def test_reduce_stock_with_negative_quantity_raises_error(self) -> None:
        with self.assertRaises(ValueError):
            self.book.reduce_stock(-10)
    
        self.book.refresh_from_db()
        self.assertEqual(self.book.stock, 5, 'Assert  didn\'t  raise.')
        
        
        