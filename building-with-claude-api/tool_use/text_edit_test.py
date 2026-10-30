
from helper import add_user_message

from run_tools import run_conversation

messages = []

add_user_message(
    messages,
    """
    Open the ./main.py file and write out a function to calculate pi to the 5th digit. 
    Then create a ./test.py file to test your implementation.
    """
)

run_conversation(messages)