import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def call_llm(system_prompt, user_prompt, temperature=0.5):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        temperature=temperature,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ]
    )

    return response.choices[0].message.content


'''

sends prompts → gets AI responses → returns text to your app
import statments for pyhton os, openai api, python dotenv for env api key security
create openai client object: client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
define main function: def call_llm(system_prompt, user_prompt, temperature=0.5):
system_prompt : Controls AI behavior
user_prompt : The actual content to process
temperature=0.5 / Controls randomness
Send Request to the AI : response = client.chat.completions.create(
Choose Model : model="gpt-4o-mini",
Set Temperature : temperature=temperature,
Define Messages (Very Important) : messages=[
python list (array) holding two python dictionaries (obj) - this is how to structure input
to the AI. Both are combined then sent to the AI.
System Message : {"role": "system", "content": system_prompt},
User Message : {"role": "user", "content": user_prompt}
Extract the Response : return response.choices[0].message.content
response structure:
#response
# ├── choices
# │    └── [0]
# │         └── message
# │              └── content

'''
