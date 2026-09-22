
from chunking import chunk_by_section
from embedding import generate_embedding
from VectorIndex import VectorIndex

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


if __name__ == "__main__":
    main()