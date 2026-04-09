import os

from groq import Groq

def build_prompt(text):
    return f"""   
You are a resume parser AI.

Extract the following details:
- Name
- Email
- Phone
- Skills (list)
- Education (list)
- Experience (list)

Return ONLY JSON in this format:
{{
  "name": "",
  "email": "",
  "phone": "",
  "skills": [],
  "education": [],
  "experience": []
}}

Resume:
{text}
"""

""" connects to the Groq AI service"""

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def parse_resume(text):
    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {"role": "user", "content": build_prompt(text)}
        ]
    )
    return response.choices[0].message.content