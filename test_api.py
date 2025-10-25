#!/usr/bin/env python3
"""
Anthropic API Connection Test Script

This script verifies that your API key is properly configured and that you can
successfully connect to the Anthropic Claude API. Run this before using the chatbot.

Usage:
    python test_api.py
"""

import os
import sys
from typing import Optional
from dotenv import load_dotenv

try:
    from anthropic import Anthropic, APIError, AuthenticationError
except ImportError:
    print("❌ Error: anthropic package not installed")
    print("   Run: pip install -r requirements.txt")
    sys.exit(1)

# ANSI color codes for terminal output
GREEN = '\033[92m'
RED = '\033[91m'
YELLOW = '\033[93m'
BLUE = '\033[94m'
RESET = '\033[0m'
BOLD = '\033[1m'


def print_header():
    """Print a friendly header for the test script."""
    print(f"\n{BLUE}{BOLD}{'='*60}{RESET}")
    print(f"{BLUE}{BOLD}   Anthropic Claude API Connection Test{RESET}")
    print(f"{BLUE}{BOLD}{'='*60}{RESET}\n")


def check_env_file() -> bool:
    """
    Check if .env file exists and load environment variables.

    Returns:
        bool: True if .env file exists and was loaded successfully
    """
    print(f"{BLUE}[1/5]{RESET} Checking for .env file...")

    if not os.path.exists('.env'):
        print(f"{RED}❌ .env file not found{RESET}")
        print(f"\n{YELLOW}Troubleshooting steps:{RESET}")
        print("   1. Copy the example file: cp .env.example .env")
        print("   2. Edit .env and add your API key")
        print("   3. Get your API key from: https://console.anthropic.com/settings/keys")
        return False

    # Load environment variables from .env file
    load_dotenv()
    print(f"{GREEN}✓{RESET} .env file found and loaded\n")
    return True


def validate_api_key() -> Optional[str]:
    """
    Validate that the API key exists and has the correct format.

    Returns:
        Optional[str]: The API key if valid, None otherwise
    """
    print(f"{BLUE}[2/5]{RESET} Validating API key format...")

    api_key = os.getenv('ANTHROPIC_API_KEY')

    if not api_key:
        print(f"{RED}❌ ANTHROPIC_API_KEY not found in environment{RESET}")
        print(f"\n{YELLOW}Troubleshooting steps:{RESET}")
        print("   1. Open your .env file")
        print("   2. Make sure it contains: ANTHROPIC_API_KEY=sk-ant-api03-...")
        print("   3. Replace the placeholder with your actual key")
        return None

    if api_key == "sk-ant-api03-your-key-here":
        print(f"{RED}❌ API key is still the placeholder value{RESET}")
        print(f"\n{YELLOW}Troubleshooting steps:{RESET}")
        print("   1. Get your API key from: https://console.anthropic.com/settings/keys")
        print("   2. Replace the placeholder in .env with your actual key")
        return None

    if not api_key.startswith('sk-ant-'):
        print(f"{RED}❌ API key has incorrect format{RESET}")
        print(f"   Expected format: sk-ant-api03-...")
        print(f"   Your key starts with: {api_key[:10]}...")
        return None

    # Mask the key for display
    masked_key = f"{api_key[:15]}...{api_key[-4:]}"
    print(f"{GREEN}✓{RESET} API key format is valid: {masked_key}\n")
    return api_key


def initialize_client(api_key: str) -> Optional[Anthropic]:
    """
    Initialize the Anthropic client.

    Args:
        api_key: The Anthropic API key

    Returns:
        Optional[Anthropic]: The initialized client, or None if initialization failed
    """
    print(f"{BLUE}[3/5]{RESET} Initializing Anthropic client...")

    try:
        client = Anthropic(api_key=api_key)
        print(f"{GREEN}✓{RESET} Client initialized successfully\n")
        return client
    except Exception as e:
        print(f"{RED}❌ Failed to initialize client: {e}{RESET}")
        return None


def test_api_call(client: Anthropic) -> bool:
    """
    Make a test API call to verify connectivity and authentication.

    Args:
        client: The Anthropic client instance

    Returns:
        bool: True if the test call succeeded, False otherwise
    """
    print(f"{BLUE}[4/5]{RESET} Testing API connection...")
    print(f"   Sending test message to Claude...\n")

    try:
        # Make a simple test call
        response = client.messages.create(
            model="claude-sonnet-4-5-20250929",
            max_tokens=50,
            messages=[{
                "role": "user",
                "content": "Say 'API test successful' and nothing else."
            }]
        )

        # Extract the response text
        response_text = response.content[0].text

        print(f"{GREEN}✓{RESET} API call successful!")
        print(f"   Claude's response: \"{response_text}\"\n")

        return True

    except AuthenticationError as e:
        print(f"{RED}❌ Authentication failed{RESET}")
        print(f"\n{YELLOW}Troubleshooting steps:{RESET}")
        print("   1. Your API key is invalid or has been revoked")
        print("   2. Generate a new key at: https://console.anthropic.com/settings/keys")
        print("   3. Update your .env file with the new key")
        print(f"\n   Error details: {e}")
        return False

    except APIError as e:
        print(f"{RED}❌ API error occurred{RESET}")
        print(f"   Error details: {e}")
        return False

    except Exception as e:
        print(f"{RED}❌ Unexpected error occurred{RESET}")
        print(f"   Error details: {e}")
        return False


def display_usage_info(client: Anthropic):
    """
    Display token usage and cost information from the test call.

    Args:
        client: The Anthropic client instance
    """
    print(f"{BLUE}[5/5]{RESET} Checking API usage information...")

    try:
        response = client.messages.create(
            model="claude-sonnet-4-5-20250929",
            max_tokens=10,
            messages=[{"role": "user", "content": "Hi"}]
        )

        # Get token usage from response
        input_tokens = response.usage.input_tokens
        output_tokens = response.usage.output_tokens

        # Pricing for Claude Sonnet 4.5 (as of Jan 2025)
        # Check latest pricing at: https://www.anthropic.com/pricing
        input_cost_per_mtok = 3.00  # $3 per million input tokens
        output_cost_per_mtok = 15.00  # $15 per million output tokens

        input_cost = (input_tokens / 1_000_000) * input_cost_per_mtok
        output_cost = (output_tokens / 1_000_000) * output_cost_per_mtok
        total_cost = input_cost + output_cost

        print(f"{GREEN}✓{RESET} Usage information retrieved")
        print(f"\n   Input tokens:  {input_tokens}")
        print(f"   Output tokens: {output_tokens}")
        print(f"   Total cost:    ${total_cost:.6f}")
        print(f"\n   {YELLOW}Note:{RESET} Typical conversation costs $0.001-$0.01 per message")

    except Exception as e:
        print(f"{YELLOW}⚠{RESET}  Could not retrieve usage information: {e}")


def print_summary(success: bool):
    """
    Print a summary of the test results.

    Args:
        success: Whether all tests passed
    """
    print(f"\n{BLUE}{BOLD}{'='*60}{RESET}")

    if success:
        print(f"{GREEN}{BOLD}   ✓ All tests passed! You're ready to use the chatbot.{RESET}")
        print(f"\n   Next steps:")
        print(f"   • Run the basic chatbot: {BOLD}python chatbot.py{RESET}")
        print(f"   • Try the enhanced version: {BOLD}python chatbot_enhanced.py{RESET}")
        print(f"   • Check the examples: {BOLD}python examples/basic_example.py{RESET}")
    else:
        print(f"{RED}{BOLD}   ✗ Tests failed. Please fix the issues above.{RESET}")
        print(f"\n   Need help?")
        print(f"   • Check docs/SETUP.md for detailed setup instructions")
        print(f"   • Check docs/SECURITY.md for API key best practices")
        print(f"   • Visit: https://console.anthropic.com/settings/keys")

    print(f"{BLUE}{BOLD}{'='*60}{RESET}\n")


def main():
    """Main test function."""
    print_header()

    # Step 1: Check for .env file
    if not check_env_file():
        print_summary(False)
        sys.exit(1)

    # Step 2: Validate API key
    api_key = validate_api_key()
    if not api_key:
        print_summary(False)
        sys.exit(1)

    # Step 3: Initialize client
    client = initialize_client(api_key)
    if not client:
        print_summary(False)
        sys.exit(1)

    # Step 4: Test API call
    if not test_api_call(client):
        print_summary(False)
        sys.exit(1)

    # Step 5: Display usage info
    display_usage_info(client)

    # All tests passed!
    print_summary(True)
    sys.exit(0)


if __name__ == "__main__":
    main()
