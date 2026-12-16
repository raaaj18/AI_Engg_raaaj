import os
from pathlib import Path
from time import sleep
import re
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("GROQ_API_KEY environment variable is not set.")

client = Groq(api_key=my_api_key)
model = "openai/gpt-oss-120b"

#tools
def get_prod_price(product):
    if product == "iphone 17":
        return 1000
    elif product == "iphone 15":
        return 500
    else:
        return 0

def calculator(expression):
    try:
        return eval(expression)
    except:
        return "Calculation Error!"

tools = {
    "get_prod_price": get_prod_price,
    "calculator": calculator
}

system_prompt = """
You are a shopping assistant at a mobile/laptop company.

You have these following tools:

get_prod_price(product)
calculator(expression)
IMPORTANT:
Call these tools exactly like the below example

Action: get_prod_price("iphone 17")
Action: calculator("5000 - 1000")

Never write:
get_prod_price(product="iphone 17")

Never write:
calculator(expression="5000 - 1000")

Follow these rules :

Perfrom the every steps strictly and clearly by taking the details listed above :

1. Decide what you need to do next.
2. Call ONLY ONE tool at a time.
3. Give me the detail of what thought, action and observation you did using the data above, dont generate your own thinking of answers.
4. After writing an Action, STOP immediately.
5. Striclty never guess or invent a tool result.
6. Wait until you receive an Observation.
7. Then decide your next action.
8. When the task is complete, at last you have to give the Final Answer.

Format: 

Thought: what you need to do
Action: tool_name(argument)

When finished:

Final answer: your answer
"""

def run_agent(question):

    messages = [
        {
            "role": "system",
            "content": system_prompt
        },
        {
            "role": "user",
            "content": question
        }
    ]

    for step in range(5):

        print("\n___________________")
        print("Step",step + 1)
        print("\n___________________")

        response = client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=0
        )

        answer = response.choices[0].message.content

        print(answer)

        #Agent has finished the task
        if "Final answer:" in answer:
            break

        #Find the Action
        match = re.search(
            r"Action:\s*(\w+)\((.*)\)", 
            answer
        )

        if match:
            tool_name = match.group(1)

            tool_input = match.group(2)

            tool_input = tool_input.strip()

            tool_input = tool_input.strip('"')

            if tool_name in tools:
                tool = tools[tool_name]
                observation = tool(tool_input)
            else:
                observation = "Tool  not found."

            print("Observation:", observation)

            #Add the LLM response to the memory
            messages.append({
                    "role": "assistant",
                    "content": answer
                })

            #Give tool result back to the LLM
            messages.append({
                    "role": "user",
                    "content": 
                        "Observation:" 
                        + str(observation)
                })
            
            sleep(5)




prompt = """
I have 5000 ruppees. What is the price of an iphone 17?
and how much money will I have left?
"""
run_agent(prompt)