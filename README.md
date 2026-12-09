
# Sweets - Local AI Assistant Project

## Project Overview

Sweets is a personal software development project focused on building a local AI assistant while developing my skills in Python, Git, artificial intelligence, cybersecurity, and systems integration.

The long-term goal is to develop a personalized AI assistant capable of operating locally, retaining information, automating tasks, and assisting with technical workflows.

## Current Version: v0.2

Phase 6 - Local AI Integration

Sweets has successfully transitioned from a rule-based chatbot into a functional conversational AI assistant powered by a locally hosted large language model (LLM).

## Current Features

- Personalized greetings
- Natural language input processing
- Dynamic AI-generated responses
- Local large language model integration
- Multi-turn conversational memory
- User name recognition
- Custom AI personality through system prompts
- Continuous conversation loop
- Case-insensitive exit command
- Personalized goodbye

## Technologies Used

- Python
- Ollama
- Llama 3.2 (3B parameter model)
- Ollama Python library
- Git
- GitHub
- Windows Command Prompt

## System Architecture

User Input
    -> Python Application
    -> Conversation History
    -> Ollama
    -> Llama 3.2
    -> AI-Generated Response

The Python application manages user interaction, system instructions, and conversation history while Ollama handles local language model inference.

## Installation and Usage

Requirements:

- Python
- Ollama
- Ollama Python library
- Llama 3.2:3b model

Install the required Python library:

    pip install ollama

Download the language model:

    ollama pull llama3.2:3b

With Ollama running, launch the application:

    python sweets.py

Type `exit` to end the conversation.

## Development Milestones

### Version 0.1 - Programming Foundation

- Python programming fundamentals
- Variables and user input
- Conditional statements
- String manipulation
- Continuous conversation loops
- Git version control

### Version 0.2 - Local AI Integration

- Local LLM integration
- System prompt implementation
- Python lists and dictionaries
- Conversation history management
- Dynamic response generation
- Functional testing and debugging

## Testing

Phase 6 functionality testing: 7/7 tests passed.

## Current Limitations

- Conversation memory is limited to the current session.
- Information is not yet retained after restarting the application.
- Performance depends on available system hardware.
- Interaction is currently text-based.

## Future Development

- Persistent memory
- Voice recognition
- Text-to-speech
- Task automation
- Cybersecurity assistance
- System diagnostics
- Hardware optimization
- Expanded AI capabilities

## Development Status

Active development.

Phase 6 completed - December 9, 2026.

Next milestone: Phase 7 - Persistent Memory.

## Developer

Paul Ellis (PCutta)
