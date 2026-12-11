class book_shop:
    #constructor
    def __init__(self, title):
        self.title = title


    #sample method
    def book(self):
        print('The title of the book is' , self.title)

b = book_shop('Sandman')
b.book()
# The title of the book

