
from helper import add_assistant_message, add_user_message
from run_tools import run_conversation

def main():
    messages = []
    add_user_message(
        messages,
        "Set a reminder for my doctors appointment. Its 177 days after Jan 1st, 2050.",
    )
    run_conversation(messages)


if __name__ == "__main__":
    main()