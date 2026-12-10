import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("GROQ_API_KEY environment variable is not set.")

client = Groq(api_key=my_api_key)

model = "openai/gpt-oss-120b"
role = "user"

from pydantic import BaseModel
class Ticket(BaseModel):
    name: str
    email: str
    product: str
    issue: str

schema = Ticket.model_json_schema()

response_format={
    "type": "json_object"
}

system_prompt=f"""
Extract the personal information from the ticket strictly based on this schema and give me a json output.
{schema}
"""

message_system={
    "role": "system",
    "content": system_prompt
}

text = "Hello, My name is Raj Harsh, I have purchased an iphone 17 pro fromyour store." \
"It stopped working after 2 days. I live in Delhi. My email id is raj.harsh@example.com. My contact number is +91-9876543210."
prompt = f"""
This is a customer information, Please extract the personal information from it.
{text}
"""

message = {
    "role": role,
    "content": prompt
}

messages = [message_system, message]

# Generate response
response = client.chat.completions.create(model=model,messages=messages,response_format=response_fromat)

answer = response.choices[0].message.content
# print(answer)

#Isko Padhege kaise
import json
raw_json = answer
data_file = json.loads(raw_json)
ticket = Ticket(**data_file)

print(ticket.name)
print(ticket.email)
print(ticket.product)
print(ticket.issue)