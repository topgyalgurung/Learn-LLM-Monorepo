import os
from huggingface_hub import InferenceClient

client = InferenceClient(
    provider= "together",
    api_key = os.environ["HF_TOKEN"],
)

completion = client.chat.completions.create(
    model="deepseek-ai/DeepSeek-v3",
    messages=[
        {"role":"user", 
         "content":"Write a polite reply accepting an AI Engineer job offer."
         }
    ]
)