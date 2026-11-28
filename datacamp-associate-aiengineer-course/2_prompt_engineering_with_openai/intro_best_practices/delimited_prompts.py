from get_response import get_response
from openai import OpenAI

client = OpenAI(api_key="<OPENAI_API_TOKEN>")

story = """Once upon a time, in a land far away, there lived a brave knight named Sir Lancelot. He was known throughout the kingdom for his courage and honor. One day, he received a quest to rescue a princess who had been captured by a fearsome dragon. Sir Lancelot set out on his journey, facing many challenges along the way. He crossed treacherous mountains, navigated dark forests, and battled fierce creatures. Finally, he reached the dragon's lair and engaged in an epic battle. With his skill and bravery, Sir Lancelot defeated the dragon and rescued the princess. They returned to the kingdom as heroes, and their story was told for generations to come."""
# Create a prompt that completes the story
prompt = f"""Complete the story delimited by triple backticks. 
 ```{story}```"""

# Get the generated response 
response = get_response(prompt)

print("\n Original story: \n", story)
print("\n Generated story: \n", response)