# Claude Chatbot with Conversation Memory

A complete, production-ready Python chatbot using Anthropic's Claude AI with persistent conversation memory, advanced features, and security best practices.

Perfect for learning, workshops, and building AI-powered applications.

## Features

- **Conversation Memory** - Claude remembers and references earlier parts of your conversation
- **Multiple Versions** - Basic, enhanced, and example implementations for different needs
- **Rich Commands** - Save conversations, view history, track costs, and more
- **Security First** - Best practices for API key management and Git safety
- **Educational** - Comprehensive documentation and comments throughout
- **Cost Tracking** - Real-time token usage and cost estimation
- **Multiple Export Formats** - Save conversations as TXT, JSON, or Markdown
- **Customizable** - System prompts, temperature, and advanced settings
- **Production Ready** - Error handling, logging, and clean architecture

## Quick Start

```bash
# 1. Clone or download this repository
git clone <your-repo-url>
cd chatbot_demo

# 2. Create a virtual environment (recommended)
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Set up your API key
cp .env.example .env
# Edit .env and add your Anthropic API key

# 5. Test your setup
python test_api.py

# 6. Run the chatbot
python chatbot.py
```

## Table of Contents

- [Features](#features)
- [Quick Start](#quick-start)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Configuration](#configuration)
- [Usage](#usage)
  - [Basic Chatbot](#basic-chatbot)
  - [Enhanced Chatbot](#enhanced-chatbot)
  - [Examples](#examples)
- [Project Structure](#project-structure)
- [Commands Reference](#commands-reference)
- [Security](#security)
- [Troubleshooting](#troubleshooting)
- [Cost Estimation](#cost-estimation)
- [Contributing](#contributing)
- [License](#license)

## Prerequisites

- Python 3.7 or higher
- pip package manager
- Anthropic API account and API key
- Terminal/command line access

## Installation

### 1. Get the Code

**Option A: Clone with Git**
```bash
git clone <your-repo-url>
cd chatbot_demo
```

**Option B: Download ZIP**
- Download and extract the ZIP file
- Navigate to the extracted folder

### 2. Create Virtual Environment (Recommended)

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**Windows:**
```cmd
python -m venv venv
venv\Scripts\activate
```

You should see `(venv)` in your terminal prompt.

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

This installs:
- `anthropic` - Official Claude API client
- `python-dotenv` - Environment variable management
- `colorama` - Colored terminal output

## Configuration

### 1. Get Your API Key

1. Sign up at [console.anthropic.com](https://console.anthropic.com)
2. Navigate to Settings → API Keys
3. Create a new API key
4. Copy the key (starts with `sk-ant-api03-`)

**Important:** Your key will only be shown once! Store it securely.

### 2. Set Up Environment Variables

```bash
# Copy the example file
cp .env.example .env

# Edit .env and add your key
# Replace 'sk-ant-api03-your-key-here' with your actual key
```

Your `.env` file should look like:
```
ANTHROPIC_API_KEY=sk-ant-api03-xxxxxxxxxxxxxxxxxxxxx
```

### 3. Verify Setup

Run the test script to verify everything works:

```bash
python test_api.py
```

You should see all checks pass with green checkmarks.

## Usage

### Basic Chatbot

The main chatbot with conversation memory and essential features:

```bash
python chatbot.py
```

**Features:**
- Maintains full conversation history
- Remembers context from earlier in the conversation
- Save conversations to timestamped files
- Track token usage and costs
- Multiple helpful commands

**Example conversation:**
```
You: My name is Alice and I love Python programming
Claude: Nice to meet you, Alice! Python is a wonderful language...

You: What did I say my name was?
Claude: You told me your name is Alice...
```

### Enhanced Chatbot

Advanced version with additional features:

```bash
python chatbot_enhanced.py
```

**Additional Features:**
- Class-based architecture
- Multiple export formats (TXT, JSON, Markdown)
- System prompt customization
- Temperature adjustment
- Conversation search
- Message undo functionality
- Conversation branching
- Detailed statistics

### Examples

#### Minimal Example
The simplest possible chatbot (great for learning):
```bash
python examples/basic_example.py
```

#### Streaming Example
See responses appear in real-time:
```bash
python examples/streaming_example.py
```

## Project Structure

```
chatbot_demo/
├── .gitignore                    # Git ignore rules (protects your API key)
├── .env.example                  # Template for environment variables
├── .env                          # Your actual API key (DO NOT COMMIT)
├── requirements.txt              # Python dependencies
├── README.md                     # This file
│
├── test_api.py                   # API connection test script
├── chatbot.py                    # Main chatbot application
├── chatbot_enhanced.py           # Advanced chatbot with extra features
│
├── examples/
│   ├── basic_example.py         # Minimal chatbot example (~30 lines)
│   └── streaming_example.py     # Streaming responses demo
│
└── docs/
    ├── SETUP.md                  # Detailed setup instructions
    └── SECURITY.md               # Security best practices
```

## Commands Reference

### Basic Chatbot Commands

| Command | Description |
|---------|-------------|
| `help` | Show available commands |
| `quit` or `exit` | Exit the chatbot (with save prompt) |
| `clear` | Clear conversation history and start fresh |
| `save` | Save conversation to timestamped file |
| `count` | Show number of messages in conversation |
| `history` | View summary of all messages |
| `cost` | Show token usage and estimated cost |

### Enhanced Chatbot Commands

All basic commands plus:

| Command | Description |
|---------|-------------|
| `stats` | Show detailed conversation statistics |
| `save json` | Save conversation as JSON |
| `save md` | Save conversation as Markdown |
| `save all` | Save in all formats (TXT, JSON, MD) |
| `search <query>` | Search conversation for specific text |
| `undo` | Remove the last exchange |
| `system` | Show available system prompt presets |
| `system <name>` | Set system prompt (e.g., `system casual`) |
| `temp <value>` | Adjust temperature (0.0-2.0) |
| `settings` | Show current configuration |
| `branch save <name>` | Save conversation state |
| `branch load <name>` | Load saved conversation state |
| `branch list` | List all saved branches |

## Security

⚠️ **CRITICAL: Never commit your API key to Git!**

### Key Security Rules

1. **Never** commit `.env` files to version control
2. **Always** use the included `.gitignore`
3. **Never** hardcode API keys in source files
4. **Always** verify `.env` is not staged before committing:
   ```bash
   git status  # .env should NOT appear
   ```

### Before Every Commit

```bash
# Check what will be committed
git status

# Verify .env is not listed
# If it is, check your .gitignore file
```

### If You Accidentally Expose Your Key

1. **Immediately** revoke it at [console.anthropic.com/settings/keys](https://console.anthropic.com/settings/keys)
2. Generate a new key
3. Update your `.env` file
4. See [docs/SECURITY.md](docs/SECURITY.md) for detailed recovery steps

### Learn More

See [docs/SECURITY.md](docs/SECURITY.md) for comprehensive security guidelines.

## Troubleshooting

### "ANTHROPIC_API_KEY not found"

**Solution:**
1. Make sure `.env` file exists in the project root
2. Verify it contains: `ANTHROPIC_API_KEY=sk-ant-...`
3. No spaces around the `=` sign
4. Run from the correct directory

### "Authentication failed"

**Solutions:**
1. Verify your API key is correct
2. Check for extra spaces or characters
3. Try generating a new key
4. Run `python test_api.py` to diagnose

### "anthropic package not installed"

**Solution:**
```bash
pip install -r requirements.txt
```

If using a virtual environment, make sure it's activated.

### Import errors

**Solution:**
Make sure your virtual environment is activated:
```bash
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate     # Windows
```

### No color output

Color requires the `colorama` package. Install it:
```bash
pip install colorama
```

The chatbot works fine without colors if colorama isn't available.

### More Help

- Check [docs/SETUP.md](docs/SETUP.md) for detailed setup instructions
- Check [docs/SECURITY.md](docs/SECURITY.md) for security questions
- Review the [Anthropic documentation](https://docs.anthropic.com)

## Cost Estimation

### Pricing (as of January 2025)

**Claude Sonnet 4.5:**
- Input: $3.00 per million tokens
- Output: $15.00 per million tokens

### Typical Costs

| Usage | Estimated Cost |
|-------|----------------|
| Single message | $0.001 - $0.01 |
| 10-minute conversation | $0.01 - $0.05 |
| Hour-long session | $0.05 - $0.30 |
| Day of experimentation | $1.00 - $5.00 |

### Monitor Your Usage

Use the `cost` command in the chatbot:
```
You: cost

Token Usage & Cost Estimate:
  Input tokens:  1,234 ($0.003702)
  Output tokens: 567 ($0.008505)
  Total cost:    $0.012207
```

### Set Spending Limits

1. Go to [console.anthropic.com/settings/billing](https://console.anthropic.com/settings/billing)
2. Set a monthly limit (e.g., $5 or $10)
3. Enable usage alerts

## Advanced Features

### Customizing System Prompts

The enhanced chatbot includes preset personalities:

```bash
You: system casual
✓ System prompt set to 'casual'

You: system technical
✓ System prompt set to 'technical'
```

Available presets:
- `default` - Balanced and helpful
- `professional` - Formal and concise
- `casual` - Friendly and conversational
- `technical` - Detailed technical responses
- `educational` - Teaching-focused
- `creative` - Imaginative and innovative

### Adjusting Temperature

Control response randomness (0.0 = focused, 2.0 = creative):

```bash
You: temp 0.5
✓ Temperature set to 0.5

You: temp 1.5
✓ Temperature set to 1.5
```

### Conversation Branching

Save and restore conversation states:

```bash
You: branch save experiment1
✓ Branch 'experiment1' saved

You: [have a conversation...]

You: branch load experiment1
✓ Branch 'experiment1' loaded
```

## Development

### Project Philosophy

This project prioritizes:
- **Educational value** - Code is documented and explained
- **Security** - Best practices are built-in and emphasized
- **Simplicity** - Easy to understand and modify
- **Completeness** - Production-ready with proper error handling

### Extending the Chatbot

The code is designed to be modified and extended:

1. **Add new commands** - See the command handling in `main()`
2. **Customize prompts** - Edit `SYSTEM_PROMPTS` in `chatbot_enhanced.py`
3. **Add export formats** - Create new `save_*()` methods
4. **Integrate with other tools** - The ChatBot class is reusable

### Code Quality

- Type hints throughout
- Comprehensive docstrings
- PEP 8 style compliance
- Error handling on all API calls
- Educational comments

## Contributing

Contributions are welcome! Areas for improvement:

- Additional export formats (PDF, HTML)
- Web interface (Flask/FastAPI)
- Voice input/output
- Multi-language support
- Conversation analytics
- Integration examples (Discord, Slack, etc.)

## Workshop Use

This project was created for educational workshops at Ohio State University.

**For instructors:**
- Progressive complexity (basic → enhanced)
- Clear learning progression
- Security emphasized throughout
- Suitable for live coding demos
- Interactive exercises built-in

**For students:**
- Start with `examples/basic_example.py`
- Progress to `chatbot.py`
- Explore `chatbot_enhanced.py`
- Modify and experiment

## Resources

- [Anthropic Documentation](https://docs.anthropic.com)
- [Claude API Reference](https://docs.anthropic.com/claude/reference)
- [Anthropic Console](https://console.anthropic.com)
- [Anthropic Pricing](https://www.anthropic.com/pricing)
- [Python dotenv](https://github.com/theskumar/python-dotenv)

## License

MIT License - See LICENSE file for details.

This project is provided as-is for educational purposes.

## Acknowledgments

- Built with [Anthropic's Claude API](https://www.anthropic.com/claude)
- Created for Ohio State University workshops
- Inspired by the need for secure, educational AI examples

---

**Ready to start chatting?**

```bash
python chatbot.py
```

**Questions?** Check [docs/SETUP.md](docs/SETUP.md) for detailed instructions.

**Security concerns?** Review [docs/SECURITY.md](docs/SECURITY.md) for best practices.

**Happy chatting! 🤖**
