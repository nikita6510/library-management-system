from utils.validators import Validator
from datetime import datetime
class Member:
    def __init__(self,member_id,name,phone):
        self.validator = Validator()
        self.validator.validate_member_id(member_id)
        self.member_id = member_id
        self.validator.validate_name(name)
        self.name = name
        self.validator.validate_phone(phone)
        self.phone = phone

        self.join_date = datetime.now().strftime("%Y-%m-%d")

    def __str__(self):
        return (
            f"Member ID : {self.member_id}\n"
            f"Name      : {self.name}\n"
            f"Phone     : {self.phone}\n"
            f"Join Date : {self.join_date}"
        )

    def update_phone(self,new_phone):
        new_phone = self.validator.validate_phone(new_phone)
        self.phone = new_phone

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'name': self.name,
            'phone': self.phone,
            'join_date': self.join_date
        }

    @classmethod
    def from_dict(cls, data):
        obj = cls(
            member_id=data['member_id'],
            name=data['name'],
            phone=data['phone'],
        )
        obj.join_date=data['join_date']
        return obj