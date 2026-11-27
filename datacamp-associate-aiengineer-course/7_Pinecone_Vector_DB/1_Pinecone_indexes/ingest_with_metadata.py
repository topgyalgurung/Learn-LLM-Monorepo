vectors=[
    {
        "id":"0",
        "values":[0.234234,...,0.1212424],
        "metadata":{"genre":"productivity", "year":2020}
    }, ...
    {
        "id":"9",
        "values":[0.234234,...,0.1212424],
        "metadata":{"genre":"productivity", "year":2020}
    }
]


# upserting vectors with metadata
index.upsert(
	vectors=vectors
)