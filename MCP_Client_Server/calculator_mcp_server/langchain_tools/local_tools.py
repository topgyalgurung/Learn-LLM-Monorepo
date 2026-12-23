from langchain_core.tools import tool

# @tool converts regular Python functions into LangChain compatible tools that work locally within a single application,
# Tools 

@tool
def multiply(a: int, b: int) -> int:
   """Multiply two numbers."""
   return a * b

print(multiply.name)
print(multiply.description)
print(multiply.args)

print("What is 2 x 3?")
print("Answer: " + str(multiply.invoke({"a": 2, "b": 3})))