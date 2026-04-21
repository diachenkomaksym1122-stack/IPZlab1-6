from user import User

class Privileges:
    def __init__(self, privileges=None):
        self.privileges = privileges or []

    def show_privileges(self):
        return self.privileges


class Admin(User):
    def __init__(self, first_name, last_name, email, nickname, newsletter):
        super().__init__(first_name, last_name, email, nickname, newsletter)
        self.priv = Privileges([
            "Allowed to add message",
            "Allowed to delete users",
            "Allowed to ban users"
        ])
