text = """Once upon a time, in a land far away, there lived a brave knight named Sir Lancelot. He was known throughout the kingdom for his courage and honor. One day, he received a quest to rescue a princess who had been captured by a fearsome dragon. Sir Lancelot set out on his journey, facing many challenges along the way. He crossed treacherous mountains, navigated dark forests, and battled fierce creatures. Finally, he reached the dragon's lair and engaged in an epic battle. With his skill and bravery, Sir Lancelot defeated the dragon and rescued the princess. They returned to the kingdom as heroes, and their story was told for generations to come."""

instructions = """You are a helpful assistant that extracts structured information from text."""

output_format = """ Use the following JSON format for your response:
{
  "title": "<Title of the story>",
  "main_characters": ["<Character 1>", "<Character 2>", "..."],
  "setting": "<Setting of the story>",
  "plot_summary": "<Brief summary of the plot>"
}
"""

prompt = instructions  + output_format + f"""```{text}```"""
