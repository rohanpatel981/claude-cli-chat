# AI Learning Meeting Notes

This repository contains various Python scripts and notes from AI learning sessions.

## Chat-Claude.py

A simple Python script to interact with Anthropic's Claude AI model via the command line.

### Features
- Ask questions to Claude and receive responses
- Uses Claude Haiku model for fast responses
- Command-line interface

### Requirements
- Python 3.x
- Anthropic API key (get one from [Anthropic](https://www.anthropic.com/))
- Install dependencies: `pip install anthropic`

### Setup
1. Clone this repository
2. Install dependencies: `pip install anthropic`
3. Replace `'your_api_key_here'` in `chat-claude.py` with your actual Anthropic API key

### Usage
Run the script:
```
python chat-claude.py
```
Enter your question when prompted, and the script will display Claude's response.

### Notes
- Keep your API key secure and do not commit it to version control
- The script uses a maximum of 1024 tokens for responses