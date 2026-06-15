from datetime import datetime
from utils.validators import Validator
from utils.category_manager import CategoryManager
category_manager =CategoryManager()
class Book:
    def __init__(self,book_id,title,author,category,total_copies,available_copies=None):
        self.validator = Validator()
        self.validator.validate_book_id(book_id)
        self.validator.validate_title(title)
        self.validator.validate_author(author)
        self.validator.validate_category(category)
        self.validator.validate_total_copies(total_copies)
        self.validator.validate_available_copies(available_copies,total_copies)
        
        self.book_id=book_id
        self.title=title
        self.author=author
        self.category=category
        self.total_copies=total_copies
        self.available_copies=available_copies if available_copies is not None else total_copies
        self.date_added =datetime.now().strftime('%Y-%m-%d')

    def __str__(self):
        return (
            f"Book Id          : {self.book_id}\n"
            f"Title            : {self.title}\n"
            f"Author           : {self.author}\n"
            f"Category         : {self.category}\n"
            f"Total Copies     : {self.total_copies}\n"
            f"Available Copies : {self.available_copies}\n"
            f"Date Added       : {self.date_added}"
        )

    def update_copies(self, new_copies):
        
        new_copies = self.validator.validate_total_copies(new_copies)

        issued_books = self.total_copies - self.available_copies
        print("Issued Books:", issued_books)

        if new_copies < issued_books:
            raise ValueError(
                'Total copies cannot be less than issued books'
            )

        self.available_copies = new_copies - issued_books
        self.total_copies = new_copies


    def update_author(self,new_author):
        self.validator.validate_author(new_author)
        self.author = new_author

    def update_category(self,new_category):
        self.validator.validate_category(new_category)
        self.category = new_category
            

    def issue_book(self):
        if not self.is_available():
            raise ValueError('Book is not available')
            
        self.available_copies -= 1

    def return_book(self):
        if self.available_copies >= self.total_copies:
            raise ValueError('All copies are already in library')
        
        self.available_copies += 1
        
    def is_available(self):
        return self.available_copies > 0 
            
    def to_dict(self):
        return {
            'book_id': self.book_id,
            'title': self.title,
            'author': self.author,
            'category': self.category,
            'total_copies': self.total_copies,
            'available_copies': self.available_copies,
            'date_added': self.date_added
        }

    @classmethod
    def from_dict(cls, data):
        obj =cls(
            data['book_id'],
            data['title'],
            data['author'],
            data['category'],
            data['total_copies'],
            data['available_copies']
        )

        obj.date_added = data.get('date_added',obj.date_added)

        return obj
