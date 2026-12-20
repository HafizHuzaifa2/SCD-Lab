"""Authentication service for demonstration purposes."""


class AuthService:
    """Manage a simple in-memory demonstration token."""

    def __init__(self, user_id: int) -> None:
        self.user_id = user_id
        self.token: str | None = None

    def generate_token(self) -> str:
        """Generate a placeholder token for the lab demonstration."""
        self.token = "sample_token"
        return self.token

    def validate_token(self, token: str) -> bool:
        """Check whether the supplied token matches the current token."""
        return token == self.token

    def logout(self) -> None:
        """Invalidate the current demonstration token."""
        self.token = None


def main() -> None:
    auth = AuthService(1)
    token = auth.generate_token()
    print("Token is valid" if auth.validate_token(token) else "Token is invalid")
    auth.logout()
    print("Logged out")


if __name__ == "__main__":
    main()
