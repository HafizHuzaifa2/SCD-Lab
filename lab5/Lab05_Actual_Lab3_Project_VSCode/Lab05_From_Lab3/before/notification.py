class Notification:
    def __init__(self, id, user_id, message, type):
        self.id = id
        self.user_id = user_id
        self.message = message
        self.type = type
        self.is_read = False

    def send(self):
        print("Notification:", self.message)

    def markAsRead(self):
        self.is_read = True
        print("Notification marked as read")


notification1 = Notification(
    1, 1, "Product sales are decreasing", "Sales Alert"
)
notification1.send()
notification1.markAsRead()