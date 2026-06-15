from utils.validators import Validator
from datetime import datetime
class Transaction:
    def __init__(self,transaction_id,book_id,book_title,member_id,member_name,transaction_type):
        self.validator = Validator()
        self.validator.validate_transaction_id(transaction_id)
        self.transaction_id = transaction_id
        self.validator.validate_book_id(book_id)
        self.book_id = book_id
        self.validator.validate_title(book_title)
        self.book_title = book_title
        self.validator.validate_member_id(member_id)
        self.member_id = member_id
        self.validator.validate_name(member_name)
        self.member_name = member_name
        self.validator.validate_transaction_type(transaction_type)
        self.transaction_type = transaction_type
        self.issue_date = datetime.now().strftime("%Y-%m-%d")
        self.return_date = None
        self.fine = 0

    def __str__(self):
        return (
            f"Transaction ID    : {self.transaction_id}\n"
            f"Book ID           : {self.book_id}\n"
            f"Book Title        : {self.book_title}\n"
            f"Member ID         : {self.member_id}\n"
            f"Member Name       : {self.member_name}\n"
            f"Transaction Type  : {self.transaction_type}\n"
            f"Issue Date        : {self.issue_date}\n"
            f"Return Date       : {self.return_date}\n"
            f"Fine              : ₹{self.fine}"
        )

    def calculate_fine(self):
        if self.return_date is None:
            return 0
        issue_date = datetime.strptime(self.issue_date, "%Y-%m-%d")
        return_date = datetime.strptime(self.return_date, "%Y-%m-%d")
        days = (return_date - issue_date).days
        if days <= 7:
            self.fine = 0

        else:
            extra_days = days - 7
            self.fine = extra_days * 5
            
        return self.fine

    def to_dict(self):
        return {
            'transaction_id': self.transaction_id,
            'book_id': self.book_id,
            'book_title': self.book_title,
            'member_id': self.member_id,
            'member_name': self.member_name,
            'transaction_type': self.transaction_type,
            'issue_date': self.issue_date,
            'return_date': self.return_date,
            'fine': self.fine
        }

    @classmethod
    def from_dict(cls,data):
        obj = cls(
            transaction_id=data['transaction_id'],
            book_id=data['book_id'],
            book_title=data['book_title'],
            member_id=data['member_id'],
            member_name=data['member_name'],
            transaction_type=data['transaction_type']
        )
        obj.issue_date = data['issue_date']
        obj.return_date = data['return_date']
        obj.fine = data['fine']
        return obj

    def is_issue(self):
        return self.transaction_type == 'issue'

    def is_return(self):
        return self.transaction_type == 'return'