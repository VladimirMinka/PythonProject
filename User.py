class User:
    def __init__(self, username):
        self.username = username
        self.password = None

    def set_password(self, password):
        if self.is_password_strong(password):
            self.password = password

    @staticmethod
    def is_password_strong(password):
        return len(password) > 6 and any(ch.isdigit() for ch in password)


user1 = User("Anna")
user1.set_password("qwerty")
user1.set_password("qwerty123")
print(user1.password)
print()
