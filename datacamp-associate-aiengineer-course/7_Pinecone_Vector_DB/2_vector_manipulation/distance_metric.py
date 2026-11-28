# you've been provided with a mystery vector called vector and 
# you'll use it to query your index called 'datacamp-index'

# Initialize the Pinecone client with your API key
pc = Pinecone(api_key=API_KEY)
              
# setting distance metric 
pc.create_index(
    name="datacamp-index",
    dimension=1536,
    metric='dotproduct', # or cosine, euclidean
    spec=ServerlessSpec(
        cloud='aws',
        region='us-east-1'
    )
)

# Connect to your index
index = pc.Index('datacamp-index')

# Retrieve the top three most similar records
query_result = index.query(
    vector=vector,
    top_k=3
)

print(query_result)
"""
{'matches': [{'id': '0', 'score': 0.999993086, 'values': []},
             {'id': '89', 'score': 0.0636454448, 'values': []},
             {'id': '42', 'score': 0.0620650426, 'values': []}],
 'namespace': '',
 'usage': {'egressBytes': 36.0, 'read_units': 1}}
 """