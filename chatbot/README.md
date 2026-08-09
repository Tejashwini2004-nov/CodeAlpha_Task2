# CodeAlpha_BasicChatbot

A simple **rule-based console chatbot** built with Python as a **CodeAlpha Python Internship** project. The bot chats with the user using predefined rules and responses — no AI APIs, no external services, and no databases.

---

## Project Description

This project demonstrates a beginner-friendly chatbot that runs in the terminal. It reads text input from the user, normalizes it (lowercase + removes extra spaces), and replies using a dictionary of predefined responses. If the bot doesn't understand the input, it returns a polite default response. The conversation keeps running until the user types `bye`, `exit`, or `quit`.

---

## Objective

Create a working, console-based rule-based chatbot that:

- Accepts text input from the user.
- Responds to common greetings and questions using predefined rules.
- Keeps the conversation running until the user says `bye`, `exit`, or `quit`.
- Handles case differences, extra spaces, empty input, and unknown questions gracefully.
- Uses clean, well-organized, beginner-friendly Python code.

---

## Features

- ✅ Predefined responses for greetings, small talk, and help.
- ✅ Case-insensitive input (`Hello`, `HELLO`, `hello` all work).
- ✅ Strips unnecessary whitespace from user input.
- ✅ Handles empty input with a friendly message.
- ✅ Keyword matching so phrases like *"how are you doing"* still get a reply.
- ✅ Default response for unknown questions.
- ✅ Welcome message on start and goodbye message on exit.
- ✅ Continues until the user types `bye`, `exit`, or `quit`.
- ✅ Organized with functions: `get_response()`, `chatbot()`, and `main()`.
- ✅ No external packages, no AI APIs, no databases.

---

## Technologies Used

- **Python 3** (standard library only)
- Built-in data types: dictionaries, strings, loops, functions
- `input()` and `print()` for console input/output
- String methods: `.strip()` and `.lower()`

---

## Supported Commands

| Command | Bot Response |
| --- | --- |
| `hello` | Hi! How can I help you? |
| `hi` | Hello there! How can I help you? |
| `hey` | Hey! How can I help you? |
| `how are you` | I'm fine, thanks! How are you? |
| `what is your name` | I'm CodeAlpha Bot, your simple Python assistant. |
| `who are you` | I'm CodeAlpha Bot, a rule-based chatbot built with Python. |
| `help` | Shows the things you can ask the bot. |
| `what can you do` | Explains what the bot can do. |
| `thanks` / `thank you` | You're welcome! Happy to help. |
| `bye` / `exit` / `quit` | Goodbye! Have a great day! *(ends the program)* |

Any other input returns the default response:

> Sorry, I didn't understand that. Type 'help' to see what I can do.

---

## How the Chatbot Works

1. **Startup** — The program prints a welcome message.
2. **User input** — The user types a message.
3. **Normalization** — The input is converted to lowercase and stripped of extra spaces using `.strip().lower()`.
4. **Exit check** — If the input is `bye`, `exit`, or `quit`, the bot says goodbye and stops.
5. **Response lookup** — `get_response()` first checks for an exact match in the `responses` dictionary, then checks if the input contains any known keyword phrase.
6. **Fallback** — If nothing matches, the bot returns a default response.
7. **Loop** — Steps 2–6 repeat until the user exits.

```
chatbot.py
    └── main()            # entry point
        └── chatbot()     # welcome + conversation loop
            └── get_response()  # returns a reply for the input
```

---

## Installation Instructions

### Prerequisites

- **Python 3.7+** installed on your machine.

Check your Python version:

```bash
python --version
```

> On some systems use `python3` instead of `python`.

### Clone the repository (optional)

```bash
git clone https://github.com/YOUR_USERNAME/CodeAlpha_BasicChatbot.git
cd CodeAlpha_BasicChatbot
```

### Install dependencies

No dependencies are required. If you use `pip`, the `requirements.txt` is provided (it lists no packages):

```bash
pip install -r requirements.txt
```

---

## How to Run

```bash
python chatbot.py
```

Or with Python 3 explicitly:

```bash
python3 chatbot.py
```

The bot will start and wait for your messages.

---

## Example Conversation

```text
==================================================
Welcome to CodeAlpha Bot!
A simple rule-based chatbot written in Python.
Type 'bye', 'exit', or 'quit' to end the conversation.
==================================================

You: Hello
Bot: Hi! How can I help you?

You: how are you
Bot: I'm fine, thanks! How are you?

You: What is your name?
Bot: I'm CodeAlpha Bot, your simple Python assistant.

You: HELP
Bot: You can ask me things like 'hello', 'hi', 'how are you', or 'what is your name'. Type 'bye' to exit.

You: (empty input)
Bot: You didn't type anything. Please say something!

You: what is 2+2
Bot: Sorry, I didn't understand that. Type 'help' to see what I can do.

You: Bye
Bot: Goodbye! Have a great day!
```

---

## Learning Outcomes

After building this project you will understand:

- How to define and call **functions** in Python.
- How to use **dictionaries** to map inputs to responses.
- How to write **loops** and **conditional statements** (`if-elif-else`).
- How to use **string methods** like `.lower()` and `.strip()`.
- How to read user input with `input()` and display output with `print()`.
- How to organize a small program with a clean entry point (`if __name__ == "__main__":`).

---

## Future Enhancements

- Add more rules and richer conversation topics.
- Use **random responses** to make the bot feel more natural.
- Add **word matching** with `re` (regular expressions) for smarter matching.
- Store chat history in a file (JSON/text) for logging.
- Add a **GUI** using Tkinter or a **web interface** using Flask.
- Integrate an **AI/LLM API** later to move from rule-based to intelligent conversations.
- Support **multi-language** responses.

---

## License

This project is for educational purposes as part of the **CodeAlpha Python Internship**. Feel free to use, modify, and learn from it.
