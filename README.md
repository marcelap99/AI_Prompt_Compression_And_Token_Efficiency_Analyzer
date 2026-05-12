# AI Prompt Compression And Token Efficiency Analyzer
Beginner-level AI Prompt Engineering project using Python and the OpenAI API.
This project demonstrates prompt efficiency optimization. By compressing prompts, we reduce token usage while maintaining output quality, which directly impacts cost and performance in real-world AI systems. It takes a long messy prompt uses an LLM to compress it. Then measures token count, compares output quality, and calculates cost difference.

<br>In this project I learned:
 - Prompt minimalism / efficiency
 - Token cost awareness
 - Effective / strategic engineering
 

## Project Overview
* Goal: To understand how to interact with a Large Language Model (LLM) using Python and OpenAI Api to design effective / strategic / economic prompting.

## What This App Does:
Takes a long / messy prompt sends it to the AI to compress (shorten + optimize it).
Then it estimates the token usage (before vs after).

Generate responses for:
 - Original prompt
 - Compressed prompt

Compares:
 - Length
 - Token count
 - Output quality (visually)

Prerequisites: Basic Python knowledge and an OpenAI API key, and basic knowledge of the Tiktoken OpenAI API Library. 

## Installation
* Install the OpenAI Library & Python Dotenv & Tiktoken Library: Open your terminal or command prompt, navigate to your project folder, and run the following: 
Use the package manager [pip] to install openai

```bash
python3 -m pip install openai python-dotenv tiktoken
```

## Usage
```python
import os
import tiktoken
from openai import OpenAI
from dotenv import load_dotenv
```

* Run from the terminal: 
```bash
  python3 app.py
```

* Interact: Follow the prompt in the terminal to enter a long messy prompt. 

## Example Interaction With AI Compression And Token Efficiency Analyzer

<img src="Prompt_Compressor_Token_Analyzer_I.png" style="width:100%; height:auto;" alt="Test Run AI Prompt Compression And Token Efficiency Analyzer">

Test Run AI Prompt Compression And Token Efficiency Analyzer I.

<img src="Prompt_Compressor_Token_Analyzer_II.png" style="width:100%; height:auto;" alt="Test Run AI Prompt Compression And Token Efficiency Analyzer">

Test Run AI Prompt Compression And Token Efficiency Analyzer II
