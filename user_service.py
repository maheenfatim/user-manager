class UserService:
    def __init__(self):
        self.users = set()

    def add_user(self, username):
        if not isinstance(username, str) or not username.strip():
            raise ValueError("Username must be a non-empty string")
        self.users.add(username.strip().lower())

    def remove_user(self, username):
        if not isinstance(username, str) or not username.strip():
            raise ValueError("Username must be a non-empty string")
        return username.strip().lower() in self.users

    def user_exists(self, username):
        """Check if a user exists in the service."""
        if not isinstance(username, str) or not username.strip():
            raise ValueError("Username must be a non-empty string")
        return username.strip().lower() in self.users

    def total_users(self):
        return len(self.users)
