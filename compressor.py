from llm_client import call_llm

def compress_prompt(prompt):
    system_prompt = (
        "You are an expert in prompt engineering. "
        "Rewrite the user's prompt to be shorter, clearer, and more efficient "
        "while preserving the original meaning."
    )

    compressed = call_llm(system_prompt, prompt, temperature=0.3)
    return compressed

'''
Its the piece that actually takes a users prompt and turns it into a shorter, more efficient version using the AI model.
Original Prompt → compressor.py → Compressed Prompt

1. Imports your AI-calling function
from llm_client import call_llm

2. Defines a function compress_prompt()
def compress_prompt(prompt):

3. Builds a system prompt (instructions for the AI)
# system_prompt = (
#    "You are an expert in prompt engineering. "
#    "Rewrite the user's prompt to be shorter, clearer, and more efficient "
#    "while preserving the original meaning."
)

4. Sends the prompt to the model
compressed = call_llm(system_prompt, prompt, temperature=0.3)

5. Returns a compressed version of the original prompt
return compressed

Flow In This File:
# Function called
#     ↓
Create system_prompt
#     ↓
Send to call_llm()
#     ↓
AI generates compressed version
#     ↓
Return result

'''
