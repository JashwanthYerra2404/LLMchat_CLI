# LLMchat_CLI

LLMchat_CLI is a command-line interface (CLI) application that allows users to interact with a language model (LLM) in real-time. The application uses the Groq API to generate responses based on user input, providing a conversational experience.

## Features

- **Interactive Chat**: Engage in a conversation with the language model directly from your terminal.
- **Memory Management**: Clear the conversation history with the `reset` command.
- **Exit Anytime**: Use the `quit` command to exit the application.
- **Customizable System Prompt**: The assistant's behavior can be modified by changing the system prompt.

## Prerequisites

- Python 3.8 or higher
- A Groq API key

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/JashwanthYerra2404/LLMchat_CLI.git
   cd LLMchat_CLI
   ```

2. Create and activate a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Set up your environment variables:
   - Create a `.env` file in the project directory.
   - Add your Groq API key:
     ```plaintext
     GROQ_API_KEY=your_api_key_here
     ```

## Usage

1. Run the application:
   ```bash
   python main.py
   ```

2. Start chatting with the assistant:
   - Type your message and press Enter.
   - Use `reset` to clear the conversation history.
   - Use `quit` to exit the application.

## File Structure

- `main.py`: The main script that runs the CLI application.
- `.env`: Stores the Groq API key (not included in version control).
- `.gitignore`: Specifies files and directories to be ignored by Git.

## Example

```plaintext
Chat CLI - type 'quit' to exit, 'reset' to clear memory 

You: Hello!
Bot: Hi there! How can I assist you today?

You: reset
Memory cleared!!

You: quit
GoodBye!!
```

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

## Contributing

Contributions are welcome! Feel free to open issues or submit pull requests.

## Acknowledgments

- [Groq API](https://groq.com) for powering the language model.
- [Python](https://www.python.org) for making development seamless.

---

**Note**: Ensure your `.env` file is not shared publicly to protect your API key.
