# Fetching vectors

# Initialize the Pinecone client with your API key
pc = Pinecone(api_key="<PINECONE_TOKEN>")

index = pc.Index('datacamp-index')
ids = ['2', '5', '8']

# Fetch the vectors from the connected Pinecone index
fetched_vectors = index.fetch(ids=ids)
print(fetched_vectors)


# Extract the metadata from each result in fetched_vectors
metadatas = [fetched_vectors['vectors'][id]['metadata'] for id in ids]
print(metadatas)
# [{'genre': 'comedy', 'year': 2004.0}, {'genre': 'thriller', 'year': 2001.0}, {'genre': 'action', 'year': 2017.0}]