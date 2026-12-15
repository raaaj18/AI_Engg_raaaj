import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("GROQ_API_KEY environment variable is not set.")

client = Groq(api_key=my_api_key)
model = "openai/gpt-oss-120b"

def llm_ans(prompt):
    role = "user"
    message={
        "role": "user",
        "content": prompt
    }
    messages = [message]
    response = client.chat.completions.create(model=model,messages=messages)

    ans = response.choices[0].message.content
    return ans

bad_prompt = """
#ROLE:
You are a support assistant at a mobile/laptop company.
#TASK:
You have to classify the issue in a category.
#CONSTRAINTS:
- You have to classify the issue in one of the following categories:
  - Technical Issue
  - Return Issue
  - Billing Issue
#OUTPUT FORMAT:
- You have to output the category in one word only.Your answer should be in one of the categories mentioned above.
#EXAMPLE:
- Input: My phone is not charging properly.
- Output: Technical Issue
- Input: I want to return my laptop.
- Output: Return Issue
- Input: I was charged twice for my order.
- Output: Billing Issue

#FALLBACK:
- If the issue does not fall into any of the above categories, output "Other Issue".

This is my laptop.
My girlfriend is not turning up to meet me.
"""

print(llm_ans(bad_prompt))