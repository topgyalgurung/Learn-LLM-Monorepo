# Initialize the Pinecone client with your API key
pc = Pinecone(api_key="pcsk_4v7yuN_Hr6dYuumVjYwu9GwU2B4BTFysUhPie3yw8hheSutLQYz4sjq8LabctaUGbpy8cB")
index = pc.Index('datacamp-index')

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

# Querying namespace

# Initialize the Pinecone client with your API key
pc = Pinecone(api_key="pcsk_4v7yuN_Hr6dYuumVjYwu9GwU2B4BTFysUhPie3yw8hheSutLQYz4sjq8LabctaUGbpy8cB")

index = pc.Index('datacamp-index')

# Query namespace1 with the vector provided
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