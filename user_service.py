class UserService:
    def __init__(self):
        self.users = set()

    def add_user(self, username):
        if username:
            self.users.add(username.lower())
            return True
        return False

    def remove_user(self, username):
        if username and username.lower() in self.users:
            self.users.remove(username.lower())
            return True
        return False

    def user_exists(self, username):
        """Check if a user exists in the service."""
        if not isinstance(username, str):
            raise TypeError("Username must be a string")
        return username.strip() != "" and username.lower() in self.users

    def total_users(self):
        return len(self.users)
