# Import ServerlessSpec
from pinecone import Pinecone, ServerlessSpec

# Checking dimensionality 

# Initialize the Pinecone client using your API key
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