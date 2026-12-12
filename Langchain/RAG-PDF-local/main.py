import argparse

def main():
    # check if database should be cleared
    parser = argparse.ArgumentParser()
    parser.add_argument("--reset", action="store_true", help="Reset the database")
    args = parser.parse_args()
    if args.reset:
        print("Clearing database")
        clear_database()
    
    # create or update the data source
    documents = load_documents()
    chunks = split_documents(documents)
    add_to_chroma(chunks)


# dunder method 
if __name__=="__main__":
    main()