# Darren KJ Fobissie Blese
from openai import OpenAI
from dotenv import load_dotenv
import os
import random
import re

load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=OPENAI_API_KEY)

fortunes = [
    "A surprise will find you when you stop looking for it.",
    "Your hard work is about to pay off in ways you didn't expect.",
    "A new friendship is closer than you think.",
    "The answer you've been searching for is already within you.",
    "Adventure is waiting just around the corner.",
    "Someone you trust will give you advice that changes everything.",
    "Your creativity will solve a problem others couldn't.",
    "Good things come to those who stay curious.",
]

used_fortunes = []

fortune_categories = {
    "friendship": "Focus your fortune on friendship and social connections.",
    "school": "Focus your fortune on school, learning, and academic life.",
    "adventure": "Focus your fortune on adventure, travel, and new experiences.",
    "general": "Give a general fortune about life.",
}

def count_tokens(text):
    return len(re.findall(r"\w+|[^\w\s]", text))

def get_temperature(level):
    if level == "1":
        return 0.2
    elif level == "2":
        return 0.7
    else:
        return 1.2

def get_fortune(prompt, temperature, category):
    available = [f for f in fortunes if f not in used_fortunes]
    if not available:
        used_fortunes.clear()
        available = fortunes[:]

    selected_fortune = random.choice(available)
    used_fortunes.append(selected_fortune)

    category_instruction = fortune_categories.get(category, fortune_categories["general"])

    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {
                "role": "system",
                "content": f"You are Zephyr, a mystical fortune teller. {category_instruction} Use this fortune as inspiration: '{selected_fortune}'. Keep your response under 2 sentences."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=temperature,
        max_tokens=80
    )
    return response.choices[0].message.content

print("🔮 Welcome to Zephyr the Fortune Teller! 🔮")
print("I see all, know all, and will reveal your destiny...\n")

while True:
    question = input("Ask your question (or type 'quit' to exit): ")
    if question.lower() == "quit":
        print("May the stars guide your path. Farewell!")
        break

    token_count = count_tokens(question)
    print(f"(Your question had {token_count} tokens)\n")

    print("Choose your category:")
    print("  friendship | school | adventure | general")
    category = input("Category: ").lower()
    if category not in fortune_categories:
        category = "general"

    print("\nChoose your fortune style:")
    print("  1 - Predictable")
    print("  2 - Creative")
    print("  3 - Wild")
    level = input("Style (1/2/3): ")

    temperature = get_temperature(level)
    fortune = get_fortune(question, temperature, category)
    print(f"\n✨ Zephyr speaks: {fortune}\n")