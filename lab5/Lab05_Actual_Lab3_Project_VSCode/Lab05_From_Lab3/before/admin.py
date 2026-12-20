from user import User


class Admin(User):
    def manageUsers(self):
        print("Admin is managing users")

    def manageProducts(self):
        print("Admin is managing products")

    def manageData(self):
        print("Admin is managing datasets")

    def viewReports(self):
        print("Admin is viewing reports")


admin1 = Admin(
    1, "Huzaifa", "admin@example.com",
    "password123", "admin"
)

admin1.manageUsers()
admin1.manageProducts()
admin1.manageData()
admin1.viewReports()