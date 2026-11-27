# connecting to index
index = pc.Index("datacamp-first")

# Index statistics
index.describe_index_stats()
# {'dimension':1536, 'index_fullness':0.0, 'namespaces':{}, 'total_vector_count':0}

# deleting indexes
pc.delete_index('datacamp-index')

pc.list_indexes()