from abc import ABC, abstractmethod


class Subscriber(ABC):

    @abstractmethod
    def update(self, channel_name, video_title):
        pass