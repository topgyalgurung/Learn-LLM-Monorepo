
def register_prompts(mcp): 
    @mcp.prompt(title="Code Review")
    def review_code(code: str) -> str:
        return f"Please review this code:\n\n{code}"