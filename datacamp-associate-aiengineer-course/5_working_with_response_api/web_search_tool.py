import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI()

def main():
    response = client.responses.create(
        model="gpt-5.4-mini",
        tools=[{"type":"web_search"}],
        input="what is the current weather in Tokyo, Japan"
    )
    print(response.output_text)


if __name__=="__main__":
    main()