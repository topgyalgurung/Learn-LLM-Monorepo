# pip install datasets 

# download datasets
from datasets import load_dataset

data = load_dataset("IVN-RN/BioBERT_Italian")


# split to specify partition to download such as train, test, validate
# used for developing and evaluation of machine learning models

data = load_dataset("IVN-RN/BioBERT_Italian", split="train")

# data manipulation 

data = load_dataset("IVN-RN/BioBERT_Italian", split="train")

# filter for pattern " bella"
filtered = data.filter(lambda example: "bella" in example["text"])
print(filtered)


# to select rows from indices 
# select first two rows
sliced = filtered.select(range(2))

# extract text for the first row
print(sliced[0]["text"])