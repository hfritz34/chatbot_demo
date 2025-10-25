#!/usr/bin/env python3
"""
Streaming Response Example

This example demonstrates how to use streaming responses from Claude,
which allows you to display text as it's being generated rather than
waiting for the complete response.

This creates a more interactive "typing" effect that feels more natural
and responsive to users.

Usage:
    python examples/streaming_example.py
"""

import os
import sys
import time
from dotenv import load_dotenv
from anthropic import Anthropic

# Load environment variables
load_dotenv()

# Get API key
api_key = os.getenv('ANTHROPIC_API_KEY')

# Initialize client
client = Anthropic(api_key=api_key)

print("=" * 70)
print("Streaming Response Example")
print("=" * 70)
print()
print("Watch as Claude's response appears word-by-word in real-time!")
print("This is more engaging than waiting for the full response.")
print()
print("-" * 70)
print()

# Prepare a message
message = "Explain what streaming responses are and why they're useful, in about 3 sentences."

print(f"You: {message}\n")
print("Claude: ", end="", flush=True)

# Use the streaming API
# The 'with' statement ensures proper cleanup
with client.messages.stream(
    model="claude-sonnet-4-5-20250929",
    max_tokens=1024,
    messages=[{"role": "user", "content": message}]
) as stream:
    # Iterate over the stream and print each text chunk as it arrives
    for text in stream.text_stream:
        print(text, end="", flush=True)
        # Small delay to make the typing effect visible
        # Remove this in production for maximum speed
        time.sleep(0.01)

print("\n")
print("-" * 70)
print()

# ==============================================================================
# How Streaming Works
# ==============================================================================
#
# Non-streaming (default):
#   - Send request → Wait → Receive complete response → Display
#   - User sees nothing until the entire response is ready
#   - Simple but can feel slow for long responses
#
# Streaming:
#   - Send request → Receive chunks as they're generated → Display each chunk
#   - User sees text appearing in real-time
#   - Feels more responsive and interactive
#   - Better user experience, especially for long responses
#
# ==============================================================================

# Advanced streaming example with full message object access
print("Advanced Example: Accessing full streaming data")
print("-" * 70)
print()

print("You: Tell me a short joke.\n")
print("Claude: ", end="", flush=True)

# This version gives you access to the full streaming response
with client.messages.stream(
    model="claude-sonnet-4-5-20250929",
    max_tokens=200,
    messages=[{"role": "user", "content": "Tell me a short joke."}]
) as stream:
    # Stream the text
    for text in stream.text_stream:
        print(text, end="", flush=True)
        time.sleep(0.01)

    # After streaming completes, you can access the full response
    final_message = stream.get_final_message()

    # Display token usage
    print("\n")
    print("-" * 70)
    print(f"Tokens used: {final_message.usage.input_tokens} in, "
          f"{final_message.usage.output_tokens} out")
    print(f"Model: {final_message.model}")

print()
print("=" * 70)
print()

# ==============================================================================
# When to Use Streaming
# ==============================================================================
#
# Use streaming when:
#   ✓ Building interactive chat interfaces
#   ✓ Long responses are expected
#   ✓ You want to show progress to users
#   ✓ User experience is a priority
#
# Use non-streaming when:
#   ✓ Processing responses programmatically
#   ✓ You need the complete response before proceeding
#   ✓ Building batch processing systems
#   ✓ Responses are short
#
# ==============================================================================

print("💡 Tip: Streaming is perfect for chat applications where you want")
print("   users to see responses appearing in real-time, creating a more")
print("   natural conversation flow.")
print()
