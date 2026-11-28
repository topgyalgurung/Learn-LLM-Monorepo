
"""Step 1: set up pinecone and open ai """
# Initialize the Pinecone client with your API key
pc = Pinecone(api_key="API_KEY")

# Create Pinecone index
pc.create_index(
    name='pinecone-datacamp', 
    dimension=1536,
    spec=ServerlessSpec(cloud='aws', region='us-east-1')
)

# Connect to index and print the index statistics
index = pc.Index("pinecone-datacamp")

# Step 2: ingest documents to pinecone index
import pandas as pd 
import numpy as np
from uuid import uuid4

df = pd.read_csv("squad_dataset.csv")

print(index.describe_index_stats())
"""
{'dimension': 1536,
 'index_fullness': 0.0,
 'namespaces': {},
 'total_vector_count': 0}
"""

# Step 3: ingest documents to pinecone index 


batch_limit = 100

for batch in np.array_split(df, len(df) / batch_limit):
    # Extract the metadata from each row
    metadatas = [{
      "text_id": row['id'],
      "text": row['text'],
      "title": row['title']} for _, row in batch.iterrows()]
    texts = batch['text'].tolist()
    
    ids = [str(uuid4()) for _ in range(len(texts))]
    
    # Encode texts using OpenAI
    response = client.embeddings.create(input=texts, model="text-embedding-3-small")
    embeds = [np.array(x.embedding) for x in response.data]
    
    # Upsert vectors to the correct namespace
    index.upsert(vectors=zip(ids, embeds, metadatas), namespace="squad_dataset")
 
 # Step 4: Querying Vectors 


query = "What is in front of the Notre Dame Main Building?"

# Create the query vector
query_response = client.embeddings.create(
    input=query,
    model="text-embedding-3-small"
)
query_emb = query_response.data[0].embedding

# Query the index and retrieve the top five most similar vectors
retrieved_docs = index.query(
    vector=query_emb,
    top_k=5,
    namespace="squad_dataset",
    include_metadata=True
)


for result in retrieved_docs['matches']:
    print(f"{result['id']}: {round(result['score'], 2)}")
    print('\n')
"""
04a39e83-8aff-4385-ba78-0b8a43c965e2: 0.46


7f66ab26-5947-450a-8b69-a1c97316a982: 0.29


c77956ee-a086-49b4-84c4-0564948bf9c4: 0.29


2dc43040-e84b-441c-a9d6-5fffc983a3c9: 0.22


f2831b5b-fb40-4541-9550-6123b16a72d3: 0.21
"""