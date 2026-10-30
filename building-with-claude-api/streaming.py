from anthropic import Anthropic 

from chat import add_user_message
from chat import add_assistant_message

client = Anthropic()

model = "claude-sonnet-4-0"

# basic streaming implementation 
messages = []
add_user_message(messages, "write 1 sentence of a fake dataset")

stream = client.messages.create(
	model=model,
	max_tokens=1000,
	messages=messages,
	stream=True
)

for event in stream:
	print(event)


# simplified text streaming 

with client.messages.stream(
	model=model,
	max_tokens=1000,
	messages=messages
) as stream:
	for text in stream.text_stream:
		# sent each chunk to client
		print(text, end="")
	# Get the complete message for database storage
    final_message = stream.get_final_message()

## Streaming exercises
# Use message prefilling and stop sequences 

def chat(messages, system=None, temperature=1.0):
    params = {
        "model": model,
        "max_tokens": 1000,
        "messages": messages,
        "temperature": temperature
    }
    if system:
        params["system"] = system

    message = client.messages.create(**params)
    return message.content[0].text



