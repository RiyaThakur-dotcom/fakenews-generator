# 1 - import required modules
import random
from datetime import datetime

# 2 - create subjects
subjects = [
    "Sharukh Khan",
    "Jimmy Shergill",
    "Nirmala Sitharaman",
    "A Mumbai Cat",
    "Prime Minister Modi",
    "Auto Rickshaw Driver from Delhi"
]

# 3 - create actions
actions = [
    "launches",
    "cancels",
    "dances with",
    "eats",
    "declares war on",
    "orders",
    "celebrates"
]

# 4 - create places or things
place_or_things = [
    "at Red Fort",
    "in Mumbai",
    "a plate of samosa",
    "inside parliament",
    "at Ganga Ghat",
    "during IPL match",
    "at India Gate"
]

# 5 - start the headline generation loop
while True:
    subject = random.choice(subjects)
    action = random.choice(actions)
    place_or_thing = random.choice(place_or_things)

    # Add timestamp and emojis
    timestamp = datetime.now().strftime("[%Y-%m-%d %H:%M:%S]")
    headline = f"{timestamp} 📰 BREAKING NEWS: {subject} {action} {place_or_thing} 😲"

    # Print headline
    print("\n" + headline)

    # Save to file using UTF-8 encoding
    with open("headlines_log.txt", "a", encoding="utf-8") as file:
        file.write(headline + "\n")

    # Ask user for input
    user_input = input("\nDo you want another headline? (yes/no) ").strip().lower()
    if user_input == "no":
        break

print("\nThanks for using FAKE NEWS HEADLINE GENERATOR. 🐍")
