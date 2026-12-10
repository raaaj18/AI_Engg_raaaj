import os
from dotenv import load_dotenv
from groq import Groq

# Load environment variables
load_dotenv()

# Get API key
my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("GROQ_API_KEY environment variable is not set.")

# Initialize Groq client
client = Groq(api_key=my_api_key)

# Model name (remove the trailing comma!)
model = "openai/gpt-oss-120b"

# User message
role = "user"
prompt = "Do you know Raj Harsh?"

message = {
    "role": role,
    "content": prompt
}

messages = [message]

# Generate response
response = client.chat.completions.create(
    model=model,
    messages=messages
)

# Print AI response
print("AI Response is:")
print(response.choices[0].message.content)