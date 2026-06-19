# Observer Design Pattern in Python

## Overview

The Observer Pattern is a behavioral design pattern that defines a one-to-many relationship between objects. When the state of one object changes, all dependent objects are automatically notified and updated.

This pattern is commonly used in event-driven systems, notification services, messaging applications, GUI frameworks, and real-time monitoring systems.

---

## Problem

Imagine a YouTube channel with thousands of subscribers.

Whenever a new video is uploaded:

* All subscribers should receive a notification.
* The channel should not need to know how each subscriber receives the notification.
* New notification methods should be added without modifying the channel's code.

Without the Observer Pattern, the channel would be tightly coupled to every notification mechanism.

---

## Solution

The Observer Pattern introduces two main participants:

### Subject

The object being observed.

Responsibilities:

* Maintain a list of subscribers.
* Allow subscribers to subscribe or unsubscribe.
* Notify all subscribers when an event occurs.

In this project:

* `YouTubeChannel` acts as the Subject.

### Observer

Objects that want to receive updates from the Subject.

Responsibilities:

* Register themselves with the Subject.
* Receive notifications when the Subject changes.

In this project:

* `MobileUser`
* `EmailUser`

Both act as Observers.

---

## Project Structure

```text
youtube_observer/

│
├── observers/
│   ├── subscriber.py
│   ├── mobile_user.py
│   └── email_user.py
│
├── subjects/
│   └── youtube_channel.py
│
└── main.py
```

---

## Flow Diagram

```text
YouTubeChannel (Subject)
           |
      Upload Video
           |
      notify()
           |
--------------------------------
|              |              |
MobileUser   MobileUser    EmailUser
```

---

## Pattern Workflow

1. Users subscribe to a YouTube channel.
2. The channel stores all subscribers.
3. A new video is uploaded.
4. The channel triggers a notification event.
5. Every subscriber receives the update automatically.

    text
Subscribe Users
       |
       v
Upload Video
       |
       v
Notify Subscribers
       |
       v
Receive Notifications


---

## Benefits

### Loose Coupling

The channel does not depend on specific subscriber implementations.

### Open for Extension(Open-Closed Principle)

New subscriber types can be added without changing existing code.

Examples:

* SMSUser
* PushNotificationUser
* SlackUser
* WhatsAppUser

### Improved Maintainability

Notification logic remains separated from business logic.

---

## Real-World Applications

* YouTube subscriptions
* Email notification systems
* Stock market alerts
* Chat applications
* Event-driven architectures
* GUI event listeners
* Logging and monitoring systems

---

## Key Takeaway

The Observer Pattern is used when one object needs to notify multiple dependent objects about a state change without creating tight coupling between them.

### Memory Trick

```text
One Event
     |
Notify Many
```

or simply:

```text
Subject changes
       ↓
Observers react
```
