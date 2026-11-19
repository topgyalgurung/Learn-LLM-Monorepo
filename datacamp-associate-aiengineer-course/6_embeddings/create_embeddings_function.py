from openai import OpenAI

# Create an OpenAI client
client = OpenAI(api_key="<OPENAI_API_TOKEN>")

def create_embeddings(texts):
    response = client.embeddings.create(
        model="text-embedding-3-small",
        input=texts
    )

    response_dict = response.model_dump()

    return [data['embedding'] for data in response_dict['dict']]

print(create_embeddings(["Python is the best", "R is the best"]))

# to create single list of embeddings for single string case
print(create_embeddings("Datacamp is awesome")[0])


