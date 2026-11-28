# Initialize the Pinecone client with your API key
pc = Pinecone(api_key="API_KEY")
index = pc.Index('datacamp-index')

# Querying namespace

"""
namespaces can be used to separate vectors within a single index, 
which enables targeted queries by minimizing the number of scanned records.
"""
# upsert to create namespaces implicitly if they dont exist

# Upsert vector_set1 to namespace1
index.upsert(
  vectors=vector_set1,
  namespace="namespace1"
)

# Upsert vector_set2 to namespace2
index.upsert(
  vectors=vector_set2,
  namespace="namespace2"
)

# Print the index statistics
print(index.describe_index_stats())

"""
{'dimension': 1536,
 'index_fullness': 0.0,
 'namespaces': {'': {'vector_count': 1000},
                'namespace1': {'vector_count': 50},
                'namespace2': {'vector_count': 50}},
 'total_vector_count': 1100}
"""


# Query namespace1 with the vector provided
vector=[]

query_result = index.query(
    vector=vector,
    namespace="namespace1",
    top_k=3)

print(query_result)

"""
{'matches': [{'id': '1033', 'score': 0.068099, 'values': []},
             {'id': '1041', 'score': 0.0518924631, 'values': []},
             {'id': '1013', 'score': 0.0510435179, 'values': []}],
 'namespace': 'namespace1',
 'usage': {'egressBytes': 55.0, 'read_units': 1}}


"""