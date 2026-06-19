class YouTubeChannel:

    def __init__(self, name):
        self.name = name
        self.subscribers = []

    def subscribe(self, subscriber):
        self.subscribers.append(subscriber)

    def unsubscribe(self, subscriber):
        self.subscribers.remove(subscriber)

    def notify_subscribers(self, video_title):

        for subscriber in self.subscribers:
            subscriber.update(
                self.name,
                video_title
            )

    def upload_video(self, video_title):

        print(
            f"\n{self.name} uploaded: {video_title}"
        )

        self.notify_subscribers(video_title)