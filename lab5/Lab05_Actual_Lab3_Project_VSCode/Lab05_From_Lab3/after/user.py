"""User model for the AI Product Intelligence application."""


class User:
    """Represent a registered application user."""

    def __init__(
        self,
        user_id: int,
        name: str,
        email: str,
        password: str,
        role: str,
    ) -> None:
        self.user_id = user_id
        self.name = name
        self.email = email
        self.password = password
        self.role = role
        self.created_at: str | None = None

    def login(self) -> str:
        """Return a login message for this user."""
        return f"{self.name} logged in"

    def logout(self) -> str:
        """Return a logout message for this user."""
        return f"{self.name} logged out"

    def update_profile(self, name: str) -> str:
        """Update the user's display name."""
        self.name = name
        return "Profile updated"

    def get_notifications(self) -> str:
        """Return the notification-list message."""
        return "Showing notifications"


def main() -> None:
    """Run a small demonstration of the User class."""
    user = User(1, "Huzaifa", "huzaifa@example.com", "demo-password", "user")
    print(user.login())
    print(user.update_profile("Huzaifa Ali"))


if __name__ == "__main__":
    main()
