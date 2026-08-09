"""
CodeAlpha_BasicChatbot
A simple rule-based console chatbot built with Python.

Project: CodeAlpha Python Internship
No external packages required - only the Python standard library.
"""

# Predefined responses for exact matches
responses = {
    "hello": "Hi! How can I help you?",
    "hi": "Hello there! How can I help you?",
    "hey": "Hey! How can I help you?",
    "how are you": "I'm fine, thanks! How are you?",
    "what is your name": "I'm CodeAlpha Bot, your simple Python assistant.",
    "who are you": "I'm CodeAlpha Bot, a rule-based chatbot built with Python.",
    "help": "You can ask me things like 'hello', 'hi', 'how are you', or 'what is your name'. Type 'bye' to exit.",
    "what can you do": "I can chat with you using a few built-in rules. Try 'hello', 'how are you', or 'help'.",
    "thanks": "You're welcome! Happy to help.",
    "thank you": "You're welcome! Happy to help.",
    "bye": "Goodbye! Have a great day!",
    "exit": "Goodbye! Have a great day!",
    "quit": "Goodbye! Have a great day!",
}

# Keywords that trigger a response when they appear inside a sentence
keyword_responses = {
    "how are you": "I'm fine, thanks! How are you?",
    "your name": "I'm CodeAlpha Bot, your simple Python assistant.",
    "who are you": "I'm CodeAlpha Bot, a rule-based chatbot built with Python.",
    "what can you do": "I can chat with you using a few built-in rules. Try 'hello', 'how are you', or 'help'.",
}

# Words that end the conversation
exit_words = ("bye", "exit", "quit")

# Fallback response for anything we do not understand
default_response = "Sorry, I didn't understand that. Type 'help' to see what I can do."


def get_response(user_input):
    """
    Return a response for the given user input.

    Steps:
    1. Remove extra spaces (strip) and convert to lowercase.
    2. Handle empty input.
    3. Check for an exact match in the responses dictionary.
    4. Check if the input contains any known keyword.
    5. Return a default response if nothing matches.
    """
    normalized = user_input.strip().lower()

    if not normalized:
        return "You didn't type anything. Please say something!"

    if normalized in responses:
        return responses[normalized]

    for keyword, reply in keyword_responses.items():
        if keyword in normalized:
            return reply

    return default_response


def chatbot():
    """
    Run the main chatbot conversation loop.
    Keeps chatting until the user types 'bye', 'exit', or 'quit'.
    """
    print("=" * 50)
    print("Welcome to CodeAlpha Bot!")
    print("A simple rule-based chatbot written in Python.")
    print("Type 'bye', 'exit', or 'quit' to end the conversation.")
    print("=" * 50)

    while True:
        user_input = input("\nYou: ")

        # Strip spaces and convert to lowercase for the exit check
        normalized = user_input.strip().lower()

        if normalized in exit_words:
            print("Bot: Goodbye! Have a great day!")
            break

        reply = get_response(user_input)
        print(f"Bot: {reply}")


def main():
    """Entry point of the program."""
    chatbot()


if __name__ == "__main__":
    main()
