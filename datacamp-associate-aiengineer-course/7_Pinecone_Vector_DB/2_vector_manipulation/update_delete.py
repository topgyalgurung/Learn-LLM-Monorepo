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