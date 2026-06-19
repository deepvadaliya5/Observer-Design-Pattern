from observers.subscriber import Subscriber


class MobileUser(Subscriber):

    def __init__(self, username):
        self.username = username

    def update(self, channel_name, video_title):
        print(
            f"[MOBILE] {self.username}: "
            f"New video '{video_title}' uploaded by {channel_name}"
        )