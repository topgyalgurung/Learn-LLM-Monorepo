client = OpenAI(api_key="<OPENAI_API_TOKEN>")

# Create the instructions
instructions = """ infer the language and the number of sentences of the given delimited text; 
then if the text contains more than one sentence, generate a suitable title for it, 
otherwise, write 'N/A' for the title. 
"""

# Create the output format
output_format = """ use following format for your response
{
    "Text:":"<text>",
    "Language: ": "<language>",
    "Title:":"<prefixes for each line>"
}
"""

prompt = instructions + output_format + f"```{text}```"
response = get_response(prompt)
print(response)