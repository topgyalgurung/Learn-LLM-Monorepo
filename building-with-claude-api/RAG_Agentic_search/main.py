
from chunking import chunk_by_section
from embedding import generate_embedding

from VectorIndex import VectorIndex
from bm25 import BM25Index
from retriever import Retriever

def main():

    # step 1: chunk text
    with open("./report.md", "r") as f:
        text = f.read()

    chunks = chunk_by_section(text)
    # print(chunks[2]) # test to see table of contents

    # step 2: generate embeddings
    embeddings = generate_embedding(chunks)

    # step 3: create vector store and add each embedding to it
    store = VectorIndex()

    for embedding, chunk in zip(embeddings, chunks):
        store.add_vector(embedding, {"content": chunk})

    # step 4: generate embedding for user's question
    user_embedding = generate_embedding("what did the software engineering dept do last year")

    # step 5: search the store with the embedding, find the 2 most relevant chunks
    results = store.search(user_embedding, 2)

    for doc, distance in results:
        print(distance, "\n", doc["content"][0:200], "\n")

    # -------------------------
    # BM25 search
    # -------------------------

    # 2. Create a BM25 store and add each chunk to it
    store = BM25Index()

    for chunk in chunks:
        store.add_document({"content": chunk})

    # 3. Search the store
    results = store.search("What happened with INC-2023-Q4-011",3)

    for doc, distance in results:
        print(distance, "\n", doc["content"][0:200],"\n----\n" )

    # -------------------------
    # Hybrid
    # -------------------------
    # Create a vector index, a bm25 index, then use them to create a Retriever
    vector_index = VectorIndex(embedding_fn=generate_embedding)
    bm25_index = BM25Index()

    retriever = Retriever(bm25_index, vector_index)

    # Add all chunks to the retriever, which internally passes them along to both indexes
    # Note: converted to a bulk operation to avoid rate limiting errors from VoyageAI
    retriever.add_documents([{"content": chunk} for chunk in chunks])

    results = retriever.search("What  happened with INC-2023-Q4-011",3)

    for doc, score in results:
        print(score, "\n", doc["content"][0:200],"\n----\n")

if __name__ == "__main__":
    main()