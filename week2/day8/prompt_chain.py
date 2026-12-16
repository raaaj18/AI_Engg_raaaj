import os
from pathlib import Path
from time import sleep
from dotenv import load_dotenv
from groq import Groq
import re

load_dotenv()
my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("API key not found")

client = Groq(api_key=my_api_key)
model = "openai/gpt-oss-120b"

JD="""
We are hiring a Backend Developer.

Requirements:
- Strong Python
- FastAPI or Django
- PostgreSQL
- Docker
- AWS
- REST APIs
- 2+ years of experience
"""

RESUME = """
Name: Rahul Sharma

Experince: 
3 years as a Software Developer.

Skills: 
Python, FastAPI, MySQL, Docker,
REST APIs, Git

Projects:
Built a food delivery Backend using
FastAPI and MySQL.

Deployed applications using Docker.
"""

def ask_llm(system_prompt, user_prompt):
    sys_msg={
        "role": "system",
        "content": system_prompt
    }
    user_msg={
        "role": "user",
        "content": user_prompt
    }
    messages=[sys_msg,user_msg]
    response=client.chat.completions.create(model=model, messages=messages)
    answer=response.choices[0].message.content
    return answer

def step1_res_extract():
    system_prompt="""
    you are a professional HR assistant, extract the skills from the candidate's resume provided.
    Only return the skills no other information. Do not invent any skills by yourself.
    Don't give extra details or print it.
    """

    user_prompt=f""""
    Extract only the skills from this resume.
    {RESUME}
    """

    return ask_llm(system_prompt, user_prompt)

def step2_JD_extract():
    system_prompt="""
    you are a professional HR assistant, extract the skills from the Job Description provided.
    Only return the skills no other information. Do not invent any skills by yourself.
    Don't give extra details or print it.
    """

    user_prompt=f"""
    Extract only the skills from this JD.
    {JD}
    """

    return ask_llm(system_prompt, user_prompt)

def step3_match(candidate,jd):
    system_prompt="""
    you are a professional HR assistant. Compare the skills of the candidate and the skills reuqired in the JD and produce a final score 
    between 1 and 100. Also produce a short vedict whether the candidate is fit for the role or not. Write in simple english, do not include "*" signs tohighlight something.
    """

    user_prompt=f"""
    Comapre and match the skills
    JD:
    {jd}
    Candidate:
    {candidate}
    """

    return ask_llm(system_prompt, user_prompt)

candidate = step1_res_extract()
sleep(2)
jd = step2_JD_extract()
sleep(2)
score = step3_match(candidate,jd)
print(score)