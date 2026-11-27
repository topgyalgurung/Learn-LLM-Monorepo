
# metadata filtering 
index.query(
    vector=[...],
    filter={
        "genre":{"$eq":"documentary"},
        "year":2019
    },
    top_k=1
)


# delete vectors

index.delete(
	ids=["1", "2"]
)

# deleting vectors by metadata
index.delete(
	filter={
		"genre":{"$eq":"action"},
	}
)