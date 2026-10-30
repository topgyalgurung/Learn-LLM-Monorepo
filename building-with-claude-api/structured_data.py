from IPython.display import Markdown
from chat import add_assistant_message, add_user_message

messages = []

prompt = """
Generate three different sample AWS CLI commands. Each should be very short. """

add_user_message(messages, prompt)
add_assistant_message(messages, "Here are all three commands in a single block without any comments:\n```bash")

text = chat(messages, stop_sequences=["```"])
text.strip()

text = chat(messages)
text.strip()

Markdown(text)
