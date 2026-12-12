
import os 
import shutil 

from get_embedding_function import get_embedding_function
from langchain.vectorstores.chroma import Chroma
from langchain.schema.document import Document


CHROMA_PATH = "chroma"
DATA_PATH="data"


def add_to_chroma(chunks: list[Document]):
    # load existing db
    db = Chroma(
        persist_directory = CHROMA_PATH, embedding_function = get_embedding_function()
    )

    # calculate page ids 
    chunks_with_ids = calculate_chunk_ids(chunks)

    # add or update db
    # Add or Update the documents.
    existing_items = db.get(include=[])  # IDs are always included by default
    existing_ids = set(existing_items["ids"])
    print(f"Number of existing documents in DB: {len(existing_ids)}")

    # Only add documents that don't exist in the DB.
    new_chunks = []
    for chunk in chunks_with_ids:
        if chunk.metadata["id"] not in existing_ids:
            new_chunks.append(chunk)

    if len(new_chunks):
        print(f"👉 Adding new documents: {len(new_chunks)}")
        new_chunk_ids = [chunk.metadata["id"] for chunk in new_chunks]
        db.add_documents(new_chunks, ids=new_chunk_ids)
        db.persist()
    else:
        print("✅ No new documents to add")


def clear_database():
    if os.path.exists(CHROMA_PATH):
        shutil.rmtree(CHROMA_PATH)    
