#!/usr/bin/env python3
"""
Claude Chatbot with Conversation Memory

A simple but powerful chatbot using Claude AI that maintains conversation history,
allowing Claude to remember and reference earlier parts of your conversation.

Features:
- Persistent conversation memory throughout the session
- Save conversations to timestamped files
- Multiple commands for managing the conversation
- Token usage tracking and cost estimation
- User-friendly interface with color output

Usage:
    python chatbot.py

Available Commands:
    quit/exit  - End the conversation (with option to save)
    clear      - Clear conversation history and start fresh
    save       - Save conversation to a timestamped file
    count      - Show number of messages in conversation
    help       - Display available commands
    history    - Show a summary of the conversation
    cost       - Show estimated cost of current session

Author: Workshop Demonstration for Ohio State University
"""

import os
import sys
from datetime import datetime
from typing import List, Dict, Optional
from dotenv import load_dotenv

# Try to import colorama for colored output (gracefully degrade if not available)
try:
    from colorama import init, Fore, Style
    init(autoreset=True)
    COLOR_AVAILABLE = True
except ImportError:
    COLOR_AVAILABLE = False
    # Create dummy color constants
    class Fore:
        GREEN = YELLOW = RED = BLUE = CYAN = MAGENTA = RESET = ""
    class Style:
        BRIGHT = RESET_ALL = ""

try:
    from anthropic import Anthropic, APIError, AuthenticationError
except ImportError:
    print("Error: anthropic package not installed")
    print("Run: pip install -r requirements.txt")
    sys.exit(1)


# ============================================================================
# Configuration Constants
# ============================================================================

# Claude model to use (Sonnet 4.5 is a good balance of quality and cost)
MODEL = "claude-sonnet-4-5-20250929"

# Maximum tokens for Claude's responses (higher = longer responses, more cost)
MAX_TOKENS = 1024

# System prompt - defines Claude's personality and behavior
SYSTEM_PROMPT = """You are a helpful, friendly, and knowledgeable AI assistant.
You maintain context throughout conversations and can reference earlier parts of our discussion.
Keep your responses conversational, clear, and helpful. If you're unsure about something, say so.
Remember details the user shares and use them to provide more personalized assistance."""

# Pricing for Claude Sonnet 4.5 (as of January 2025)
# Check latest pricing at: https://www.anthropic.com/pricing
INPUT_COST_PER_MTOK = 3.00   # $3 per million input tokens
OUTPUT_COST_PER_MTOK = 15.00  # $15 per million output tokens


# ============================================================================
# Global Variables
# ============================================================================

# Conversation history - list of message dictionaries
# Each message has: {"role": "user" or "assistant", "content": "text"}
conversation_history: List[Dict[str, str]] = []

# Token tracking for cost estimation
total_input_tokens = 0
total_output_tokens = 0


# ============================================================================
# Helper Functions
# ============================================================================

def colorize(text: str, color: str, bright: bool = False) -> str:
    """
    Add color to text if colorama is available.

    Args:
        text: The text to colorize
        color: Color from Fore class (e.g., Fore.GREEN)
        bright: Whether to make the text bright/bold

    Returns:
        Colored text string (or plain text if colorama unavailable)
    """
    if not COLOR_AVAILABLE:
        return text
    style = Style.BRIGHT if bright else ""
    return f"{style}{color}{text}{Style.RESET_ALL}"


def print_separator(char: str = "=", length: int = 70):
    """Print a separator line."""
    print(colorize(char * length, Fore.BLUE))


def print_welcome():
    """Display welcome message and instructions."""
    print_separator()
    print(colorize("  Claude Chatbot with Conversation Memory", Fore.CYAN, bright=True))
    print_separator()
    print()
    print(f"Welcome! I'm Claude, your AI assistant. I'll remember our conversation")
    print(f"throughout this session, so feel free to reference earlier topics.")
    print()
    print(colorize("Available Commands:", Fore.YELLOW, bright=True))
    print(f"  • {colorize('help', Fore.GREEN)}     - Show available commands")
    print(f"  • {colorize('clear', Fore.GREEN)}    - Clear conversation history")
    print(f"  • {colorize('save', Fore.GREEN)}     - Save conversation to file")
    print(f"  • {colorize('count', Fore.GREEN)}    - Show message count")
    print(f"  • {colorize('history', Fore.GREEN)}  - View conversation summary")
    print(f"  • {colorize('cost', Fore.GREEN)}     - Show estimated session cost")
    print(f"  • {colorize('quit', Fore.GREEN)}     - Exit chatbot")
    print()
    print_separator()
    print()


def display_help():
    """Display help information about available commands."""
    print()
    print(colorize("Available Commands:", Fore.YELLOW, bright=True))
    print()
    print(f"  {colorize('quit', Fore.GREEN)} or {colorize('exit', Fore.GREEN)}")
    print(f"      End the conversation. You'll be prompted to save before exiting.")
    print()
    print(f"  {colorize('clear', Fore.GREEN)}")
    print(f"      Clear the conversation history and start fresh. Cannot be undone!")
    print()
    print(f"  {colorize('save', Fore.GREEN)}")
    print(f"      Save the current conversation to a timestamped file.")
    print(f"      Files are saved as: conversation_YYYYMMDD_HHMMSS.txt")
    print()
    print(f"  {colorize('count', Fore.GREEN)}")
    print(f"      Display the number of messages in the current conversation.")
    print()
    print(f"  {colorize('history', Fore.GREEN)}")
    print(f"      Show a summary of all messages in the conversation.")
    print()
    print(f"  {colorize('cost', Fore.GREEN)}")
    print(f"      Display token usage and estimated cost for this session.")
    print()
    print(f"  {colorize('help', Fore.GREEN)}")
    print(f"      Display this help message.")
    print()


def save_conversation() -> Optional[str]:
    """
    Save the conversation history to a timestamped file.

    Returns:
        Optional[str]: The filename if saved successfully, None otherwise
    """
    if not conversation_history:
        print(colorize("No conversation to save yet!", Fore.YELLOW))
        return None

    # Create filename with timestamp
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"conversation_{timestamp}.txt"

    try:
        with open(filename, 'w', encoding='utf-8') as f:
            # Write header
            f.write("=" * 70 + "\n")
            f.write("Claude Chatbot Conversation Log\n")
            f.write("=" * 70 + "\n\n")
            f.write(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"Model: {MODEL}\n")
            f.write(f"Messages: {len(conversation_history)}\n")
            f.write(f"Total Input Tokens: {total_input_tokens}\n")
            f.write(f"Total Output Tokens: {total_output_tokens}\n")

            # Calculate cost
            input_cost = (total_input_tokens / 1_000_000) * INPUT_COST_PER_MTOK
            output_cost = (total_output_tokens / 1_000_000) * OUTPUT_COST_PER_MTOK
            total_cost = input_cost + output_cost
            f.write(f"Estimated Cost: ${total_cost:.6f}\n")
            f.write("\n" + "=" * 70 + "\n\n")

            # Write conversation
            for i, msg in enumerate(conversation_history, 1):
                role = msg['role'].upper()
                content = msg['content']

                f.write(f"[Message {i}] {role}:\n")
                f.write("-" * 70 + "\n")
                f.write(f"{content}\n")
                f.write("\n")

            # Write footer
            f.write("=" * 70 + "\n")
            f.write("End of conversation\n")
            f.write("=" * 70 + "\n")

        print(colorize(f"✓ Conversation saved to: {filename}", Fore.GREEN))
        return filename

    except IOError as e:
        print(colorize(f"✗ Error saving conversation: {e}", Fore.RED))
        return None


def display_message_count():
    """Display the number of messages in the conversation."""
    count = len(conversation_history)
    user_count = sum(1 for msg in conversation_history if msg['role'] == 'user')
    assistant_count = sum(1 for msg in conversation_history if msg['role'] == 'assistant')

    print()
    print(colorize(f"Conversation Statistics:", Fore.CYAN, bright=True))
    print(f"  Total messages: {count}")
    print(f"  Your messages: {user_count}")
    print(f"  Claude's messages: {assistant_count}")
    print()


def display_history():
    """Display a summary of the conversation history."""
    if not conversation_history:
        print(colorize("No conversation history yet. Start chatting!", Fore.YELLOW))
        return

    print()
    print(colorize("Conversation History:", Fore.CYAN, bright=True))
    print_separator("-")

    for i, msg in enumerate(conversation_history, 1):
        role = "You" if msg['role'] == 'user' else "Claude"
        content = msg['content']

        # Truncate long messages for summary
        if len(content) > 100:
            content = content[:97] + "..."

        color = Fore.GREEN if msg['role'] == 'user' else Fore.MAGENTA
        print(f"{i}. {colorize(role, color, bright=True)}: {content}")

    print_separator("-")
    print()


def display_cost():
    """Display token usage and estimated cost."""
    if total_input_tokens == 0 and total_output_tokens == 0:
        print(colorize("No API calls made yet. Start chatting!", Fore.YELLOW))
        return

    # Calculate costs
    input_cost = (total_input_tokens / 1_000_000) * INPUT_COST_PER_MTOK
    output_cost = (total_output_tokens / 1_000_000) * OUTPUT_COST_PER_MTOK
    total_cost = input_cost + output_cost

    print()
    print(colorize("Token Usage & Cost Estimate:", Fore.CYAN, bright=True))
    print_separator("-")
    print(f"  Input tokens:  {total_input_tokens:,} (${input_cost:.6f})")
    print(f"  Output tokens: {total_output_tokens:,} (${output_cost:.6f})")
    print(f"  Total cost:    {colorize(f'${total_cost:.6f}', Fore.GREEN, bright=True)}")
    print()
    print(f"  Model: {MODEL}")
    print(f"  Input rate:  ${INPUT_COST_PER_MTOK}/million tokens")
    print(f"  Output rate: ${OUTPUT_COST_PER_MTOK}/million tokens")
    print_separator("-")
    print()


def clear_history():
    """Clear the conversation history after confirmation."""
    global conversation_history, total_input_tokens, total_output_tokens

    if not conversation_history:
        print(colorize("Conversation is already empty.", Fore.YELLOW))
        return

    # Ask for confirmation
    print()
    response = input(colorize("Are you sure you want to clear the conversation? (yes/no): ",
                             Fore.YELLOW)).strip().lower()

    if response in ['yes', 'y']:
        conversation_history = []
        total_input_tokens = 0
        total_output_tokens = 0
        print(colorize("✓ Conversation cleared. Starting fresh!", Fore.GREEN))
    else:
        print(colorize("Clear cancelled.", Fore.CYAN))
    print()


def quit_chatbot():
    """Handle quitting the chatbot with option to save."""
    global conversation_history

    print()

    if conversation_history:
        response = input(colorize("Would you like to save this conversation before exiting? (yes/no): ",
                                 Fore.YELLOW)).strip().lower()

        if response in ['yes', 'y']:
            save_conversation()

    print()
    print(colorize("Thanks for chatting! Goodbye! 👋", Fore.CYAN, bright=True))
    print()
    sys.exit(0)


def send_message(client: Anthropic, user_message: str) -> Optional[str]:
    """
    Send a message to Claude and get a response.

    Args:
        client: The Anthropic client instance
        user_message: The user's message

    Returns:
        Optional[str]: Claude's response, or None if an error occurred
    """
    global conversation_history, total_input_tokens, total_output_tokens

    # Add user message to history
    conversation_history.append({
        "role": "user",
        "content": user_message
    })

    # Show loading indicator
    print(colorize("\nClaude is thinking...", Fore.CYAN))

    try:
        # Send request with full conversation history
        response = client.messages.create(
            model=MODEL,
            max_tokens=MAX_TOKENS,
            system=SYSTEM_PROMPT,
            messages=conversation_history
        )

        # Extract response text
        assistant_message = response.content[0].text

        # Add assistant's response to history
        conversation_history.append({
            "role": "assistant",
            "content": assistant_message
        })

        # Update token counts
        total_input_tokens += response.usage.input_tokens
        total_output_tokens += response.usage.output_tokens

        return assistant_message

    except AuthenticationError:
        print(colorize("\n✗ Authentication failed. Please check your API key.", Fore.RED))
        print(colorize("  Run 'python test_api.py' to verify your setup.", Fore.YELLOW))
        # Remove the user message we just added since the call failed
        conversation_history.pop()
        return None

    except APIError as e:
        print(colorize(f"\n✗ API error: {e}", Fore.RED))
        # Remove the user message we just added since the call failed
        conversation_history.pop()
        return None

    except Exception as e:
        print(colorize(f"\n✗ Unexpected error: {e}", Fore.RED))
        # Remove the user message we just added since the call failed
        conversation_history.pop()
        return None


def main():
    """Main chatbot loop."""
    # Load environment variables
    load_dotenv()

    # Get API key
    api_key = os.getenv('ANTHROPIC_API_KEY')
    if not api_key:
        print(colorize("Error: ANTHROPIC_API_KEY not found in environment", Fore.RED))
        print(colorize("Please run 'python test_api.py' to set up your API key", Fore.YELLOW))
        sys.exit(1)

    # Initialize Anthropic client
    try:
        client = Anthropic(api_key=api_key)
    except Exception as e:
        print(colorize(f"Error initializing client: {e}", Fore.RED))
        sys.exit(1)

    # Display welcome message
    print_welcome()

    # Main conversation loop
    while True:
        try:
            # Get user input
            user_input = input(colorize("You: ", Fore.GREEN, bright=True)).strip()

            # Handle empty input
            if not user_input:
                continue

            # Convert to lowercase for command checking
            command = user_input.lower()

            # Handle commands
            if command in ['quit', 'exit']:
                quit_chatbot()

            elif command == 'clear':
                clear_history()
                continue

            elif command == 'save':
                save_conversation()
                print()
                continue

            elif command == 'count':
                display_message_count()
                continue

            elif command == 'help':
                display_help()
                continue

            elif command == 'history':
                display_history()
                continue

            elif command == 'cost':
                display_cost()
                continue

            # Regular chat message
            response = send_message(client, user_input)

            if response:
                # Display Claude's response
                print()
                print(colorize("Claude: ", Fore.MAGENTA, bright=True) + response)
                print()
                print_separator("-", 70)
                print()

        except KeyboardInterrupt:
            # Handle Ctrl+C gracefully
            print("\n")
            quit_chatbot()

        except EOFError:
            # Handle Ctrl+D gracefully
            print("\n")
            quit_chatbot()


if __name__ == "__main__":
    main()
