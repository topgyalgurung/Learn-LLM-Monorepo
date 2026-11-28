
# metadata filtering 
index.query(
    vector=[...],
    filter={
        "genre":{"$eq":"documentary"},
        "year":2019
    },
    top_k=1
)

