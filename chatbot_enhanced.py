#!/usr/bin/env python3
"""
Enhanced Claude Chatbot with Advanced Features

An advanced chatbot using Claude AI with comprehensive conversation management,
multiple export formats, system prompt customization, and detailed analytics.

Additional Features Beyond Basic Chatbot:
- Class-based architecture for better organization
- Multiple save formats (txt, json, markdown)
- Conversation statistics and analytics
- System prompt customization with presets
- Temperature adjustment
- Conversation search functionality
- Message editing and undo capabilities
- Conversation branching (save/restore states)

Usage:
    python chatbot_enhanced.py

Author: Workshop Demonstration for Ohio State University
"""

import os
import sys
import json
from datetime import datetime
from typing import List, Dict, Optional, Tuple
from dataclasses import dataclass, asdict
from dotenv import load_dotenv

try:
    from colorama import init, Fore, Style
    init(autoreset=True)
    COLOR_AVAILABLE = True
except ImportError:
    COLOR_AVAILABLE = False
    class Fore:
        GREEN = YELLOW = RED = BLUE = CYAN = MAGENTA = WHITE = RESET = ""
    class Style:
        BRIGHT = RESET_ALL = ""

try:
    from anthropic import Anthropic, APIError, AuthenticationError
except ImportError:
    print("Error: anthropic package not installed")
    print("Run: pip install -r requirements.txt")
    sys.exit(1)


# ============================================================================
# Data Classes
# ============================================================================

@dataclass
class Message:
    """Represents a single message in the conversation."""
    role: str
    content: str
    timestamp: str
    tokens_in: int = 0
    tokens_out: int = 0

    def to_dict(self) -> dict:
        """Convert to dictionary for API calls."""
        return {"role": self.role, "content": self.content}


@dataclass
class ConversationStats:
    """Statistics about the current conversation."""
    message_count: int
    user_message_count: int
    assistant_message_count: int
    total_input_tokens: int
    total_output_tokens: int
    total_cost: float
    session_start: str
    model: str


# ============================================================================
# System Prompt Presets
# ============================================================================

SYSTEM_PROMPTS = {
    "default": """You are a helpful, friendly, and knowledgeable AI assistant.
You maintain context throughout conversations and can reference earlier parts of our discussion.
Keep your responses conversational, clear, and helpful.""",

    "professional": """You are a professional AI assistant focused on providing clear,
concise, and accurate information. Maintain a formal tone while being approachable.
Focus on efficiency and practical solutions.""",

    "casual": """You are a friendly and casual AI assistant. Feel free to be conversational,
use appropriate humor, and show personality. Keep things relaxed but still helpful and informative.""",

    "technical": """You are a technical AI assistant specialized in providing detailed,
accurate technical information. Include relevant technical details, code examples when appropriate,
and precise terminology. Assume the user has technical knowledge.""",

    "educational": """You are an educational AI assistant focused on helping people learn.
Explain concepts clearly, provide examples, break down complex topics, and encourage questions.
Be patient and thorough in your explanations.""",

    "creative": """You are a creative AI assistant that helps with brainstorming, creative writing,
and innovative thinking. Feel free to be imaginative and suggest unconventional ideas while
remaining helpful and constructive."""
}


# ============================================================================
# ChatBot Class
# ============================================================================

class ChatBot:
    """Enhanced chatbot with advanced conversation management features."""

    def __init__(self, api_key: str, model: str = "claude-sonnet-4-5-20250929"):
        """
        Initialize the chatbot.

        Args:
            api_key: Anthropic API key
            model: Claude model to use
        """
        self.client = Anthropic(api_key=api_key)
        self.model = model
        self.messages: List[Message] = []
        self.system_prompt = SYSTEM_PROMPTS["default"]
        self.max_tokens = 1024
        self.temperature = 1.0
        self.session_start = datetime.now().isoformat()

        # Pricing (as of January 2025)
        self.input_cost_per_mtok = 3.00
        self.output_cost_per_mtok = 15.00

        # Conversation branches for state management
        self.branches: Dict[str, List[Message]] = {}
        self.current_branch = "main"

    def send_message(self, content: str) -> Optional[str]:
        """
        Send a message and get a response.

        Args:
            content: The message content

        Returns:
            Optional[str]: Claude's response, or None if error occurred
        """
        # Create user message
        user_msg = Message(
            role="user",
            content=content,
            timestamp=datetime.now().isoformat()
        )
        self.messages.append(user_msg)

        try:
            # Prepare messages for API (convert Message objects to dicts)
            api_messages = [msg.to_dict() for msg in self.messages]

            # Make API call
            response = self.client.messages.create(
                model=self.model,
                max_tokens=self.max_tokens,
                temperature=self.temperature,
                system=self.system_prompt,
                messages=api_messages
            )

            # Extract response
            assistant_content = response.content[0].text

            # Track token usage
            input_tokens = response.usage.input_tokens
            output_tokens = response.usage.output_tokens

            # Create assistant message
            assistant_msg = Message(
                role="assistant",
                content=assistant_content,
                timestamp=datetime.now().isoformat(),
                tokens_in=input_tokens,
                tokens_out=output_tokens
            )
            self.messages.append(assistant_msg)

            return assistant_content

        except AuthenticationError as e:
            print(self._colorize(f"\n✗ Authentication failed: {e}", Fore.RED))
            self.messages.pop()  # Remove failed user message
            return None

        except APIError as e:
            print(self._colorize(f"\n✗ API error: {e}", Fore.RED))
            self.messages.pop()  # Remove failed user message
            return None

        except Exception as e:
            print(self._colorize(f"\n✗ Unexpected error: {e}", Fore.RED))
            self.messages.pop()  # Remove failed user message
            return None

    def get_stats(self) -> ConversationStats:
        """Get conversation statistics."""
        user_msgs = sum(1 for msg in self.messages if msg.role == "user")
        assistant_msgs = sum(1 for msg in self.messages if msg.role == "assistant")
        total_in = sum(msg.tokens_in for msg in self.messages)
        total_out = sum(msg.tokens_out for msg in self.messages)

        input_cost = (total_in / 1_000_000) * self.input_cost_per_mtok
        output_cost = (total_out / 1_000_000) * self.output_cost_per_mtok
        total_cost = input_cost + output_cost

        return ConversationStats(
            message_count=len(self.messages),
            user_message_count=user_msgs,
            assistant_message_count=assistant_msgs,
            total_input_tokens=total_in,
            total_output_tokens=total_out,
            total_cost=total_cost,
            session_start=self.session_start,
            model=self.model
        )

    def clear_history(self):
        """Clear all conversation history."""
        self.messages = []
        self.session_start = datetime.now().isoformat()

    def undo_last_exchange(self):
        """Remove the last user-assistant exchange."""
        if len(self.messages) >= 2:
            self.messages.pop()  # Remove assistant message
            self.messages.pop()  # Remove user message
            return True
        return False

    def search_conversation(self, query: str) -> List[Tuple[int, Message]]:
        """
        Search for messages containing the query string.

        Args:
            query: Search term

        Returns:
            List of (index, message) tuples matching the query
        """
        query_lower = query.lower()
        results = []

        for i, msg in enumerate(self.messages):
            if query_lower in msg.content.lower():
                results.append((i, msg))

        return results

    def save_branch(self, branch_name: str):
        """Save current conversation state as a branch."""
        self.branches[branch_name] = self.messages.copy()

    def load_branch(self, branch_name: str) -> bool:
        """Load a saved conversation branch."""
        if branch_name in self.branches:
            self.messages = self.branches[branch_name].copy()
            return True
        return False

    def list_branches(self) -> List[str]:
        """Get list of saved branch names."""
        return list(self.branches.keys())

    def set_system_prompt(self, prompt_name: str) -> bool:
        """
        Set system prompt from presets.

        Args:
            prompt_name: Name of the preset prompt

        Returns:
            bool: True if successful
        """
        if prompt_name in SYSTEM_PROMPTS:
            self.system_prompt = SYSTEM_PROMPTS[prompt_name]
            return True
        return False

    def set_custom_system_prompt(self, prompt: str):
        """Set a custom system prompt."""
        self.system_prompt = prompt

    def set_temperature(self, temp: float) -> bool:
        """Set temperature (0.0 to 1.0)."""
        if 0.0 <= temp <= 2.0:
            self.temperature = temp
            return True
        return False

    def save_txt(self, filename: Optional[str] = None) -> Optional[str]:
        """Save conversation as text file."""
        if not self.messages:
            return None

        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"conversation_{timestamp}.txt"

        stats = self.get_stats()

        try:
            with open(filename, 'w', encoding='utf-8') as f:
                f.write("=" * 70 + "\n")
                f.write("Enhanced Claude Chatbot Conversation Log\n")
                f.write("=" * 70 + "\n\n")
                f.write(f"Session Start: {self.session_start}\n")
                f.write(f"Model: {self.model}\n")
                f.write(f"Messages: {stats.message_count}\n")
                f.write(f"Total Tokens: {stats.total_input_tokens + stats.total_output_tokens}\n")
                f.write(f"Estimated Cost: ${stats.total_cost:.6f}\n")
                f.write("\n" + "=" * 70 + "\n\n")

                for i, msg in enumerate(self.messages, 1):
                    role = msg.role.upper()
                    f.write(f"[{i}] {role} ({msg.timestamp}):\n")
                    f.write("-" * 70 + "\n")
                    f.write(f"{msg.content}\n\n")

                f.write("=" * 70 + "\n")

            return filename

        except IOError as e:
            print(self._colorize(f"Error saving file: {e}", Fore.RED))
            return None

    def save_json(self, filename: Optional[str] = None) -> Optional[str]:
        """Save conversation as JSON file."""
        if not self.messages:
            return None

        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"conversation_{timestamp}.json"

        stats = self.get_stats()

        data = {
            "metadata": {
                "session_start": self.session_start,
                "model": self.model,
                "system_prompt": self.system_prompt,
                "temperature": self.temperature,
                "max_tokens": self.max_tokens
            },
            "statistics": asdict(stats),
            "messages": [asdict(msg) for msg in self.messages]
        }

        try:
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2)
            return filename

        except IOError as e:
            print(self._colorize(f"Error saving file: {e}", Fore.RED))
            return None

    def save_markdown(self, filename: Optional[str] = None) -> Optional[str]:
        """Save conversation as Markdown file."""
        if not self.messages:
            return None

        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"conversation_{timestamp}.md"

        stats = self.get_stats()

        try:
            with open(filename, 'w', encoding='utf-8') as f:
                f.write("# Claude Chatbot Conversation\n\n")
                f.write("## Metadata\n\n")
                f.write(f"- **Session Start:** {self.session_start}\n")
                f.write(f"- **Model:** {self.model}\n")
                f.write(f"- **Messages:** {stats.message_count}\n")
                f.write(f"- **Total Tokens:** {stats.total_input_tokens + stats.total_output_tokens}\n")
                f.write(f"- **Estimated Cost:** ${stats.total_cost:.6f}\n\n")

                f.write("---\n\n")
                f.write("## Conversation\n\n")

                for msg in self.messages:
                    role = "**You**" if msg.role == "user" else "**Claude**"
                    f.write(f"### {role}\n\n")
                    f.write(f"*{msg.timestamp}*\n\n")
                    f.write(f"{msg.content}\n\n")
                    f.write("---\n\n")

            return filename

        except IOError as e:
            print(self._colorize(f"Error saving file: {e}", Fore.RED))
            return None

    def _colorize(self, text: str, color: str, bright: bool = False) -> str:
        """Add color to text if available."""
        if not COLOR_AVAILABLE:
            return text
        style = Style.BRIGHT if bright else ""
        return f"{style}{color}{text}{Style.RESET_ALL}"


# ============================================================================
# UI Functions
# ============================================================================

def colorize(text: str, color: str, bright: bool = False) -> str:
    """Add color to text if colorama is available."""
    if not COLOR_AVAILABLE:
        return text
    style = Style.BRIGHT if bright else ""
    return f"{style}{color}{text}{Style.RESET_ALL}"


def print_separator(char: str = "=", length: int = 70):
    """Print a separator line."""
    print(colorize(char * length, Fore.BLUE))


def print_welcome():
    """Display welcome message."""
    print_separator()
    print(colorize("  Enhanced Claude Chatbot", Fore.CYAN, bright=True))
    print_separator()
    print()
    print("Welcome! This is an enhanced chatbot with advanced features.")
    print()
    print(colorize("Type 'help' for available commands", Fore.YELLOW))
    print()
    print_separator()
    print()


def display_help():
    """Display comprehensive help."""
    print()
    print(colorize("=" * 70, Fore.BLUE))
    print(colorize("  ENHANCED CHATBOT COMMANDS", Fore.CYAN, bright=True))
    print(colorize("=" * 70, Fore.BLUE))
    print()

    commands = [
        ("Basic Commands", [
            ("help", "Show this help message"),
            ("quit / exit", "Exit the chatbot (with save prompt)"),
            ("clear", "Clear conversation history"),
        ]),
        ("Conversation Management", [
            ("count", "Show message count"),
            ("history", "View conversation summary"),
            ("search <query>", "Search conversation for text"),
            ("undo", "Remove last exchange"),
        ]),
        ("Saving & Export", [
            ("save", "Save as text file"),
            ("save json", "Save as JSON file"),
            ("save md", "Save as Markdown file"),
            ("save all", "Save in all formats"),
        ]),
        ("Analytics", [
            ("stats", "Show detailed statistics"),
            ("cost", "Show token usage and cost"),
        ]),
        ("Configuration", [
            ("system", "Show available system prompts"),
            ("system <name>", "Set system prompt preset"),
            ("temp <0.0-2.0>", "Adjust temperature"),
            ("settings", "Show current settings"),
        ]),
        ("Advanced", [
            ("branch save <name>", "Save conversation state"),
            ("branch load <name>", "Load conversation state"),
            ("branch list", "List saved branches"),
        ]),
    ]

    for category, cmds in commands:
        print(colorize(f"  {category}:", Fore.YELLOW, bright=True))
        for cmd, desc in cmds:
            print(f"    {colorize(cmd.ljust(20), Fore.GREEN)} {desc}")
        print()

    print(colorize("=" * 70, Fore.BLUE))
    print()


def display_stats(bot: ChatBot):
    """Display detailed statistics."""
    stats = bot.get_stats()

    print()
    print(colorize("=" * 70, Fore.BLUE))
    print(colorize("  CONVERSATION STATISTICS", Fore.CYAN, bright=True))
    print(colorize("=" * 70, Fore.BLUE))
    print()
    print(f"  Session Start:     {stats.session_start}")
    print(f"  Model:             {stats.model}")
    print(f"  Temperature:       {bot.temperature}")
    print(f"  Max Tokens:        {bot.max_tokens}")
    print()
    print(f"  Total Messages:    {stats.message_count}")
    print(f"  Your Messages:     {stats.user_message_count}")
    print(f"  Claude's Messages: {stats.assistant_message_count}")
    print()
    print(f"  Input Tokens:      {stats.total_input_tokens:,}")
    print(f"  Output Tokens:     {stats.total_output_tokens:,}")
    print(f"  Total Tokens:      {stats.total_input_tokens + stats.total_output_tokens:,}")
    print()
    print(f"  {colorize('Estimated Cost:', Fore.YELLOW)}    {colorize(f'${stats.total_cost:.6f}', Fore.GREEN, bright=True)}")
    print()
    print(colorize("=" * 70, Fore.BLUE))
    print()


def display_settings(bot: ChatBot):
    """Display current settings."""
    print()
    print(colorize("Current Settings:", Fore.CYAN, bright=True))
    print(f"  Model: {bot.model}")
    print(f"  Temperature: {bot.temperature}")
    print(f"  Max Tokens: {bot.max_tokens}")
    print(f"  System Prompt: {colorize('[Custom]' if bot.system_prompt not in SYSTEM_PROMPTS.values() else '[Preset]', Fore.YELLOW)}")
    print()


def main():
    """Main application loop."""
    # Load environment variables
    load_dotenv()

    api_key = os.getenv('ANTHROPIC_API_KEY')
    if not api_key:
        print(colorize("Error: ANTHROPIC_API_KEY not found", Fore.RED))
        print("Please run 'python test_api.py' to set up your API key")
        sys.exit(1)

    # Initialize chatbot
    try:
        bot = ChatBot(api_key)
    except Exception as e:
        print(colorize(f"Error initializing chatbot: {e}", Fore.RED))
        sys.exit(1)

    print_welcome()

    # Main loop
    while True:
        try:
            user_input = input(colorize("You: ", Fore.GREEN, bright=True)).strip()

            if not user_input:
                continue

            cmd = user_input.lower()

            # Command handling
            if cmd in ['quit', 'exit']:
                if bot.messages:
                    resp = input(colorize("Save conversation? (yes/no): ", Fore.YELLOW)).lower()
                    if resp in ['yes', 'y']:
                        bot.save_txt()
                        print(colorize("✓ Saved", Fore.GREEN))
                print(colorize("\nGoodbye! 👋\n", Fore.CYAN, bright=True))
                break

            elif cmd == 'help':
                display_help()

            elif cmd == 'clear':
                if bot.messages:
                    resp = input(colorize("Clear history? (yes/no): ", Fore.YELLOW)).lower()
                    if resp in ['yes', 'y']:
                        bot.clear_history()
                        print(colorize("✓ History cleared\n", Fore.GREEN))

            elif cmd == 'count':
                stats = bot.get_stats()
                print(f"\nMessages: {stats.message_count} ({stats.user_message_count} yours, {stats.assistant_message_count} Claude's)\n")

            elif cmd == 'history':
                print()
                for i, msg in enumerate(bot.messages, 1):
                    role = "You" if msg.role == "user" else "Claude"
                    preview = msg.content[:80] + "..." if len(msg.content) > 80 else msg.content
                    color = Fore.GREEN if msg.role == "user" else Fore.MAGENTA
                    print(f"{i}. {colorize(role, color)}: {preview}")
                print()

            elif cmd.startswith('search '):
                query = user_input[7:]
                results = bot.search_conversation(query)
                if results:
                    print(f"\nFound {len(results)} match(es):\n")
                    for idx, msg in results:
                        role = "You" if msg.role == "user" else "Claude"
                        print(f"[{idx+1}] {role}: {msg.content[:100]}...\n")
                else:
                    print(colorize(f"\nNo matches for '{query}'\n", Fore.YELLOW))

            elif cmd == 'undo':
                if bot.undo_last_exchange():
                    print(colorize("✓ Last exchange removed\n", Fore.GREEN))
                else:
                    print(colorize("Nothing to undo\n", Fore.YELLOW))

            elif cmd == 'save':
                filename = bot.save_txt()
                if filename:
                    print(colorize(f"✓ Saved to {filename}\n", Fore.GREEN))

            elif cmd == 'save json':
                filename = bot.save_json()
                if filename:
                    print(colorize(f"✓ Saved to {filename}\n", Fore.GREEN))

            elif cmd == 'save md':
                filename = bot.save_markdown()
                if filename:
                    print(colorize(f"✓ Saved to {filename}\n", Fore.GREEN))

            elif cmd == 'save all':
                files = []
                if f := bot.save_txt(): files.append(f)
                if f := bot.save_json(): files.append(f)
                if f := bot.save_markdown(): files.append(f)
                print(colorize(f"✓ Saved {len(files)} files\n", Fore.GREEN))

            elif cmd == 'stats':
                display_stats(bot)

            elif cmd == 'cost':
                stats = bot.get_stats()
                print(f"\nTokens: {stats.total_input_tokens:,} in, {stats.total_output_tokens:,} out")
                print(f"Cost: {colorize(f'${stats.total_cost:.6f}', Fore.GREEN)}\n")

            elif cmd == 'system':
                print(colorize("\nAvailable system prompts:", Fore.CYAN))
                for name in SYSTEM_PROMPTS.keys():
                    print(f"  • {colorize(name, Fore.GREEN)}")
                print()

            elif cmd.startswith('system '):
                preset = cmd[7:]
                if bot.set_system_prompt(preset):
                    print(colorize(f"✓ System prompt set to '{preset}'\n", Fore.GREEN))
                else:
                    print(colorize(f"Unknown preset '{preset}'. Type 'system' to see options.\n", Fore.RED))

            elif cmd.startswith('temp '):
                try:
                    temp = float(cmd[5:])
                    if bot.set_temperature(temp):
                        print(colorize(f"✓ Temperature set to {temp}\n", Fore.GREEN))
                    else:
                        print(colorize("Temperature must be 0.0-2.0\n", Fore.RED))
                except ValueError:
                    print(colorize("Invalid temperature value\n", Fore.RED))

            elif cmd == 'settings':
                display_settings(bot)

            elif cmd.startswith('branch save '):
                name = user_input[12:]
                bot.save_branch(name)
                print(colorize(f"✓ Branch '{name}' saved\n", Fore.GREEN))

            elif cmd.startswith('branch load '):
                name = user_input[12:]
                if bot.load_branch(name):
                    print(colorize(f"✓ Branch '{name}' loaded\n", Fore.GREEN))
                else:
                    print(colorize(f"Branch '{name}' not found\n", Fore.RED))

            elif cmd == 'branch list':
                branches = bot.list_branches()
                if branches:
                    print(colorize("\nSaved branches:", Fore.CYAN))
                    for b in branches:
                        print(f"  • {b}")
                    print()
                else:
                    print(colorize("No saved branches\n", Fore.YELLOW))

            else:
                # Regular chat
                print(colorize("\nClaude is thinking...", Fore.CYAN))
                response = bot.send_message(user_input)

                if response:
                    print()
                    print(colorize("Claude: ", Fore.MAGENTA, bright=True) + response)
                    print()
                    print_separator("-")
                    print()

        except KeyboardInterrupt:
            print("\n")
            break
        except EOFError:
            print("\n")
            break


if __name__ == "__main__":
    main()
