
def register_resource(mcp): 

    @mcp.resource("file://endpoint2/{name}")
    def read_document(name: str) -> str:
        """Read a document by name from the path directory"""
        try:
            # Read from the actual file system path
            with open(f"path/{name}", "r") as f:
                return f.read()
        except FileNotFoundError:
            return f"Document '{name}' not found in path directory"
        except Exception as e:
            return f"Error reading document: {str(e)}"