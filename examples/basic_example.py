#!/usr/bin/env python3
"""
Basic Claude Chatbot Example

The simplest possible working chatbot using Claude AI.
This example shows the minimal code needed to interact with Claude.

Perfect for beginners to understand the core concepts.

Usage:
    python examples/basic_example.py
"""

import os
from dotenv import load_dotenv
from anthropic import Anthropic

# Load environment variables from .env file
load_dotenv()

# Get API key from environment
api_key = os.getenv('ANTHROPIC_API_KEY')

# Initialize the Anthropic client
client = Anthropic(api_key=api_key)

# Send a single message to Claude
response = client.messages.create(
    model="claude-sonnet-4-5-20250929",  # The AI model to use
    max_tokens=1024,                      # Maximum length of response
    messages=[
        {
            "role": "user",
            "content": "Hello! Can you explain what you are in one sentence?"
        }
    ]
)

# Extract and print Claude's response
claude_response = response.content[0].text
print(f"Claude: {claude_response}")

# That's it! This is the minimal code to interact with Claude.
#
# To make it interactive, you would:
# 1. Add a loop to keep asking for user input
# 2. Store messages in a list (conversation history)
# 3. Send the full history with each request
#
# See chatbot.py for a complete implementation with conversation memory.
