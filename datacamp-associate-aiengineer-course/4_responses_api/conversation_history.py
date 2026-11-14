# Create the first request
response1 = client.responses.create(
    model="gpt-5.4-mini",
    input="Draft a short LinkedIn post announcing that I'm learning about the OpenAI Responses API to upskill in AI engineering on DataCamp!",
    reasoning={"effort": "none"}
)

# Extract the ID from response1
conversation_id = response1.id
print("Initial post:", response1.output_text)

# Create the second request
response2 = client.responses.create(
    model="gpt-5.4-mini",
    input="More emojis",
    reasoning={"effort": "none"},
    previous_response_id=conversation_id,
)

print("Revised post:", response2.output_text)