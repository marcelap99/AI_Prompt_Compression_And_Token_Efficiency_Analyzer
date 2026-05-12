from compressor import compress_prompt
from llm_client import call_llm
from token_utils import count_tokens


def main():
    print("=== Prompt Compression & Token Efficiency Analyzer ===\n")

    # Step 1: Get user prompt
    user_prompt = input("Enter a long or messy prompt:\n")

    # Step 2: Count original tokens
    original_tokens = count_tokens(user_prompt)

    print(f"\nOriginal Token Count: {original_tokens}")

    # Step 3: Compress prompt
    compressed_prompt = compress_prompt(user_prompt)

    print("\n--- Compressed Prompt ---\n")
    print(compressed_prompt)

    # Step 4: Count compressed tokens
    compressed_tokens = count_tokens(compressed_prompt)

    print(f"\nCompressed Token Count: {compressed_tokens}")

    # Step 5: Generate responses
    print("\n--- Response (Original Prompt) ---\n")
    original_response = call_llm("You are a helpful assistant.", user_prompt)
    print(original_response)

    print("\n--- Response (Compressed Prompt) ---\n")
    compressed_response = call_llm("You are a helpful assistant.", compressed_prompt)
    print(compressed_response)

    # Step 6: Compare efficiency
    savings = original_tokens - compressed_tokens

    print("\n=== Efficiency Summary ===")
    print(f"Token Reduction: {savings}")
    print(f"Percentage Reduction: {(savings / original_tokens) * 100:.2f}%")


if __name__ == "__main__":
    main()



'''

# This file orchestrates three core modules:
compressor.py     → rewrites prompt
token_utils.py    → counts tokens
llm_client.py     → gets AI responses

# Import Modules: 
from compressor import compress_prompt - Imports your compression function. This is what shortens the prompt.
from llm_client import call_llm - Imports the function that: sends prompts to the AI,
returns responses.
from token_utils import count_tokens - Imports your token counter. This is what makes your project an analyzer.

# Define Main Function - def main(): This contains your entire program logic.
Print Title - print("=== Prompt Compression & Token Efficiency Analyzer ===\n")
Get User Input - user_prompt = input("Enter a long or messy prompt:\n")
Count Original Tokens - original_tokens = count_tokens(user_prompt)
Counts how many tokens the original prompt uses.
Compress Prompt - compressed_prompt = compress_prompt(user_prompt)
Calls your compressor: Original → AI → Shorter version
Count Compressed Tokens - compressed_tokens = count_tokens(compressed_prompt)
Counts tokens again—but for the shorter prompt.
Generate AI Responses - Original Prompt Response
print("\n--- Response (Original Prompt) ---\n")
original_response = call_llm("You are a helpful assistant.", user_prompt)
print(original_response)
This sends the original prompt to the AI.
Compressed Prompt Response - print("\n--- Response (Compressed Prompt) ---\n")
compressed_response = call_llm("You are a helpful assistant.", compressed_prompt)
print(compressed_response)
This sends the compressed prompt to the AI.
Compare Efficiency - savings = original_tokens - compressed_tokens
Calculates token reduction.
Calculate percentage reduction - print(f"Percentage Reduction: {(savings / original_tokens) * 100:.2f}%")
:.2f - Formats number to 2 decimal places.

# Program Entry Point:
if __name__ == "__main__":
    main()
This ensures the program runs only when executed directly.

# Full Execution Flow:
1. Program starts
2. User enters prompt
3. Count original tokens
4. Compress prompt using AI
5. Count compressed tokens
6. Generate AI response (original)
7. Generate AI response (compressed)
8. Calculate token savings
9. Display results

app.py (this file)
   ↓
compressor.py → shortens prompt
   ↓
token_utils.py → counts tokens
   ↓
llm_client.py → gets AI responses

'''
