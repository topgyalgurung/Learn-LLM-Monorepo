# product list 
products = [
    {
        "title": "Smartphone X1",
        "short_description": "The latest flagship smartphone with AI-powered features and 5G connectivity.",
        "price": 799.99,
        "category": "Electronics",
        "features": [
            "6.5-inch AMOLED display",
            "Quad-camera system with 48MP main sensor",
            "Face recognition and fingerprint sensor",
            "Fast wireless charging"
        ]
    },
    ...
]

# Define a function to combine the relevant features into a single string
def create_product_text(product):
  return f"""Title: {product['title']}
Description: {product['short_description']}
Category: {product['category']}
Features: {",".join(product['features'])}"""

# Combine the features for each product
product_texts = [create_product_text(product) for product in products]
print(product_texts)

# Create the embeddings from product_texts
product_embeddings = create_embeddings(product_texts)

# NEXT STEP: is to compute the similarities
