
def register_tools(mcp):

    @mcp.tool
    def add(a: int, b: int) -> int:
        """
        Add two integers together.

        Args:
            a (int): The first integer.
            b (int): The second integer.

        Returns:
            int: The sum of `a` and `b`.

        Example:
            >>> add(3, 5)
            8
        """
        return a + b


    @mcp.tool
    def subtract(a: int, b: int) -> int:
        """
        Subtract one integer from another.

        Args:
            a (int): The number to subtract from.
            b (int): The number to subtract.

        Returns:
            int: The result of `a - b`.

        Example:
            >>> subtract(10, 4)
            6
        """
        return a - b


    @mcp.tool
    def multiply(a: int, b: int) -> int:
        """Multiply two numbers."""
        return a * b