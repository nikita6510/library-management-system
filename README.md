# Library Management System

##  Project Description
A Python-based Library Management System that allows management of books, members, categories, and transactions.  
It uses JSON files for data storage and supports CSV export functionality.  
The system includes full CRUD operations with validation and a menu-driven interface.

---

##  Features

###  Book Management
- Add new books
- Update author, category, and copies
- Delete books
- View all books
- View available books
- Search by ID, title, or category

###  Member Management
- Add members
- Update phone number
- Remove members
- View all members
- Search members

###  Transaction System
- Issue book
- Return book
- Transaction history tracking
- Fine calculation support

###  Category Management
- Predefined categories
- Add new categories dynamically
- Stored in JSON

###  Export System
- Export books to CSV
- Export members to CSV
- Export transactions to CSV

---

##  Project Structure

library-management-system/
  - main.py
  - models/
    - book.py
    - member.py
    - transaction.py
  - services/
    - library_system.py
  - utils/
    - validators.py
    - category_manager.py
  - data/
    - books.json
    - categories.json
    - members.json
    - transactions.json
  - exports/
    - books.csv
    - members.csv
    - transactions.csv
  - images/
---
##  How to Run

# Step 1: Clone repo
git clone https://github.com/yourusername/library-management-system.git

# Step 2: Go to project folder
cd library-management-system

# Step 3: Run project
python main.py

---

##  Data Storage

- books.json → Book details  
- categories.json → Categories  
- members.json → Members  
- transactions.json → Issue/Return records  

---

##  Export Files

- books.csv  
- members.csv  
- transactions.csv  

---

##  Screenshots

# Book Management

### Add Book
![add_book](images/book/add_book.png)

### View Book 
![show_book](images/book/show_books_1.png)

### Search Book 
![search_book](images/book/search_by_id.png)
![search_book](images/book/search_by_title.png)

### Update Book

![update_book](images/book/update_author.png)
![update_book](images/book/update_category.png)
![update_book](images/book/update_copies.png)

### Delete Book

![delete_book](images/book/delete_book.png)

# Member Management

### Add Member
![add_member](images/member/add_member.png)

### Delete Member
![delete_book](images/member/delete_member.png)

### Search Member

![search_member](images/member/search_by_id.png)
![search_member](images/member/search_by_name.png)

### Show Members
![show_member](images/member/show_members_1.png)

### Update Phone
![update_phone](images/member/update_phone.png)

# issue book

![issue_book](images/issue_book.png)

# return book

![return_book](images/return_book.png)

# Transaction history

![transaction_history](images/transaction_history_1.png)
![transaction_history](images/transaction_history_2.png)
---

##  Highlights
- CRUD operations
- JSON storage system
- Validation layer
- Category manager
- Transaction + fine system
- CSV export

---

##  Future Improvements
- GUI version
- Login system
- Database integration
- Web version (Flask)
- QR book system

---
##  System Flow

1. Add Book
2. Add Member
3. Issue Book
4. Return Book
5. View Transactions

---

##  Tech Stack
- Python
- JSON 
- CSV
- OOP
