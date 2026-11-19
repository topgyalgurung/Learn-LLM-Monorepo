
from scipy.spatial import distance
from create_embeddings_function import create_embeddings
import numpy as np 

articles=[
    {"headline":"economic...","topic":"Business"},
    {"headline":"interest rate falls", "topic": "business"}
]
create_embeddings(articles)

search_text = "computer"

search_embedding = create_embeddings(search_text)[0]

distances=[]

for article in articles:
    dist = distance.cosine(search_embedding, article["embedding"])
    distances.append(dist)

# The most similar headline will have the smallest cosine distance, so we can use NumPy's argmin function to return the index of the smallest value in the distances list; 

min_dist_ind = np.argmin(distance)
print(articles[min_dist_ind]['headline'])

