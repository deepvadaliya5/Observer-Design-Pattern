from observers.subscriber import Subscriber


class EmailUser(Subscriber):

    def __init__(self, email):
        self.email = email

    def update(self, channel_name, video_title):
        print(
            f"[EMAIL] Sent mail to {self.email}: "
            f"{channel_name} uploaded '{video_title}'"
        )