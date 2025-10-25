# Setup Guide

Complete step-by-step instructions for setting up your Claude chatbot project.

## Table of Contents

1. [Prerequisites](#prerequisites)
2. [Creating an Anthropic Account](#creating-an-anthropic-account)
3. [Generating Your API Key](#generating-your-api-key)
4. [Local Environment Setup](#local-environment-setup)
5. [Configuration](#configuration)
6. [Testing Your Setup](#testing-your-setup)
7. [First Run](#first-run)
8. [Troubleshooting](#troubleshooting)

---

## Prerequisites

Before you begin, make sure you have:

- **Python 3.7 or higher** installed
  - Check: `python --version` or `python3 --version`
  - Download: [python.org/downloads](https://www.python.org/downloads/)

- **pip** package manager
  - Usually comes with Python
  - Check: `pip --version` or `pip3 --version`

- **Git** (optional, for cloning the repository)
  - Check: `git --version`
  - Download: [git-scm.com](https://git-scm.com/)

- **Text editor** (VS Code, Sublime, nano, vim, etc.)

- **Terminal/Command Prompt** access

---

## Creating an Anthropic Account

### Step 1: Visit Anthropic Console

Go to: [console.anthropic.com](https://console.anthropic.com)

### Step 2: Sign Up

1. Click **"Sign Up"** or **"Get Started"**
2. Choose your sign-up method:
   - Email address
   - Google account
   - Other authentication methods

### Step 3: Verify Your Email

1. Check your email inbox
2. Click the verification link
3. Complete any additional verification steps

### Step 4: Complete Your Profile

1. Fill in your information
2. Accept the terms of service
3. Complete any required onboarding steps

**💡 Tip for Students:** If you're a student at Ohio State University (or any educational institution), consider using your `.edu` email address when signing up. Some services offer benefits for educational accounts.

---

## Generating Your API Key

### Step 1: Access API Keys Section

1. Log in to [console.anthropic.com](https://console.anthropic.com)
2. Navigate to **Settings** (gear icon) → **API Keys**
   - Direct link: [console.anthropic.com/settings/keys](https://console.anthropic.com/settings/keys)

### Step 2: Create a New Key

1. Click **"Create Key"** or **"New API Key"**
2. Give your key a descriptive name (e.g., "Workshop Chatbot" or "Development")
3. Click **"Create"** or **"Generate"**

### Step 3: Copy Your API Key

⚠️ **IMPORTANT:** Your API key will only be shown ONCE!

1. **Copy the entire key** immediately
2. The key format looks like: `sk-ant-api03-xxxxx...`
3. Store it temporarily in a secure location

**Security Notes:**
- Treat this key like a password
- Never share it in chat, email, or public repositories
- Never commit it to Git
- If exposed, revoke it immediately and create a new one

### Step 4: Set Spending Limits (Recommended)

1. Go to **Settings** → **Billing**
2. Set a monthly spending limit (e.g., $5 or $10)
3. This protects you from unexpected charges
4. You'll receive alerts when approaching your limit

---

## Local Environment Setup

### Step 1: Get the Project Files

**Option A: Clone from Git**
```bash
git clone <repository-url>
cd chatbot_demo
```

**Option B: Download as ZIP**
1. Download the project ZIP file
2. Extract to your preferred location
3. Open terminal in that directory

### Step 2: Create a Virtual Environment (Recommended)

A virtual environment keeps this project's dependencies separate from your system Python.

**On macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**On Windows:**
```cmd
python -m venv venv
venv\Scripts\activate
```

You should see `(venv)` appear in your terminal prompt.

**To deactivate later:**
```bash
deactivate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

This installs:
- `anthropic` - Official Claude API client
- `python-dotenv` - Environment variable management
- `colorama` - Colored terminal output

**Verify installation:**
```bash
pip list
```

You should see the packages listed above.

---

## Configuration

### Step 1: Create Your .env File

The project includes a `.env.example` template. Create your actual `.env` file:

**On macOS/Linux:**
```bash
cp .env.example .env
```

**On Windows:**
```cmd
copy .env.example .env
```

### Step 2: Add Your API Key

1. Open `.env` in your text editor:
   ```bash
   nano .env
   # or
   code .env  # if using VS Code
   ```

2. Replace the placeholder with your actual API key:
   ```
   ANTHROPIC_API_KEY=sk-ant-api03-your-actual-key-here
   ```

3. Save and close the file

### Step 3: Verify .gitignore

⚠️ **Critical for Security**

Make sure `.env` is listed in `.gitignore`:

```bash
cat .gitignore | grep .env
```

You should see `.env` listed. This prevents accidentally committing your API key to Git.

---

## Testing Your Setup

### Run the Test Script

The project includes a comprehensive test script:

```bash
python test_api.py
```

**What this tests:**
1. ✓ `.env` file exists
2. ✓ API key is present and formatted correctly
3. ✓ Can initialize Anthropic client
4. ✓ Can make successful API call
5. ✓ Token usage and cost estimation works

### Expected Output

If everything works, you'll see:

```
============================================================
   Anthropic Claude API Connection Test
============================================================

[1/5] Checking for .env file...
✓ .env file found and loaded

[2/5] Validating API key format...
✓ API key format is valid: sk-ant-api03-...XXX

[3/5] Initializing Anthropic client...
✓ Client initialized successfully

[4/5] Testing API connection...
   Sending test message to Claude...

✓ API call successful!
   Claude's response: "API test successful"

[5/5] Checking API usage information...
✓ Usage information retrieved

   Input tokens:  XX
   Output tokens: XX
   Total cost:    $0.00XXXX

============================================================
   ✓ All tests passed! You're ready to use the chatbot.

   Next steps:
   • Run the basic chatbot: python chatbot.py
   • Try the enhanced version: python chatbot_enhanced.py
   • Check the examples: python examples/basic_example.py
============================================================
```

---

## First Run

### Try the Basic Example

Start with the simplest example:

```bash
python examples/basic_example.py
```

This sends a single message to Claude and displays the response.

### Run the Main Chatbot

```bash
python chatbot.py
```

**First steps in the chatbot:**
1. Type `help` to see available commands
2. Have a conversation - try asking Claude something
3. Type `count` to see your message count
4. Type `cost` to see token usage
5. Type `save` to save your conversation
6. Type `quit` to exit

### Try the Enhanced Version

```bash
python chatbot_enhanced.py
```

Explore additional features:
- Multiple save formats: `save json`, `save md`
- Search: `search <query>`
- System prompts: `system`, `system casual`
- Temperature: `temp 0.5`
- Detailed stats: `stats`

---

## Troubleshooting

### Problem: "ANTHROPIC_API_KEY not found"

**Solution:**
1. Make sure `.env` file exists in the project root
2. Check that it contains: `ANTHROPIC_API_KEY=sk-ant-...`
3. No spaces around the `=` sign
4. No quotes around the key value

### Problem: "Authentication failed"

**Solutions:**
1. Verify your API key is correct (copy it again from Anthropic console)
2. Check for extra spaces or characters
3. Make sure the key hasn't been revoked
4. Try generating a new key

### Problem: "anthropic package not installed"

**Solution:**
```bash
pip install -r requirements.txt
```

If using a virtual environment, make sure it's activated first.

### Problem: Python version too old

**Check version:**
```bash
python --version
```

**Solution:**
- Python 3.7+ is required
- Download the latest version from [python.org](https://www.python.org/downloads/)

### Problem: "No module named 'dotenv'"

**Solution:**
```bash
pip install python-dotenv
```

### Problem: Can't run Python scripts

**On macOS/Linux:**
- Try `python3` instead of `python`
- Make scripts executable: `chmod +x chatbot.py`

**On Windows:**
- Try `py` instead of `python`
- Check that Python is in your PATH

### Problem: Permission errors when installing packages

**Solution:**
- Use a virtual environment (recommended)
- Or add `--user` flag: `pip install --user -r requirements.txt`

### Problem: API errors or rate limits

**Solutions:**
1. Check your Anthropic console for account status
2. Verify you haven't exceeded spending limits
3. Check for service status at [status.anthropic.com](https://status.anthropic.com)
4. Wait a moment and try again

---

## Next Steps

Now that you're set up:

1. **Experiment** with the chatbot
2. **Read** the code to understand how it works
3. **Modify** the system prompt to change Claude's personality
4. **Try** different models and settings
5. **Build** your own features on top of the base chatbot
6. **Review** [SECURITY.md](SECURITY.md) for best practices

## Getting Help

If you encounter issues:

1. Check the [Troubleshooting](#troubleshooting) section above
2. Review [SECURITY.md](SECURITY.md) for security-related questions
3. Read the [Anthropic documentation](https://docs.anthropic.com)
4. Check the [Anthropic community forums](https://community.anthropic.com)
5. Ask your workshop instructor (for OSU students)

---

**Happy chatting! 🚀**
