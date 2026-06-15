import re
class Validator:

    def validate_string(self,value):
        if not isinstance(value,str):
            raise ValueError('Value must be string')
        elif not value.strip():
            raise ValueError('Value cannot be empty')
        else:
            return value.strip()

    def validate_id(self,value,prefix):
        if not isinstance(value,str):
            raise ValueError('ID must be string')
        elif not value.startswith(prefix):
            raise ValueError(f'Id must  start with {prefix}')
        elif not value[1:].isdigit():
            raise ValueError('ID must ends with digits')
        else:
            return value



    def validate_non_negative_number(self,value):
        if not isinstance(value,(int,float)):
            raise ValueError('Value must be a number')
        elif value < 0:
            raise ValueError('Value cannot be negative')
        else:
            return value
        
    def validate_date(self,date):
        if not isinstance(date,str):
            raise ValueError('Date must be a string')
        elif not date.strip():
            raise ValueError('Date cannot be empty')
        elif not re.match(r'^\d{4}-\d{2}-\d{2}$', date):
            raise ValueError('Date must be in YYYY-MM-DD format')
        else:
            return date
    # book validations
    def validate_book_id(self,book_id):
        return self.validate_id(book_id,'B')

    def validate_title(self,title):
        title = self.validate_string(title)
        if len(title)<2:
            raise ValueError('title length is minimum 2 character')
        else:
            return title

    def validate_author(self,author):
        author = self.validate_string(author)
        if len(author) <2:
            raise ValueError('author length is minimum 2 character')
        else:
            return author

        

    def validate_category(self,category):
        category=self.validate_string(category)
        return category

    def validate_total_copies(self,total_copies):
        if not isinstance(total_copies,int):
            raise ValueError('Value must be a number')
        elif total_copies <= 0:
            raise  ValueError('Value cannot be negative')
        else:
            return total_copies
            
        

    def validate_available_copies(self,available_copies,total_copies):
        available_copies=self.validate_non_negative_number(available_copies)
        if  available_copies > total_copies:
            raise ValueError('Available copies cannot exceed total copies')
        else:
            return available_copies

    # member validations
    def validate_member_id(self,member_id):
        return self.validate_id(member_id,'M')


    def validate_name(self,name):
        name = self.validate_string(name)
        if len(name)<2:
            raise ValueError('name length is minimum 2 character')
        else:
            return name

    def validate_phone(self,phone):
        phone = self.validate_string(phone)
        if not phone.isdigit():
            raise ValueError('phone must be digits')
        elif not len(phone) == 10:
            raise ValueError('phone lenght must be 10')
        return phone
        
    # transaction validations

    def validate_transaction_id(self,transaction_id):
        return self.validate_id(transaction_id,'T')

    def validate_transaction_type(self,transaction_type):
        transaction_type = self.validate_string(transaction_type)
        if not transaction_type in ['issue','return']:
            raise ValueError('transaction have only two types')
        else:
            return transaction_type
    def validate_fine(self,fine):
        fine =self.validate_non_negative_number(fine)
        return fine

    def validate_due_date(self,issue_date,due_date):
        issue_date =self.validate_date(issue_date)
        due_date = self.validate_date(due_date)

        if due_date< issue_date:
            raise ValueError('Due date cannot be before issue date')
        return due_date
    


    def validate_return_date(self,issue_date,return_date):
        issue_date = self.validate_date(issue_date)
        return_date = self.validate_date(return_date)

        if return_date < issue_date:
            raise ValueError('Return date cannot be before issue date')
        
        return return_date