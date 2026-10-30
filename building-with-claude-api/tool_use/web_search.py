
from helper import chat, add_user_message

web_search_schema = {
    "type": "web_search_20250305",
    "name": "web_search", 
    "max_uses": 5,
    "allowed_domains":["nih.gov"]
}

messages = []

add_user_message(
    messages,
    """
    Whats the best exercise for gaining leg muscle?
    """
)

response = chat(messages, tools=[web_search_schema])

response