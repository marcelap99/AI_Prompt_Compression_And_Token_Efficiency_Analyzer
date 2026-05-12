import tiktoken

def count_tokens(text, model="gpt-4o-mini"):
    try:
        encoding = tiktoken.encoding_for_model(model)
    except KeyError:
        encoding = tiktoken.get_encoding("cl100k_base")

    tokens = encoding.encode(text)
    return len(tokens)


'''
#  Big Picture: What This File Does:
- Uses the tiktoken library
- Converts text into tokens (how AI models read text)
- Counts how many tokens a piece of text uses
- Returns that number

Import the Tokenizer Library: import tiktoken
This imports the tiktoken library, which is used to:
- tokenize text (break it into pieces)
- match how OpenAI models count tokens.

# Define the Function: def count_tokens(text, model="gpt-4o-mini"):
text = The input string you want to analyze.
Default model name = model="gpt-4o-mini"

# Try to Get Model-Specific Encoding
try:
    encoding = tiktoken.encoding_for_model(model)
Attempts to get the correct tokenizer for the specified model.

# Handle Errors (Fallback)
except KeyError:
    encoding = tiktoken.get_encoding("cl100k_base")
    
# Fallback encoding
"cl100k_base"
This is a general-purpose tokenizer used by many models.

# Encode the Text
tokens = encoding.encode(text)

# Return Token Count
return len(tokens)

Full Function Flow
Input text
     ↓
Select model encoding
     ↓
Fallback if needed
     ↓
Encode text into tokens
     ↓
Count tokens
     ↓
Return number

'''
