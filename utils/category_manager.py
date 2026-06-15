import json
class CategoryManager:
    def __init__(self):
        self.categories =[]
        self.load_categories()

    def add_category(self,category):
        category = category.strip().title()

        if self.category_exists(category):
            raise ValueError('Category already exists')
        
        self.categories.append(category)
        self.save_categories()

    def is_valid_category(self,category):
        return self.category_exists(category)

    def category_exists(self,category):
        category = category.strip().title()

        return category in self.categories

    def remove_category(self,category):
        category = category.strip().title()

        if not self.category_exists(category):
            raise ValueError('Category does not exist')
        
        self.categories.remove(category)

    def display_categories(self):
        return self.categories.copy()
    
    def load_categories(self):
        try:
            with open(
                'data/categories.json',
                'r',
                encoding='utf-8'
            ) as f:
                self.categories = json.load(f)

        except (FileNotFoundError, json.JSONDecodeError):
            self.categories = [
                'Science',
                'Programming',
                'History',
                'Novel',
                'Biography',
            ]
            self.save_categories()

    def save_categories(self):
        with open(
            'data/categories.json',
            'w',
            encoding='utf-8'
        ) as f:
            json.dump(
                self.categories,
                f,
                indent=4
            )