class UserService:
    def __init__(self):
        self.users = []

    def add_user(self, username):
        self.users.append(username)
        return True

    def remove_user(self, username):
        if username in self.users:
            self.users.remove(username)
            return True
        return False

    def user_exists(self, username):
        # BUG: This should check if the user exists,
        # but it always returns False.
        return False

    def total_users(self):
        return len(self.users)