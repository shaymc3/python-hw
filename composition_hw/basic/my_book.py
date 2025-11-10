from book import Book
from author import Author


gal = Author("Gal", "Netania")

python_book = Book("pyBook",100,gal)
playwright_book = Book("pwBook",200,gal)


print(python_book.who_is_the_author())
print(playwright_book.who_is_the_author())

print(playwright_book)