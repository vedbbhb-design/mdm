

import time

def greet(message):
    print(message)

def main():
    greet("Hello! I am your Python AI assistant.")
    time.sleep(1)

    name = input("What is your name? ")
    greet(f"Hello {name}, nice to meet you!")
    time.sleep(1)

    grade = input("Which grade are you in? ")
    greet(f"Oh, so you are in grade {grade}. That's great!")
    time.sleep(1)

    live = input("Where do you live? ")
    greet(f"Hey, I've heard that place — {live} — is beautiful and amazing!")
    time.sleep(1)

    songflower = input("What is your favorite song? ")
    greet(f"Oh, I have heard that song before: {songflower} — such a lovely song!")
    time.sleep(1)

    author = input("Who is your favorite author? ")
    greet(f"I've read books by {author} — they are a great author!")
    time.sleep(1)

    what = input("What is your favorite food? ")
    greet(f"Yum! {what} is delicious!")
    time.sleep(1)

    greet("It was nice talking to you! I hope you have a great day!")


if __name__ == "__main__":
    main()

