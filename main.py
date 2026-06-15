
from models.book import Book
from models.member import Member
from services.library_system import LibrarySystem
library = LibrarySystem()
print('System Started')

while True:

    print('\n========== LIBRARY MANAGEMENT SYSTEM ==========\n')
    print('1. Book Management')
    print('2. Member Management')
    print('3. Issue Book')
    print('4. Return Book')
    print('5. Transaction History')
    print('6. Export CSV')
    print('7. Exit')

    try:
        choice = int(input('Enter Choice : '))

        if choice == 1:
            print('\n===== BOOK MANAGEMENT =====')
            print('\n1. Add Book')
            print('2. Update Book')
            print('3. Remove Book')
            print('4. Show All Books')
            print('5. Show Available Books')
            print('6. Search Book')
            print('7. Back')

            book_choice = int(input('Enter Choice : '))

            if book_choice == 1:
                title = input('Enter Title : ')
                author = input('Enter Author : ')

                categories = library.category_manager.display_categories()
                print('\n Available Categories : ')
                for i,category in enumerate(categories,start=1):
                    print(f'{i}. {category}')
                print(f'{len(categories)+1}. Other')

                category_choice = int(input('ENter Category Choice : '))

                if category_choice == len(categories) + 1:
                    category = input('Enter New Category: ')
                    library.category_manager.add_category(category)
                else:
                    category= categories[category_choice-1]

                total_copies = int(input('Enter Total Copies : '))

                book =Book(
                    library.generate_book_id(),
                    title,
                    author,
                    category,
                    total_copies,
                    total_copies
                )
                library.add_book(book)
                print('Book Added Successfully')


            elif book_choice ==2:

                book_id =input('Enter Book Id for Update : ')
                book = library.find_book_by_id(book_id)
                if book:
                    print(book)
                    print('\n What do you want to Update?')
                    print('1. Author')
                    print('2. Category')
                    print('3. Copies')

                    update_choice = int(input('Enter Choice to Update :'))

                    if update_choice == 1:
                        new_author = input('Enter New Author : ')
                        book.update_author(new_author)
                        library.save_data()
                        print('Author updated successfully')

                    elif update_choice == 2:
                        new_category = input('Enter new category : ')
                        book.update_category(new_category)
                        library.save_data()
                        print('Category updated successfully')

                    elif update_choice == 3:
                        new_copies =int(input('Enter New Copies : '))
                        book.update_copies(new_copies)
                        library.save_data()
                        print('Copies updated successfully')

            elif book_choice == 3:

                book_id =input('Enter book Id to Delete : ')
                book = library.find_book_by_id(book_id)
                if book:
                    print(book)
                    confirm = input('\nAre you sure you want to delete this book ? (y/n) : ')
                    if confirm.lower() == 'y':
                            result = library.remove_book(book_id)
                            print(result)
                    else:
                        print('Deletion Cancelled!')
                else:
                    print('Book Not Found!')
            elif book_choice == 4 :

                library.show_all_books()

            elif book_choice == 5 :

                library.show_available_books()

            elif book_choice == 6 :

                print('\nSearch By : ')
                print('1. By Id')
                print('2. By Title')
                print('3. By category')

                search_choice=int(input('Enter choice : '))

                if search_choice == 1:
                    book_id = input('Enter book id for search : ')
                    library.search_book_by_id(book_id)
                elif search_choice == 2:
                    title = input('Enter title for search : ')
                    library.search_book_by_title(title)
                elif search_choice == 3:
                    category = input('Enter category for search : ')
                    library.search_book_by_category(category)

            elif book_choice == 7 :
                pass


        elif choice ==2:
            print('\n===== MeMBER MANAGEMENT =====')
            print('\n1. Add Member')
            print('2. Update Phone')
            print('3. Remove Member')
            print('4. Show Members')
            print('5. Search Member')
            print('6. Back')

            member_choice = int(input('Enter Choice : '))

            if member_choice == 1:
                name = input('Enter Name : ')
                phone = input('Enter Phone No : ')
                member =Member(
                    library.generate_member_id(),
                    name,
                    phone
                )
                library.add_member(member)
                print('Member Added Successfully')
            elif member_choice == 2:

                member_id=input('Enter Member id for update : ')
                member = library.find_member_by_id(member_id)

                if member:
                    print(member)
                    new_phone = input('Enter New Phone : ')
                    member.update_phone(new_phone)
                    library.save_data()
                    print('Phone Updated Successfully')
                else:
                    print('Member Not Found')

            elif member_choice == 3:
                member_id=input('Enter Member id for update : ')
                member = library.find_member_by_id(member_id)
                if member:
                    print(member)
                    confirm=input('Are you sure you want to delete member ? (y/n)')
                    if confirm.lower() =='y':
                        result =library.remove_member(member_id)
                        print(result)
                    
                    else:
                        print('Deletion Cancelled')
                else:
                    print('Member Not Found')

            elif member_choice == 4:

                library.show_members()

            elif member_choice == 5:

                print('\nSearch By : ')
                print('1. By Id')
                print('2. By Name')
                search_choice =int(input('Enter Choice : '))
                if search_choice == 1:
                    member_id=input('Enter member Id for search : ')
                    library.search_member_by_id(member_id)
                elif search_choice ==2:
                    name = input('Enter name for search : ')
                    library.search_member_by_name(name)
            elif member_choice == 6:
                pass

        elif choice == 3:
            member_id = input('Enter member id : ')
            book_id = input('Enter book id : ')
            result = library.issue_book(member_id,book_id)
            print(result)

        elif choice == 4:
            member_id = input('Enter member id : ')
            book_id = input('Enter book id : ')
            result = library.return_book(member_id,book_id)
            print(result)

        elif choice == 5:
            library.transactions_history()

        elif choice ==6:

            print('\n Which one you want to export ?')
            print('1. Exports Books')   
            print('2. Exports Members')
            print('3. Exports Transactions')
            print('4. Back')

            export_choice = int(input('Enter choice : '))

            if export_choice ==1:
                library.export_books_csv()
            elif export_choice == 2:
                library.export_members_csv()

            elif export_choice == 3:
                library.export_transactions_csv()

        elif choice == 7:
            print('Thank You For Using Library Management System.')
            break


    except ValueError as e:
        print(f'Error : {e}')

