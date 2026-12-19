class Book:
    def __init__(self, title, genre, author):
        self.title = title
        self.genre = genre
        self.author = author

    def __str__(self):
        return  f"Book: {self.title} , {self.genre} , {self.author}"


book = Book("The Hobbit", "Fantasy", "Tolkien")
book2 = Book("Dune", "Sci-Fi", "Herbert")

print(book)