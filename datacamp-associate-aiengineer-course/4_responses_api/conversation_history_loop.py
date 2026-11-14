sys_prompt = "You are a helpful Teacher who provides concise, personalized explanations."
latest_response_id = None

while True:
    user_input = input("You: ").strip()

    if user_input.lower() == "exit":
        break

    response = client.responses.create(
        model="gpt-5.4-mini",
        instructions=sys_prompt,
        input=user_input,
        previous_response_id=latest_response_id
    )

    print(f"\nAssistant: {response.output_text}\n")
    latest_response_id = response.id