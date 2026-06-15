import os
import json
from models.book import Book
from models.member import Member
from models.transaction import Transaction
from utils.category_manager import CategoryManager
import csv
from datetime import datetime
class LibrarySystem:
    def __init__(self):
        self.books =[]
        self.members =[]
        self.transactions = []
        self.category_manager = CategoryManager()

        self.load_data()
        self.sync_books()


    # book management 
    def add_book(self,book):
        for b in self.books:
            if b.book_id ==book.book_id:
                raise ValueError('Book already exists')
            
        self.books.append(book)
        self.save_data()

    def remove_book(self,book_id):
        for transaction in self.transactions:
            if (
                transaction.book_id == book_id and
                transaction.return_date is None
            ):
                raise ValueError(
                    'Book is currently issued and cannot be removed'
                )

        book =self.find_book_by_id(book_id)
        if book:
            self.books.remove(book)
            self.save_data()
            return 'Book Deleted Successfully!'
        else:
            raise ValueError('Book Not Found')

    def show_all_books(self):
        self.display_books(self.books)

    def show_available_books(self):
        available_books=[]
        for book in self.books:
           if book.is_available():
               available_books.append(book)

        self.display_books(available_books)
            
    def search_book_by_id(self,book_id):
        book = self.find_book_by_id(book_id)
        if book:
            self.display_books([book])

        else:
            raise ValueError('No book found')

    def search_book_by_title(self,title):
        found_books =[]
        for book in self.books:
            if book.title.lower() == title.lower():
                found_books.append(book)
        
        self.display_books(found_books)

    def search_book_by_category(self,category):
        found_books =[]
        for book in self.books:
            if book.category.lower() == category.lower():
                found_books.append(book)
        
        self.display_books(found_books)

    def find_book_by_id(self,book_id):
        for book in self.books:
            if book.book_id == book_id:
                return book
        return None
    
    def display_books(self,books):
        if books:
            for b in books:
                print(b)
                print('-' * 30)
                print()
        else:
            print('No books found')

        
       
    # member management
    def add_member(self,member):
        for m in self.members:
            if m.member_id ==member.member_id:
                raise ValueError('Member already exists')
            
        self.members.append(member)
        self.save_data()

    def remove_member(self,member_id):
        for transaction in self.transactions:
            if (
                transaction.member_id == member_id and
                transaction.return_date is None
            ):
                raise ValueError(
                'Member has issued books and cannot be removed'
            )
        member = self.find_member_by_id(member_id)
        if member:
            self.members.remove(member)
            self.save_data()
            return 'Member Deleted Successfully!'
        else:
            raise ValueError('Member Not Found')

    def show_members(self):
        self.display_members(self.members)


    def search_member_by_id(self,member_id):
        member = self.find_member_by_id(member_id)
        if member:
            self.display_members([member])

        else:
            raise ValueError('No member found')

    def search_member_by_name(self,name):
        found_members =[]
        for member in self.members:
            if member.name.lower() == name.lower():

                found_members.append(member)

        self.display_members(found_members)

    def find_member_by_id(self,member_id):
        for member in self.members:
            if member.member_id == member_id:

                return member
            
        return None
    
    def display_members(self,members):
        if members:
            for m in members:
                print(m)
                print('-' * 30)
                print()
        else:
            print('No members found')



    #issue and return system
    def issue_book(self,member_id,book_id):
        member = self.find_member_by_id(member_id)
        if member is None:
            raise ValueError('Member not found')
        
        book = self.find_book_by_id(book_id)
        if book is None:
            raise ValueError('Book not found')
        
        if not book.is_available():
            raise ValueError('Book is not available')
        

        for transaction in self.transactions:
            if (
                    transaction.member_id == member_id and
                    transaction.book_id == book_id and
                    transaction.transaction_type == 'issue' and
                    transaction.return_date is None
            ):
                    raise ValueError('This book is already  issued to this member')
        book.issue_book()    

        transaction = Transaction(
                transaction_id=self.generate_transaction_id(),
                book_id=book.book_id,
                book_title=book.title,
                member_id=member.member_id,
                member_name=member.name,
                transaction_type='issue'
        )

        self.transactions.append(transaction)
        self.save_data()

        return 'Book issued successfully'



    def return_book(self,member_id,book_id):
            member = self.find_member_by_id(member_id)
            if member is None:
                raise ValueError('Member not found')

            book = self.find_book_by_id(book_id)
            if book is None:
                raise ValueError('Book not found')

        
            issued_transaction = None

            for transaction in self.transactions:
                if (
                    transaction.member_id == member_id and
                    transaction.book_id == book_id and
                    transaction.transaction_type == 'issue' and
                    transaction.return_date is None
                ):
                    issued_transaction = transaction
                    break

            if issued_transaction is None:
                raise ValueError('This book is not issued to this member')

            # Return process
            issued_transaction.return_date = datetime.now().strftime("%Y-%m-%d")
            issued_transaction.calculate_fine()

            book.return_book()

            self.save_data()

            return f'Book returned successfully! Fine: ₹{issued_transaction.fine}'

    def transactions_history(self):
        self.display_transactions(self.transactions)

    def display_transactions(self,transactions):
        if transactions:
            for t in transactions:
                print(t)
                print('-'*30)
                print()
        else:
            print('No transactions found')

    def find_transaction_by_id(self,transaction_id):
        for transaction in self.transactions:
            if transaction.transaction_id == transaction_id:
                return transaction
        return None
   


   # id generate
    def generate_book_id(self):
        max_id = 1000
        for book in self.books:
            b_id=book.book_id
            number = int(b_id[1:])
            if number > max_id:
                max_id=number  
            
        new_id = max_id +1
        return f"B{new_id}"

    def generate_member_id(self):
        max_id = 1000
        for member in self.members:
            m_id=member.member_id
            number = int(m_id[1:])
            if number > max_id:
                max_id=number  
            
        new_id = max_id +1
        return f"M{new_id}"

    def generate_transaction_id(self):
        max_id = 1000
        for transaction in self.transactions:
            t_id=transaction.transaction_id
            number = int(t_id[1:])
            if number > max_id:
                max_id=number  
            
        new_id = max_id +1
        return f"T{new_id}"


    # data handling
    def save_data(self):
        
        books_data =[]

        for b in self.books:
            books_data.append(b.to_dict())

        with open('data/books.json','w',encoding='utf-8') as f:
            json.dump(books_data,f,indent=4)


        members_data =[]

        for m in self.members:
            members_data.append(m.to_dict())

        with open('data/members.json','w',encoding='utf-8') as f:
            json.dump(members_data,f,indent=4)
        transactions_data =[]

        for t in self.transactions:
            transactions_data.append(t.to_dict())

        with open('data/transactions.json','w',encoding='utf-8') as f:
            json.dump(transactions_data,f,indent=4)

        

    def load_data(self):
        try:
            with open('data/books.json','r',encoding='utf-8') as f:
                books_data = json.load(f)
                self.books= []
                for b_data in books_data:
                    book= Book.from_dict(b_data)
                    self.books.append(book)
            
            with open('data/members.json','r',encoding='utf-8') as f:
                members_data = json.load(f)
                self.members= []
                for m_data in members_data:
                    member= Member.from_dict(m_data)
                    self.members.append(member)
            
            with open('data/transactions.json','r',encoding='utf-8') as f:
                transactions_data = json.load(f)
                self.transactions= []
                for t_data in transactions_data:
                    transaction= Transaction.from_dict(t_data)
                    self.transactions.append(transaction)
            
        except FileNotFoundError,json.JSONDecodeError:
            books_data=[]
            self.members=[]
            transactions_data=[]

    def sync_books(self):
        if not self.transactions:
            for book in self.books:
                if book.available_copies != book.total_copies:
                    book.available_copies = book.total_copies
    # csv exports

    def export_books_csv(self):
        with open('exports/books.csv',"w",newline='',encoding='utf-8') as file:
            writer = csv.writer(file)

            writer.writerow(['Book Id','Title','Author','Category','Total Copies','Available Copies','Date Added'])

            for b in self.books:
                writer.writerow([
                    b.book_id,
                    b.title,
                    b.author,
                    b.category,
                    b.total_copies,
                    b.available_copies,
                    b.date_added
                ])
        print('Books Exported Successfully')


    def export_members_csv(self):
        with open('exports/members.csv','w',newline='',encoding='utf-8') as file:
            writer = csv.writer(file)

            writer.writerow(['Member Id','Name','Phone','Join Date'])

            for m in self.members:
                writer.writerow([
                    m.member_id,
                    m.name,
                    m.phone,
                    m.join_date
                ])

        print('Member Exported Successfully')

    def export_transactions_csv(self):
        with open('exports/transactions.csv','w',newline='',encoding='utf-8') as file:
            writer= csv.writer(file)

            writer.writerow(['Transaction Id','Book Id','Book Title','Member Id','Member Name','Transaction Type','Issue Date','Return Date','Fine'])

            for t in self.transactions:
                writer.writerow([
                    t.transaction_id,
                    t.book_id,
                    t.book_title,
                    t.member_id,
                    t.member_name,
                    t.transaction_type,
                    t.issue_date,
                    t.return_date,
                    t.fine
                ])
        print('Transactions Exported Successfully')