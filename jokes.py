"""Joke Generator — by Shabd Vyas."""
import random

JOKES = [
    "Why do programmers prefer dark mode? Because light attracts bugs!",
    "Why did the developer go broke? He used up all his cache!",
    "There are 10 types of people: those who understand binary and those who don't.",
    "Why do Java developers wear glasses? Because they don't C#!",
    "A SQL query walks into a bar and asks: 'Can I JOIN you?'",
]

if __name__ == "__main__":
    print(random.choice(JOKES))
