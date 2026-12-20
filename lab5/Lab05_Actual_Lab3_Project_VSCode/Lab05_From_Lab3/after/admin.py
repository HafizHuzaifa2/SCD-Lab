"""Administrator model and demonstration."""

try:
    from .user import User
except ImportError:  # Allows running this file directly in VS Code.
    from user import User


class Admin(User):
    """Represent an administrator with management operations."""

    def manage_users(self) -> str:
        return "Admin is managing users"

    def manage_products(self) -> str:
        return "Admin is managing products"

    def manage_data(self) -> str:
        return "Admin is managing datasets"

    def view_reports(self) -> str:
        return "Admin is viewing reports"


def main() -> None:
    """Demonstrate administrator operations."""
    admin = Admin(1, "Huzaifa", "admin@example.com", "demo-password", "admin")
    print(admin.manage_users())
    print(admin.manage_products())
    print(admin.manage_data())
    print(admin.view_reports())


if __name__ == "__main__":
    main()
