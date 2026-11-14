

def calculate_cost(response):
    input_token_price = 0.15 / 1000000  # $0.15 per 1M tokens
    output_token_price = 0.20 / 1000000  # $0.20 per 1M tokens

    # extract token usage
    input_tokens = response.usage.prompt_tokens
    output_tokens = response.usage.completion_tokens

    # calculate cost 
    cost = (input_tokens * input_token_price) + (output_tokens * output_token_price)
    print(f"Estimated cost: ${cost:.8f}")