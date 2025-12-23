# Please install OpenAI SDK first: `pip3 install openai`
import os
from vocab_extractor import extract_strict_set, extract_focus_subset
from openai import OpenAI
from dotenv import load_dotenv
from utils import format_system_prompt


load_dotenv()

client = OpenAI(api_key=os.environ.get('DEEPSEEK_API_KEY'), base_url="https://api.deepseek.com")

# Define word sets
strict_word_set = extract_strict_set()
focus_sub_set = extract_focus_subset("L2")

# Load and format the system prompt
system_prompt = format_system_prompt(strict_word_set, focus_sub_set)

messages = [
    {"role": "system", "content": system_prompt},
    {"role": "user", "content": "Hello"},
]


while True:
    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=messages,
        stream=False
    )

    messages.append({"role": "assistant", "content": response.choices[0].message.content})

    print("Li Laoshi: ", messages[-1]["content"])

    user_input = input("Student: ")
    if user_input == "n":
        break
    else:
        messages.append({"role": "user", "content": user_input})