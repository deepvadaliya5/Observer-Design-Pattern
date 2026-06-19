from observers.mobile_user import MobileUser
from observers.email_user import EmailUser
from subjects.youtube_channel import YouTubeChannel


def main():

    channel = YouTubeChannel(
        "Code With DP"
    )

    user1 = MobileUser("deep")
    user2 = MobileUser("abc")

    email_user = EmailUser(
        "abc@gmail.com"
    )

    channel.subscribe(user1)
    channel.subscribe(user2)
    channel.subscribe(email_user)

    channel.upload_video(
        "Observer Pattern Explained"
    )

    channel.unsubscribe(user2)

    channel.upload_video(
        "Strategy Pattern Explained"
    )


if __name__ == "__main__":
    main()