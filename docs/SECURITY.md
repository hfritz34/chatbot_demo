# Security Best Practices

**Critical information about keeping your API keys and data secure.**

This guide explains how to protect your Anthropic API key and maintain security best practices while developing with AI APIs.

---

## Table of Contents

1. [Understanding API Keys](#understanding-api-keys)
2. [Critical Security Rules](#critical-security-rules)
3. [Best Practices](#best-practices)
4. [What to Do If Your Key is Exposed](#what-to-do-if-your-key-is-exposed)
5. [GitHub and Git Safety](#github-and-git-safety)
6. [Common Mistakes to Avoid](#common-mistakes-to-avoid)
7. [Additional Security Measures](#additional-security-measures)

---

## Understanding API Keys

### What is an API Key?

An API key is a unique identifier that authenticates your requests to the Anthropic API. Think of it as:
- **A password** for accessing the API
- **A credit card** that gets charged for usage
- **Your identity** when making API calls

### Why Must API Keys Be Secret?

If someone gets your API key, they can:
- ✗ Make API calls charged to your account
- ✗ Consume your rate limits
- ✗ Potentially access or manipulate your data
- ✗ Incur unexpected charges on your bill
- ✗ Violate the API terms of service under your account

### What Does an API Key Look Like?

Anthropic API keys have this format:
```
sk-ant-api03-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

Always starts with `sk-ant-` followed by the key version and a long string of characters.

---

## Critical Security Rules

### 🔴 NEVER commit API keys to Git

**Bad:**
```python
# ❌ NEVER DO THIS
client = Anthropic(api_key="sk-ant-api03-actual-key-here")
```

**Good:**
```python
# ✓ ALWAYS DO THIS
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv('ANTHROPIC_API_KEY')
client = Anthropic(api_key=api_key)
```

### 🔴 NEVER share keys in communication

Don't send keys via:
- ✗ Email
- ✗ Slack/Discord/Teams
- ✗ Text message
- ✗ Screenshots
- ✗ Shared documents
- ✗ Video recordings

### 🔴 ALWAYS use .gitignore

Your `.gitignore` file MUST include:
```gitignore
.env
*.env
.env.local
.env.*.local
```

Verify with:
```bash
git status
```

The `.env` file should NEVER appear in the output.

### 🔴 ALWAYS use environment variables

**Project structure:**
```
your-project/
├── .env                 # ← Contains secrets (NEVER commit)
├── .env.example         # ← Template (safe to commit)
├── .gitignore           # ← Excludes .env (MUST have)
└── chatbot.py
```

---

## Best Practices

### 1. Use Environment Variables

**Create `.env` file:**
```bash
ANTHROPIC_API_KEY=sk-ant-api03-your-actual-key
```

**Load in your code:**
```python
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv('ANTHROPIC_API_KEY')
```

### 2. Set Spending Limits

Protect yourself from unexpected bills:

1. Go to [console.anthropic.com/settings/billing](https://console.anthropic.com/settings/billing)
2. Set a monthly spending limit (e.g., $5, $10, $20)
3. Enable email alerts at 50%, 75%, 90% usage
4. Review usage regularly

### 3. Use Different Keys for Different Environments

Create separate keys for:
- **Development** - Your local testing
- **Staging** - Pre-production testing
- **Production** - Live application

This allows you to:
- Track usage separately
- Revoke one without affecting others
- Set different spending limits

### 4. Rotate Keys Regularly

Good practice:
- Create a new key every 3-6 months
- Immediately when a team member leaves
- If you suspect any compromise
- After public demos or workshops

**How to rotate:**
1. Create new key in Anthropic console
2. Update `.env` with new key
3. Test that everything works
4. Revoke old key in console

### 5. Store Keys Securely

**On your computer:**
- ✓ Use `.env` files (excluded from Git)
- ✓ Use system environment variables
- ✓ Use secret management tools (1Password, LastPass, etc.)

**Never:**
- ✗ Hardcode in source files
- ✗ Store in plain text files (unless .gitignored)
- ✗ Save in browser bookmarks
- ✗ Include in documentation

### 6. Review Code Before Committing

**Always check:**
```bash
git status          # See what will be committed
git diff            # See actual changes
grep -r "sk-ant-" . # Search for API keys
```

**Use Git hooks:**
Create `.git/hooks/pre-commit`:
```bash
#!/bin/bash
if git diff --cached | grep -E 'sk-ant-'; then
    echo "ERROR: Potential API key in commit!"
    exit 1
fi
```

### 7. Use `.env.example` Files

Provide a template for others:

**.env.example** (safe to commit):
```bash
# Copy this to .env and fill in your actual values
ANTHROPIC_API_KEY=sk-ant-api03-your-key-here
```

**Instructions:**
```bash
cp .env.example .env
# Then edit .env with real values
```

---

## What to Do If Your Key is Exposed

### Immediate Actions

If you accidentally commit or share your API key:

#### 1. Revoke the Key IMMEDIATELY

1. Go to [console.anthropic.com/settings/keys](https://console.anthropic.com/settings/keys)
2. Find the exposed key
3. Click **"Revoke"** or **"Delete"**
4. Confirm the action

⏱️ **Do this within minutes, not hours!**

#### 2. Create a New Key

1. Generate a new key in the console
2. Update your `.env` file with the new key
3. Test that your application still works

#### 3. Remove the Key from Git History

If you committed the key to Git:

**Option A: If you haven't pushed yet**
```bash
# Amend the last commit
git commit --amend

# Or reset to before the commit
git reset HEAD~1
```

**Option B: If you already pushed to GitHub**

⚠️ **The key is now public** - revoking it is critical!

1. Revoke the key (see step 1)
2. Remove from Git history:
   ```bash
   # Use BFG Repo-Cleaner or git-filter-branch
   # This is complex - consider creating a new repo
   ```
3. Force push (⚠️ dangerous):
   ```bash
   git push --force
   ```

**Option C: Nuclear option**
- Create a new repository
- Copy files (excluding .git)
- Initialize new Git repo
- Commit with corrected .gitignore

#### 4. Check for Unauthorized Usage

1. Go to [console.anthropic.com/usage](https://console.anthropic.com/usage)
2. Check for unusual activity
3. Review recent API calls
4. Check your billing

#### 5. Change Related Credentials

If you used similar patterns elsewhere:
- Review other API keys
- Change passwords if they're similar
- Check for exposed environment variables

---

## GitHub and Git Safety

### Understanding .gitignore

**What it does:**
- Tells Git which files to ignore
- Prevents sensitive files from being committed
- Must be set up BEFORE committing sensitive files

**How to verify it works:**
```bash
# This should NOT show .env
git status

# Force check - should show nothing
git add -f .env
# Git should warn you or ignore it
```

### Before Every Commit

**Pre-commit checklist:**
- [ ] Run `git status` to see what's staged
- [ ] Run `git diff` to see actual changes
- [ ] Search for API keys: `grep -r "sk-ant-" .`
- [ ] Verify `.env` is not listed
- [ ] Review all new files carefully

### Public vs Private Repositories

**Private repositories:**
- Only you (and invited collaborators) can see
- Still should NEVER commit secrets
- Can accidentally become public
- Collaborators might fork it publicly

**Public repositories:**
- Anyone on the internet can see
- ALL commits in history are visible
- Even deleted files remain in history
- Absolutely NEVER commit secrets

### GitHub Security Features

**Enable these:**

1. **Secret Scanning**
   - GitHub automatically scans for known secret patterns
   - Alerts you if secrets are detected
   - Enable in Settings → Security

2. **Dependabot**
   - Alerts for vulnerable dependencies
   - Automatic security updates

3. **Branch Protection**
   - Require reviews before merging
   - Run checks before commits

---

## Common Mistakes to Avoid

### ❌ Mistake 1: Hardcoding Keys

**Don't:**
```python
api_key = "sk-ant-api03-xxxxx"
```

**Do:**
```python
api_key = os.getenv('ANTHROPIC_API_KEY')
```

### ❌ Mistake 2: Committing .env

**Don't:**
```bash
git add .env
git commit -m "Add environment variables"
```

**Do:**
```bash
# Make sure .gitignore includes .env
echo ".env" >> .gitignore
git add .gitignore
```

### ❌ Mistake 3: Sharing Keys in Chat

**Don't:**
- "Here's my key: sk-ant-..."
- Pasting keys in Discord/Slack
- Including in screenshots

**Do:**
- Share `.env.example` template
- Instruct others to get their own keys
- Use "your-key-here" in examples

### ❌ Mistake 4: Reusing Keys Across Projects

**Don't:**
- Use same key for all projects
- Share keys between people
- Use production key for testing

**Do:**
- Create separate keys per project
- Each developer gets their own key
- Separate dev/staging/prod keys

### ❌ Mistake 5: Ignoring Warnings

**Don't:**
- Dismiss GitHub security alerts
- Ignore high usage notifications
- Skip security updates

**Do:**
- Act on all security alerts immediately
- Set up usage alerts
- Keep dependencies updated

### ❌ Mistake 6: Storing in Config Files

**Don't:**
```json
{
  "api_key": "sk-ant-api03-xxxxx",
  "model": "claude-sonnet-4-5-20250929"
}
```

**Do:**
```json
{
  "model": "claude-sonnet-4-5-20250929"
}
```
And load the API key from environment variables.

---

## Additional Security Measures

### Code Review Checklist

Before deploying:
- [ ] All secrets in environment variables
- [ ] `.env` in `.gitignore`
- [ ] No hardcoded credentials
- [ ] Dependencies are up to date
- [ ] Error messages don't expose sensitive info
- [ ] Logging doesn't include secrets

### For Team Projects

- **Use a secret manager:** AWS Secrets Manager, HashiCorp Vault, 1Password
- **Implement key rotation:** Automatic periodic key changes
- **Audit access:** Who has access to which keys
- **Document procedures:** How to handle keys securely
- **Train team members:** Everyone understands security

### For Production Applications

- **Use backend API calls:** Never expose keys in frontend code
- **Implement rate limiting:** Prevent abuse
- **Monitor usage:** Set up alerts for unusual patterns
- **Have an incident response plan:** Know what to do if compromised
- **Regular security audits:** Review and update practices

### Compliance Considerations

If handling sensitive data:
- Follow GDPR/CCPA requirements
- Implement data retention policies
- Use encryption at rest and in transit
- Maintain audit logs
- Regular security assessments

---

## Summary: The Golden Rules

1. **NEVER** commit API keys to Git
2. **ALWAYS** use environment variables
3. **ALWAYS** use `.gitignore`
4. **NEVER** share keys in communication
5. **ALWAYS** set spending limits
6. **REVOKE** immediately if exposed
7. **ROTATE** keys regularly
8. **REVIEW** code before committing
9. **SEPARATE** keys for different environments
10. **EDUCATE** team members on security

---

## Resources

- [Anthropic Security Best Practices](https://docs.anthropic.com/claude/docs/security-best-practices)
- [GitHub Security Features](https://docs.github.com/en/code-security)
- [OWASP API Security](https://owasp.org/www-project-api-security/)
- [Git Secret Management](https://git-secret.io/)

---

**Remember: Security is not optional. Treat your API keys like your bank password!** 🔒
