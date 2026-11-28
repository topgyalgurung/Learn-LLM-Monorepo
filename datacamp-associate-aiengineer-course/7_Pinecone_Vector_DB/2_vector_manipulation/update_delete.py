
# updating vector values 

# fetch first to get values 
index.fetch(ids=['1'])

# update vector values
index.update(
    id="1",
    values=[0.132123123,...]
)

# update vector metadata
index.update(
    id="1",
    set_metadata={"genre":"comedy", "rating": 5}
)

# can also update values and metadata together 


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