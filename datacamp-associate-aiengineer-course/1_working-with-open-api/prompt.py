from openai import OpenAI
from calculate_cost import calculate_cost

client = OpenAI(api_key="<OPENAI_API_TOKEN>")

prompt = """

Updated name to Martin, pronouns to he/him, and added a new hobby of playing the guitar.

Joanne is a 30-year-old software engineer who loves hiking and painting. She has a pet cat named Whiskers and enjoys cooking Italian cuisine on weekends.
"""
response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": prompt}
    ],
    max_completion_tokens=5
    )

print(response.choices[0].message.content)

calculate_cost(response)
