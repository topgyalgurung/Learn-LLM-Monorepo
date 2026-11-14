from transformers import pipeline

gpt2pipeline = pipeline("text-generation", model="gpt2")

results = gpt2pipeline("The future of AI is", max_length=50, num_return_sequences=1)

for result in results:
    print(result["generated_text"])