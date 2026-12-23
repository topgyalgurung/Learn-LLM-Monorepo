def get_response(prompt):
  # Create a request to the chat completions endpoint
  response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[{"role": "user", "content": prompt}], 
    temperature = 0)
  return response.choices[0].message.content

# Test the function with your prompt
response = get_response("Write a poem about ChatGPT")
print(response)



def get_response(system_prompt, user_prompt):

  messages=[
    {"role":"system", "content":system_prompt},
    {"role":"user", "content":user_prompt}
  ]

  # Create a request to the chat completions endpoint
  response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=messages,
    temperature = 0)
  return response.choices[0].message.content

system_prompt = "<SYSTEM_PROMPT>"
user_prompt = "<USER_PROMPT>"

# Test the function with your prompt
response = get_response(system_prompt, user_prompt)
print(response)

# role playing

base_system_prompt=""

behavior_guidelines=""

response_guidelines=""

system_prompt = base_system_prompt + behavior_guidelines + response_guidelines

user_prompt = "Hey, I'm looking for courses on Python and data visualization. What do you recommend?"
response = get_response(system_prompt, user_prompt)