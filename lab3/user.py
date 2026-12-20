class User:
    def __init__(self, id, name, email, password, role):
        self.id = id
        self.name = name
        self.email = email
        self.password = password
        self.role = role
        self.created_at = None

    def login(self):
        print(self.name, "logged in")

    def logout(self):
        print(self.name, "logged out")

    def updateProfile(self, name):
        self.name = name
        print("Profile updated")

    def getNotifications(self):
        print("Showing notifications")


# Object
user1 = User(1, "Huzaifa", "huzaifa@example.com",
             "password123", "user")
user1.login()
user1.updateProfile("Huzaifa Ali")