prompt = "What time is 2:30pm on January 20th in New York in Tokyo time?"

# Open the streaming connection and enable tool-calling
with client.responses.create(model="gpt-5.4-mini", input=prompt, tools=tools, stream=True) as stream:
    for event in stream:
        # Filter for function call arguments delta events
        if event.type == "response.function_call_arguments.delta":
            print(f"\nTool args streaming: {event.delta}")
        # Filter for function call arguments complete events
        elif event.type == "response.function_call_arguments.done":
            print("Tool call args complete.")
        # Filter for response completed events
        elif event.type == "response.completed":
            print("\n--- Completed ---")