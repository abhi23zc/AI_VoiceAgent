# Contributing to AI Voice Agent

First off, thank you for considering contributing to AI Voice Agent! 🎉

## How Can I Contribute?

### 🐛 Reporting Bugs

Before creating bug reports, please check existing issues. When creating a bug report, include:

- **Clear title and description**
- **Steps to reproduce** the issue
- **Expected behavior** vs actual behavior
- **Environment details** (OS, Python version, etc.)
- **Logs or error messages**

### 💡 Suggesting Enhancements

Enhancement suggestions are tracked as GitHub issues. When creating an enhancement suggestion:

- **Use a clear title** describing the enhancement
- **Provide detailed description** of the suggested enhancement
- **Explain why this would be useful** to most users
- **List examples** of how it would work

### 🔧 Pull Requests

1. Fork the repo and create your branch from `main`
2. If you've added code, add tests if applicable
3. Ensure your code follows the existing style
4. Update documentation as needed
5. Write a clear commit message

## Development Setup

```bash
# Clone your fork
git clone https://github.com/yourusername/AI_Voice_Agent.git
cd AI_Voice_Agent

# Install dependencies
uv sync

# Create .env.local with your credentials
cp .env.example .env.local
# Edit .env.local with your API keys

# Run the agent
uv run agent.py dev
```

## Code Style

- Follow PEP 8 for Python code
- Use meaningful variable names
- Add comments for complex logic
- Keep functions focused and small

## Testing

Before submitting a PR:

```bash
# Test the agent
uv run agent.py dev

# Test making a call
uv run make_outbound_call.py
```

## Commit Messages

- Use present tense ("Add feature" not "Added feature")
- Use imperative mood ("Move cursor to..." not "Moves cursor to...")
- Limit first line to 72 characters
- Reference issues and PRs when relevant

Examples:
```
Add support for multiple languages
Fix call quality issues with Deepgram
Update README with new configuration options
```

## Questions?

Feel free to open an issue with the `question` label!

---

Thank you for contributing! 🙏
