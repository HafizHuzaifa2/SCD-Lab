"""Notification model."""


class Notification:
    """Represent a notification sent to an application user."""

    def __init__(
        self,
        notification_id: int,
        user_id: int,
        message: str,
        notification_type: str,
    ) -> None:
        self.notification_id = notification_id
        self.user_id = user_id
        self.message = message
        self.notification_type = notification_type
        self.is_read = False

    def send(self) -> str:
        return f"Notification: {self.message}"

    def mark_as_read(self) -> str:
        self.is_read = True
        return "Notification marked as read"


def main() -> None:
    notification = Notification(
        1, 1, "Product sales are decreasing", "Sales Alert"
    )
    print(notification.send())
    print(notification.mark_as_read())


if __name__ == "__main__":
    main()
