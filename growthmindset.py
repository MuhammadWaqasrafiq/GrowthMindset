import random
import time

growth_messages = [
    "Mistakes help you learn. Keep going!",
    "You can always improve with effort.",
    "Challenges make you stronger.",
    "Don't give up — great things take time!",
    "You're capable of amazing growth.",
    "Feedback is a gift — use it to grow.",
    "Every expert was once a beginner.",
    "Not yet doesn't mean never!",
    "With practice, anything is possible.",
    "Your brain grows when you try hard things!"
]

def growth_mindset():
    print("🌱 Welcome to the Growth Mindset Coach! 🌱")
    time.sleep(1)
    name = input("What's your name? ")
    
    print(f"\nHi {name}! Let's talk about your learning journey.")
    ability = input("What is something you're struggling with right now? ")

    print("\nThanks for sharing. Here's some motivation for you:\n")
    time.sleep(1)

    for i in range(5):
        message = random.choice(growth_messages)
        print(f"💡 {message}")
        time.sleep(1.5)

    print(f"\nRemember {name}, just because you can't do '{ability}' yet doesn't mean you never will. Keep learning and growing! 🌟")

if __name__ == "__main__":
    growth_mindset()
