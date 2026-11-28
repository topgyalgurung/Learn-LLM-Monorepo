# Import ServerlessSpec
from pinecone import Pinecone, ServerlessSpec

pc = Pinecone(api_key=API_KEY)

# Create your Pinecone index
pc.create_index(
    name="datacamp-index", 
    dimension=1536, 
    spec=ServerlessSpec(
        cloud='aws', 
        region='us-east-1'
    )
)

# Checking dimensionality 

vectors=[
    {
        "id":"0",
        "values":[0.234234,...,0.1212424]
    }, ...
    {
        "id":"9",
        "values":[0.234234,...,0.1212424]
    }
]

"""
Before we start ingesting vectors, it's also important to check that they have the same dimensionality as the index.
"""

# Check that each vector has a dimensionality of 1536
vector_dims = [len(vector['values']) == 1536 for vector in vectors]
print(all(vector_dims))

# ingesting vectors with metadata

# Connect to your index
index = pc.Index("datacamp-index")

""" Upserting Vectors """

# Ingest the vectors and metadata
index.upsert(
    vectors=vectors
)

# Print the index statistics
print(index.describe_index_stats())

{'dimension': 1536,
 'index_fullness': 0.0,
 'namespaces': {'': {'vector_count': 100}},
 'total_vector_count': 100}
