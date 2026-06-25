"""
chatbot.py
-----------
A Rule-Based AI Chatbot built using pure Python control flow (if-else logic).

This project demonstrates the foundation of AI engineering: before building
systems that "learn", we first learn to teach a machine through explicit,
deterministic instructions. The chatbot below runs in a continuous loop,
listens to the user, cleans their input, checks it against a set of known
rules using if-elif-else statements, and responds accordingly.

Author: AI Intern, DecodeLabs
Project: Project 1 - Rule-Based AI Chatbot
"""

# ---------------------------------------------------------------------------
# SECTION 1: GREETING FUNCTION
# ---------------------------------------------------------------------------
def print_welcome_message():
    """
    Displays a friendly welcome banner when the chatbot starts.
    This runs only once, before the main conversation loop begins.
    """
    print("=" * 50)
    print("   Welcome to RuleBot - Your Rule-Based AI Assistant")
    print("=" * 50)
    print("Type 'help' to see what I can do.")
    print("Type 'bye', 'exit', or 'quit' to end our chat.\n")


# ---------------------------------------------------------------------------
# SECTION 2: RESPONSE LOGIC (THE "BRAIN" OF THE CHATBOT)
# ---------------------------------------------------------------------------
def get_response(user_input):
    """
    Takes the user's cleaned input (already lowercased and stripped of
    extra whitespace) and decides which reply to return.

    This function is the core "decision-making" engine of the chatbot.
    It uses a chain of if-elif-else statements to check the input against
    known categories of messages: greetings, questions, and exit commands.

    Parameters:
        user_input (str): the sanitized text typed by the user.

    Returns:
        str: the chatbot's reply, or None if the input means "exit".
    """

    # --- Rule Group 1: Greetings ---------------------------------------
    # We check if any of the common greeting words appear in the input.
    # Using "in" lets the bot recognize greetings even inside longer
    # sentences, e.g. "hello there" or "hey, how's it going".
    if "hello" in user_input or "hi" in user_input or "hey" in user_input:
        return "Hello! It's great to talk to you. How can I help you today?"

    # --- Rule Group 2: Common Questions ---------------------------------
    elif "how are you" in user_input:
        return "I'm just a set of if-else rules, but I'm running perfectly! Thanks for asking."

    elif "what is your name" in user_input or "your name" in user_input:
        return "I'm RuleBot, a simple rule-based chatbot created for an AI internship project."

    elif "help" in user_input:
        return ("Here's what I can do:\n"
                "  - Say 'hello' / 'hi' / 'hey' to greet me\n"
                "  - Ask 'how are you'\n"
                "  - Ask 'what is your name'\n"
                "  - Type 'bye' / 'exit' / 'quit' to leave the chat")

    # --- Rule Group 3: Exit Commands -------------------------------------
    # If the user wants to leave, we return None as a special signal.
    # The main loop checks for this None value to know when to break.
    elif "bye" in user_input or "exit" in user_input or "quit" in user_input:
        return None

    # --- Fallback Rule: Unknown Input ------------------------------------
    # If none of the above conditions matched, the bot admits it doesn't
    # understand. This is the "default response for unknowns" requirement.
    else:
        return "I'm sorry, I don't understand that yet. Type 'help' to see what I can do."


# ---------------------------------------------------------------------------
# SECTION 3: MAIN PROGRAM LOOP (THE "HEARTBEAT")
# ---------------------------------------------------------------------------
def main():
    """
    The main entry point of the chatbot program.

    This function runs a continuous while loop that:
      1. Waits for user input.
      2. Sanitizes the input (lowercase + strip whitespace).
      3. Passes it to get_response() to decide the reply.
      4. Prints the reply, or breaks the loop on an exit command.

    The loop only stops ("the kill command") when the user types an
    exit word, keeping the conversation alive indefinitely otherwise.
    """
    print_welcome_message()

    # "while True" creates an infinite loop -- the chatbot's "heartbeat".
    # It will keep running until we explicitly "break" out of it.
    while True:
        # Step 1: Get raw input from the user.
        raw_input_text = input("You: ")

        # Step 2: Sanitize / normalize the input.
        # - .lower() makes the check case-insensitive (HELLO == hello)
        # - .strip() removes leading/trailing whitespace and newlines
        clean_input = raw_input_text.lower().strip()

        # Step 3: Handle empty input (user just pressed Enter).
        if clean_input == "":
            print("Bot: Please type something so I can help you.")
            continue  # skip the rest of the loop and ask again

        # Step 4: Get the chatbot's decision/response.
        reply = get_response(clean_input)

        # Step 5: If the response is None, it means the user wants to exit.
        if reply is None:
            print("Bot: Goodbye! Have a great day. 👋")
            break  # this is the "kill command" that ends the while loop

        # Step 6: Otherwise, print the bot's reply and continue the loop.
        print(f"Bot: {reply}")


# ---------------------------------------------------------------------------
# SECTION 4: PROGRAM ENTRY POINT
# ---------------------------------------------------------------------------
# This standard Python convention ensures main() only runs when this file
# is executed directly (not when it is imported as a module elsewhere).
if __name__ == "__main__":
    main()
